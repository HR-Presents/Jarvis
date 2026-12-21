"""Transport-only bridge for the existing JARVIS HTML to official OpenJarvis."""
from __future__ import annotations
import json
import secrets
import threading
import time
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, quote
import webbrowser
import httpx

METHODS = ("send", "listen", "get_state", "toggle_voice", "settings_action",
           "telemetry", "ui_preferences", "chat_history")

class Adapter:
    def __init__(self, base_url, key, model, root, *, voice=True, client=None):
        self.client = client or httpx.Client(base_url=base_url, headers={"Authorization": "Bearer "+key},
                                             timeout=httpx.Timeout(600, connect=5), trust_env=False)
        self.model = model
        self.root = Path(root)
        self.voice = voice
        self.task = threading.Lock()
        self.store_lock = threading.Lock()
        self.stop = threading.Event()
        self.state = "Standby"
        self.live_response = None
        self.review_cache = None
        self.review_checked = 0.0

    def pending_review(self, force=False):
        if force or time.monotonic() - self.review_checked > 5:
            self.review_checked = time.monotonic()
            try:
                actions = self.call('GET', '/v1/approvals/pending', timeout=2).json().get('actions', [])
                self.review_cache = actions[0] if actions else None
            except (httpx.HTTPError, ValueError):
                self.review_cache = None
        return self.review_cache

    def call(self, method, path, **kw):
        response = self.client.request(method, path, **kw)
        response.raise_for_status()
        return response

    def _chat(self, text):
        self.state = "Thinking"
        data = self.call("POST", "/v1/chat/completions", json={
            "model": self.model, "messages": [{"role":"user","content":text}], "stream":False,
            "max_tokens":4096}).json()
        if self.stop.is_set():
            return {"cancelled":True}
        choice = data["choices"][0]
        answer = choice["message"].get("content") or ""
        if not answer:
            return {"answer":"OpenJarvis returned no textual response.", "result":{"success":False}}
        result = {"answer":answer, "action":"native_openjarvis",
                  "routes":[{"provider":"OpenJarvis","model":data.get("model",self.model)}],
                  # Native OpenAI-compatible response does not expose verified
                  # tool observations. Do not equate completion with execution.
                  "result":{"completion_received":True,"execution_verified":False,
                            "finish_reason":choice.get("finish_reason"),
                            "completion_id":data.get("id")}}
        if self.voice and not self.stop.is_set():
            try:
                self.live_response = {"prompt":text,"answer":answer}
                self.state = "Speaking"
                wav = self.call("POST","/v1/speech/synthesize",json={"text":answer}).content
                if not self.stop.is_set():
                    from openjarvis.speech.voice_io import play_wav
                    play_wav(wav)
            except Exception:
                result["voice_error"] = "Native speech output unavailable."
        if self.stop.is_set():
            return {"cancelled":True}
        return result

    def request(self, text=None, *, listen=False, cloud_once=False):
        if cloud_once:
            return {"answer":"One-shot cloud routing is not available in the existing UI adapter. Select a native engine/model at launch."}
        if not self.task.acquire(blocking=False):
            return {"answer":"Another native request is still running."}
        self.stop.clear()
        self.live_response = None
        try:
            if listen:
                from openjarvis.speech.voice_io import record_until_silence
                self.state = "Listening"
                wav = record_until_silence()
                if self.stop.is_set():
                    return {"cancelled":True}
                self.state = "Transcribing"
                text = self.call("POST","/v1/speech/transcribe",
                                 files={"file":("recording.wav",wav,"audio/wav")}).json().get("text","")
            if not isinstance(text,str) or not text.strip():
                return {"answer":"No input received."}
            reply = self._chat(text.strip())
            if listen:
                reply["transcript"] = text
            return reply
        except httpx.HTTPStatusError as exc:
            return {"answer":f"Native OpenJarvis returned HTTP {exc.response.status_code}. Check the backend console.", "result":{"success":False}}
        except Exception as exc:
            return {"answer":f"Native request failed: {type(exc).__name__}. Check the backend console.", "result":{"success":False}}
        finally:
            self.state = "Standby"
            self.live_response = None
            self.task.release()

    def dispatch(self, method, args):
        if method == "send":
            return self.request(*args[:1],cloud_once=bool(args[1]) if len(args)>1 else False)
        if method == "listen":
            return self.request(listen=True)
        if method == "get_state":
            return {"state": self.state, "live_response":self.live_response, "review":self.pending_review(),
                    "live":{"kind":"","id":"","steps":[],"level":0}}
        if method == "toggle_voice":
            self.voice = not self.voice
            return self.voice
        if method == "telemetry":
            import psutil
            return {"cpu":psutil.cpu_percent(),"memory":psutil.virtual_memory().percent,
                    "storage":psutil.disk_usage(str(self.root.anchor)).percent}
        if method in ("chat_history","ui_preferences"):
            with self.store_lock:
                path=self.root/"data"/("chat-history.json" if method=="chat_history" else "ui-preferences.json")
                default=[] if method=="chat_history" else {"name":"","paused":None,"eco":False}
                if not args:
                    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
                if len(args)!=1 or not isinstance(args[0],type(default)):
                    raise ValueError("Wrong UI data type")
                path.parent.mkdir(parents=True,exist_ok=True)
                tmp=path.with_suffix(".tmp")
                tmp.write_text(json.dumps(args[0],ensure_ascii=False),encoding="utf-8")
                tmp.replace(path)
                return {"success":True} if method=="chat_history" else args[0]
        if method == "settings_action":
            action=args[0] if args else ""
            if action=="status":
                info=self.call("GET","/v1/info").json()
                return {"cloud_enabled":False,"groq":False,"gemini":False,
                        "provider":info.get("engine","OpenJarvis"),"model":info.get("model",self.model)}
            if action=="review_decision" and len(args)==3 and isinstance(args[2],bool):
                pending = self.pending_review(force=True)
                if not pending or pending["id"] != args[1]:
                    return {"success":False,"message":"Native approval is no longer pending."}
                decision = "approve" if args[2] else "deny"
                self.call("POST", "/v1/approvals/"+quote(str(args[1]),safe="")+"/"+decision)
                self.review_cache = None
                self.review_checked = 0.0
                return {"success":True}
            if action=="global_stop":
                self.stop.set()
                try:
                    import sounddevice as sd
                    sd.stop()
                except Exception:
                    pass
                # The upstream HTTP endpoint offers no hard cancellation
                # contract for tool execution; only discard local display.
                return {"success":True,"message":"Stop requested locally; native work can continue until it returns."}
            if action=="open_source" and len(args)>2:
                url=args[2]
                if isinstance(url,str):
                    u=urlsplit(url)
                    if u.scheme in ("http","https") and u.hostname and not u.username and not u.password:
                        return {"success":bool(webbrowser.open(url))}
            return {"success":False,"message":"This setting is managed by the native OpenJarvis CLI/configuration, not the legacy UI."}
        raise ValueError("Unknown frontend RPC")

def make_ui_server(adapter, page):
    token=secrets.token_urlsafe(32)
    script="""<script>window.pywebview={api:Object.fromEntries(%s.map(m=>[m,async(...args)=>{const r=await fetch('/rpc',{method:'POST',headers:{'Content-Type':'application/json','X-Jarvis-Token':%s},body:JSON.stringify({method:m,args})});if(!r.ok)throw Error('Local API error');return r.json()}]))};</script>"""%(json.dumps(METHODS),json.dumps(token))
    html=page.replace("<head>","<head>"+script,1).encode()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def reply(self,status,body,kind="application/json"):
            self.send_response(status)
            for k,v in {"Content-Type":kind,"Cache-Control":"no-store","Referrer-Policy":"no-referrer","X-Content-Type-Options":"nosniff","X-Frame-Options":"DENY","Content-Length":str(len(body))}.items():
                self.send_header(k,v)
            self.end_headers()
            self.wfile.write(body)
        def valid_host(self):
            return self.headers.get("Host")==f"127.0.0.1:{self.server.server_port}"
        def do_GET(self):
            if not self.valid_host() or self.path!="/"+token:
                return self.reply(404,b"{}")
            self.reply(200,html,"text/html; charset=utf-8")
        def do_POST(self):
            if (not self.valid_host() or self.path!="/rpc"
                or self.headers.get("Origin")!=f"http://127.0.0.1:{self.server.server_port}"
                or not secrets.compare_digest(self.headers.get("X-Jarvis-Token",""),token)):
                return self.reply(403,b"{}")
            try:
                n=int(self.headers.get("Content-Length","0"))
                if not 0<n<=33554432: raise ValueError()
                data=json.loads(self.rfile.read(n))
                method,args=data["method"],data["args"]
                if method not in METHODS or not isinstance(args,list) or (method!="chat_history" and n>131072):
                    raise ValueError()
                result=adapter.dispatch(method,args)
                self.reply(200,json.dumps(result,default=str).encode())
            except Exception:
                self.reply(400,b'{"error":"Frontend request failed"}')
    server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
    return server,f"http://127.0.0.1:{server.server_port}/{token}"
