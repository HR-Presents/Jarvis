"""Local UI gateway. Upstream owns all inference, tools, agents and API semantics."""
from __future__ import annotations
import asyncio, json, secrets, threading, time
from execution_evidence import snapshot, changes, identify_trace, report, read_file, digest, execute_test, native_facts
from pathlib import Path
from aiohttp import web, ClientSession, ClientTimeout, WSMsgType
from signature_patch import render_signature
from engineering_workflow import EngineeringManager, MAX_SECONDS
from task_routing import Proposals, inventory, request_for, parse_plan
METHODS = ("ui_preferences", "chat_history", "telemetry")

KEYS = frozenset(("OPENAI_API_KEY","ANTHROPIC_API_KEY","GEMINI_API_KEY","GOOGLE_API_KEY",
                  "OPENROUTER_API_KEY","ATLASCLOUD_API_KEY","MINIMAX_API_KEY","DEEPSEEK_API_KEY",
                  "OPENAI_CODEX_API_KEY","GROQ_API_KEY","NVIDIA_API_KEY"))
SESSION_KEYS = KEYS - {"GROQ_API_KEY","NVIDIA_API_KEY"}
COOKIE = "jarvis_native_session"
PROXY_HEADERS = {"content-type","accept","x-openjarvis-timezone","last-event-id"}
RESPONSE_HEADERS = {"content-type","content-disposition","cache-control","etag","last-modified"}
SAFE_HEADERS = {"X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer",
                "X-Frame-Options":"DENY","Cache-Control":"no-store"}

class LocalPreferences:
    """Only local UI persistence/host metrics. No model or tool dispatch."""
    def __init__(self, root):
        self.root=Path(root)
        self.lock=threading.Lock()

    def dispatch(self, method, args):
        if method=="telemetry":
            import psutil
            return {"cpu":psutil.cpu_percent(),"memory":psutil.virtual_memory().percent,
                    "storage":psutil.disk_usage(str(self.root.anchor)).percent}
        if method not in ("chat_history","ui_preferences"):
            raise ValueError("Unsupported local method")
        with self.lock:
            path=self.root/"data"/("chat-history.json" if method=="chat_history" else "ui-preferences.json")
            default=[] if method=="chat_history" else {"name":"","paused":None,"eco":False}
            if not args:
                return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
            if len(args)!=1 or not isinstance(args[0],type(default)):
                raise ValueError("Wrong local UI data type")
            path.parent.mkdir(parents=True,exist_ok=True)
            tmp=path.with_suffix(".tmp")
            tmp.write_text(json.dumps(args[0],ensure_ascii=False),encoding="utf-8")
            tmp.replace(path)
            return {"success":True} if method=="chat_history" else args[0]

def create_app(backend, key, root, *, port=57871, allow_cloud=False, cloud_env=None, voice=True, agent="orchestrator", hybrid=False, inference_status=None):
    root=Path(root)
    adapter=LocalPreferences(root)
    dist=(root/"unified-ui").resolve()
    classic=root/"ui"/"signature-final.html"
    origin=f"http://127.0.0.1:{port}"
    bootstrap=secrets.token_urlsafe(40)
    session=secrets.token_urlsafe(40)
    cloud_status={k:bool((cloud_env or {}).get(k)) for k in (KEYS if hybrid else SESSION_KEYS)}
    authorized_chat={}
    authorized_proposals={}
    def task_key(task):
        return digest(task.strip().encode("utf-8"))
    def authorize(cache,token):
        now=time.monotonic()
        for k,v in list(cache.items()):
            if v<=now:cache.pop(k,None)
        if len(cache)>=128:cache.pop(next(iter(cache)))
        cache[token]=now+300
    def consume(cache,token):
        return cache.pop(token,0)>time.monotonic()

    cloud_lock=asyncio.Lock()
    chat_lock=asyncio.Lock()
    test_lock=asyncio.Lock()
    engineering=EngineeringManager(root,agent)
    proposals=Proposals()
    app=web.Application(client_max_size=32*1024**2)
    async def on_start(a):
        engineering.store.recover()
        a["http"]=ClientSession(timeout=ClientTimeout(total=None,sock_connect=10,sock_read=900),
                                trust_env=False, auto_decompress=True)
    async def on_stop(a):
        if engineering.running:
            engineering.worker.cancel()
            await asyncio.gather(engineering.worker,return_exceptions=True)
        await a["http"].close()
    app.on_startup.append(on_start); app.on_cleanup.append(on_stop)
    async def add_headers(request,response):
        for k,v in SAFE_HEADERS.items(): response.headers[k]=v
    app.on_response_prepare.append(add_headers)

    @web.middleware
    async def guard(req, handler):
        if req.host != f"127.0.0.1:{port}": raise web.HTTPForbidden()
        if req.path=="/entry/"+bootstrap and req.method=="GET":
            response=web.HTTPFound("/")
            response.set_cookie(COOKIE,session,httponly=True,samesite="Strict",path="/")
            return response
        if not secrets.compare_digest(req.cookies.get(COOKIE,""),session):
            raise web.HTTPUnauthorized(text="Open JARVIS using the fresh private URL from Start-JARVIS.cmd.")
        is_ws=req.headers.get("Upgrade","").lower()=="websocket"
        if (req.method not in ("GET","HEAD") or is_ws) and req.headers.get("Origin")!=origin:
            raise web.HTTPForbidden(text="Cross-origin request denied")
        if req.headers.get("Sec-Fetch-Site") in ("cross-site","same-site") and req.path.startswith(("/v1/","/api/","/integration/","/rpc")):
            raise web.HTTPForbidden(text="Cross-origin API request denied")
        return await handler(req)
    app.middlewares.append(guard)

    async def rpc(req):
        try:
            body=await req.json()
            method,args=body["method"],body["args"]
            if method not in METHODS or not isinstance(args,list): raise ValueError()
            if method!="chat_history" and req.content_length and req.content_length>131072: raise ValueError()
            result=await asyncio.to_thread(adapter.dispatch,method,args)
            return web.json_response(result,dumps=lambda x:json.dumps(x,default=str))
        except (KeyError,TypeError,ValueError):
            raise web.HTTPBadRequest(text="Invalid local preference/history request")

    # Only the original signature UI is served. Its immutable HTML is patched
    # in memory at specific verified anchors, preserving the original design.
    html=render_signature(classic.read_text(encoding="utf-8"))
    async def signature_page(req):
        return web.Response(text=html,content_type="text/html",headers={"Content-Security-Policy":"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' ws://127.0.0.1:"+str(port)+"; media-src 'self' blob: data:; worker-src 'self' blob:; frame-ancestors 'none'; object-src 'none'; base-uri 'self'"})
    async def client_script(req):
        return web.FileResponse(dist/"jarvis-native.js")
    async def integration_info(req):
        return web.json_response({"allow_cloud":allow_cloud,"session_cloud_consent":bool(hybrid and allow_cloud),"voice":voice,"workspace":str(root/"workspace"),"last_inference":inference_status() if inference_status else None})

    async def list_traces(req):
        async with req.app["http"].get(backend+"/v1/traces?limit=100",headers={"Authorization":"Bearer "+key}) as r:
            if not r.ok: raise ValueError("Native traces unavailable")
            body=await r.json()
            if body.get("error") or not isinstance(body.get("traces"),list): raise ValueError("Native traces unavailable")
            return body["traces"]

    async def workspace(req):
        try:
            return web.json_response(await asyncio.to_thread(snapshot,root/"workspace"))
        except (OSError,ValueError):
            raise web.HTTPBadRequest(text="Workspace inventory unavailable")
    async def artifact(req):
        try:
            b=await req.json()
            data=await asyncio.to_thread(read_file,root/"workspace",b["path"])
            if digest(data)!=b.get("sha256"): raise ValueError("File changed; refresh inventory")
            return web.Response(body=data,content_type="application/octet-stream",headers={"Content-Disposition":"attachment"})
        except (KeyError,TypeError,ValueError,OSError):
            raise web.HTTPBadRequest(text="Invalid, changed or inaccessible workspace file")
    async def test_project(req):
        if engineering.running or engineering.halted:raise web.HTTPConflict(text="Engineering job active or uncertain native request; stop or restart first")
        if test_lock.locked(): raise web.HTTPConflict(text="A workspace test is already running")
        try:
            b=await req.json()
            if b.get("confirm") is not True: raise ValueError("Explicit test confirmation required")
            async with test_lock:
                r=await asyncio.to_thread(execute_test,root,b["files"],b["entry"],b["hashes"],agent)
            return web.json_response(r)
        except (KeyError,TypeError,ValueError,OSError,ImportError):
            raise web.HTTPBadRequest(text="Test unavailable: check selected files, native Docker grant, and installed Docker dependencies")
    async def engineering_index(req):
        try:
            jobs=engineering.store.list()
            return web.json_response({"active":engineering.running,"restart_required":engineering.halted,
                "jobs":[{k:j.get(k) for k in ("id","created_at","status","stage","reason")} for j in jobs[:30]]})
        except (ValueError,OSError):raise web.HTTPBadRequest(text="Engineering history unavailable")

    async def engineering_detail(req):
        try:return web.json_response(engineering.store.load(req.match_info["id"]))
        except (ValueError,OSError):raise web.HTTPNotFound(text="Unknown engineering job")

    async def route_task(req):
        if engineering.running or engineering.halted or chat_lock.locked() or test_lock.locked():
            raise web.HTTPConflict(text="Another task is active; wait or request stop")
        try:
            if req.content_length and req.content_length>20000:raise ValueError("Request too large")
            b=await req.json(); task=b.get("task")
            if allow_cloud and b.get("allow_cloud_discovery") is not True:raise ValueError("Explicit workspace discovery consent required for cloud-enabled launch")
            if not isinstance(task,str) or not 1<=len(task.strip())<=4000:raise ValueError("Automatic routing accepts 1–4000 characters")
            # Native raw tool-call API returns a proposal, not an agent run.
            # Retain native inference/security/cloud configuration and auth.
            async with chat_lock:
                snap,entries=await asyncio.to_thread(inventory,root/"workspace")
                headers={"Authorization":"Bearer "+key}
                async with req.app["http"].get(backend+"/v1/info",headers=headers,timeout=ClientTimeout(total=10),allow_redirects=False) as r:
                    r.raise_for_status(); info=await r.json()
                if not info.get("model"):raise ValueError("Native startup model unavailable")
                # Two bounded non-executing requests at most. Never replay a timed-out
                # request; malformed completed responses get one corrective attempt.
                diagnostic=None
                for attempt in range(2):
                    async with req.app["http"].post(backend+"/v1/chat/completions",headers=headers,
                        json=request_for("jarvis-hybrid" if hybrid and allow_cloud else info["model"],task,entries,snap["partial"],repair=diagnostic),
                        timeout=ClientTimeout(total=50),allow_redirects=False) as r:
                        r.raise_for_status()
                        raw=bytearray()
                        async for chunk in r.content.iter_chunked(65536):
                            raw.extend(chunk)
                            if len(raw)>200000:raise ValueError("Route response exceeds limit")
                    try:
                        plan=parse_plan(json.loads(raw),task,root/"workspace",snap,entries)
                        break
                    except (ValueError,TypeError) as e:
                        diagnostic=str(e)[:240]
                        print("[JARVIS] Route proposal rejected:",diagnostic,flush=True)
                else:
                    plan={"route":"native","reason":"Engineering proposal unavailable; use native agent under existing permissions."}
                if plan["route"]=="engineering":
                    plan=proposals.issue(plan,snap)
                    if hybrid and allow_cloud:authorize(authorized_proposals,plan["proposal_id"])
                elif plan["route"]=="native" and hybrid and allow_cloud:authorize(authorized_chat,task_key(task))
                return web.json_response(plan)
        except (ValueError,TypeError,KeyError,OSError,AttributeError) as e:
            raise web.HTTPBadRequest(text=str(e)[:300])
        except Exception:raise web.HTTPBadGateway(text="Native routing unavailable; no task was started")

    async def engineering_start(req):
        if req.content_length and req.content_length>16000:raise web.HTTPBadRequest(text="Task request too large")
        try:
            body=await req.json()
            approved_cloud=False
            if isinstance(body,dict) and "proposal_id" in body:
                if body.get("confirm") is not True:raise ValueError("Explicit owner authorization required")
                if engineering.running or engineering.halted or chat_lock.locked() or test_lock.locked():raise RuntimeError("Another task is active")
                proposal_id=body["proposal_id"]
                body=proposals.consume(proposal_id,root/"workspace")
                approved_cloud=hybrid and allow_cloud and consume(authorized_proposals,proposal_id)
            async def invoke(prompt):
                # Use only native startup model and native server agent. No supplied
                # client tools (which would bypass the agent), no cloud selection.
                headers={"Authorization":"Bearer "+key}
                async with req.app["http"].get(backend+"/v1/info",headers=headers,timeout=ClientTimeout(total=10)) as r:
                    r.raise_for_status(); info=await r.json()
                if info.get("agent")!=agent or not info.get("model"):raise ValueError("Native agent unavailable")
                try:previous={t["id"] for t in await list_traces(req)}
                except Exception:previous=None
                started=time.time()
                async with req.app["http"].post(backend+"/v1/chat/completions",headers=headers,
                    json={"model":("jarvis-hybrid" if approved_cloud else "jarvis-local") if hybrid else info["model"],"messages":[{"role":"user","content":prompt}],"stream":False,"max_tokens":4096},
                    timeout=ClientTimeout(total=MAX_SECONDS),allow_redirects=False) as r:
                    r.raise_for_status()
                    raw=await r.content.read(2_000_001)
                    if len(raw)>2_000_000:raise ValueError("Native response exceeds limit")
                    # read(n) can return partial bytes; complete bounded response.
                    while not r.content.at_eof():
                        chunk=await r.content.read(65536);raw+=chunk
                        if len(raw)>2_000_000:raise ValueError("Native response exceeds limit")
                    answer=json.loads(raw)["choices"][0]["message"]["content"]
                    if not isinstance(answer,str):raise ValueError("Native content unavailable")
                try:
                    traces=await list_traces(req)
                    trace=identify_trace(traces,previous,prompt,answer,started,time.time())
                    observations=[{"tool":s.get("input",{}).get("tool"),"success":s.get("output",{}).get("success") is True} for s in trace.get("steps",[]) if s.get("step_type")=="tool_call"] if trace else []
                except Exception:trace=None;observations=[]
                return {"answer":answer,"trace_id":trace.get("id") if trace else None,"tool_observations":observations,"correlation":"unique matching native trace; not request-ID bound" if trace else "unavailable or ambiguous"}
            job=engineering.start(body,invoke,chat_lock,test_lock)
            return web.json_response(job,status=202)
        except PermissionError as e:raise web.HTTPForbidden(text=str(e))
        except RuntimeError as e:raise web.HTTPConflict(text=str(e))
        except (ValueError,TypeError,KeyError,OSError,ImportError) as e:raise web.HTTPBadRequest(text=str(e)[:300])

    async def engineering_stop(req):
        try:return web.json_response(engineering.stop(req.match_info["id"]))
        except ValueError as e:raise web.HTTPConflict(text=str(e))

    async def fact_inventory(req):
        try:return web.json_response(await asyncio.to_thread(native_facts,root))
        except (OSError,ValueError):raise web.HTTPBadRequest(text="Native fact inventory unavailable")

    async def verified_stream(req, target, headers, data):
        # Native SSE is preserved. A separate gateway event precedes [DONE].
        # We never make answer text authoritative or create a fake tool result.
        async with chat_lock:
            previous=None; before=None; query=None
            try:
                body=json.loads(data)
                query=next(m["content"] for m in reversed(body["messages"]) if m["role"]=="user")
                previous={t["id"] for t in await list_traces(req)}
                before=await asyncio.to_thread(snapshot,root/"workspace")
            except Exception: pass
            start=time.time(); answer=""
            async with req.app["http"].post(target,headers=headers,data=data,allow_redirects=False) as upstream:
                out={k:v for k,v in upstream.headers.items() if k.lower() in RESPONSE_HEADERS}
                response=web.StreamResponse(status=upstream.status,headers=out)
                await response.prepare(req)
                if not upstream.ok or "text/event-stream" not in upstream.headers.get("Content-Type",""):
                    async for chunk in upstream.content.iter_any(): await response.write(chunk)
                    await response.write_eof();return response
                buf=b""; overflow=False
                async for chunk in upstream.content.iter_any():
                    buf+=chunk
                    while b"\n" in buf:
                        line,buf=buf.split(b"\n",1)
                        if line.rstrip()==b"data: [DONE]":
                            try:
                                after=await asyncio.to_thread(snapshot,root/"workspace")
                                delta=changes(before,after) if before is not None else {"partial":True,"note":"Baseline unavailable"}
                                traces=await list_traces(req)
                                trace=identify_trace(traces,previous,query,answer,start,time.time()) if not overflow else None
                                evidence=await asyncio.to_thread(report,trace,delta,root/"workspace")
                            except Exception:
                                evidence={"task_completion_verified":False,"trace_correlation":"Evidence unavailable"}
                            if inference_status:
                                evidence["session_last_inference"]=inference_status()
                            await response.write(b"event: jarvis_evidence\ndata: "+json.dumps(evidence).encode()+b"\n\n")
                        elif line.startswith(b"data: "):
                            try:
                                d=json.loads(line[6:])
                                if not overflow:
                                    answer+=d.get("choices",[{}])[0].get("delta",{}).get("content") or ""
                                    if len(answer)>2_000_000:overflow=True;answer=""
                            except (ValueError,TypeError,IndexError,AttributeError):pass
                        await response.write(line+b"\n")
                    if len(buf)>4_000_000:
                        overflow=True
                        await response.write(buf);buf=b""
                if buf:await response.write(buf)
                await response.write_eof()
                return response

    async def proxy(req):
        # Only registered upstream path families. Keep host and auth fixed.
        path=req.path
        if (engineering.running or engineering.halted) and path in ("/v1/chat/completions","/v1/chat/stream"):
            raise web.HTTPConflict(text="Engineering job active or uncertain native request. Wait, request stop, or restart JARVIS.")
        if ("\\" in path or any(p in (".","..") for p in path.split("/"))): raise web.HTTPBadRequest()
        if hybrid and path=="/v1/chat/stream":
            raise web.HTTPForbidden(text="Hybrid chat uses the existing authenticated SSE endpoint.")
        if path=="/v1/cloud/reload": raise web.HTTPForbidden(text="Use JARVIS Settings session key controls")
        # Credentials could enable remote inference in a local-only launch.
        if not allow_cloud and req.method not in ("GET","HEAD") and "credential" in path and "image_generate" in path:
            raise web.HTTPForbidden(text="Cloud opt-in required")
        # The native API's generic HTTP and WebSocket contracts are passed through.
        target=backend+str(req.rel_url)
        headers={k:v for k,v in req.headers.items() if k.lower() in PROXY_HEADERS}
        headers["Authorization"]="Bearer "+key
        if req.headers.get("Upgrade","").lower()=="websocket":
            if path not in ("/v1/agents/events","/v1/chat/stream"): raise web.HTTPNotFound()
            try:
                upstream=await req.app["http"].ws_connect(target,headers=headers,heartbeat=30)
            except Exception:
                raise web.HTTPBadGateway(text="Native WebSocket unavailable")
            downstream=web.WebSocketResponse(heartbeat=30)
            await downstream.prepare(req)
            async def relay(src,dst):
                async for message in src:
                    if message.type==WSMsgType.TEXT: await dst.send_str(message.data)
                    elif message.type==WSMsgType.BINARY: await dst.send_bytes(message.data)
                    elif message.type in (WSMsgType.ERROR,WSMsgType.CLOSE): break
            tasks=[asyncio.create_task(relay(upstream,downstream)),asyncio.create_task(relay(downstream,upstream))]
            try: await asyncio.wait(tasks,return_when=asyncio.FIRST_COMPLETED)
            finally:
                for t in tasks:t.cancel()
                await asyncio.gather(*tasks,return_exceptions=True)
                await upstream.close(); await downstream.close()
            return downstream
        try:
            data=await req.read() if req.can_read_body else None
            if path=="/v1/chat/completions" and req.method=="POST":
                if hybrid:
                    try:
                        body=json.loads(data)
                        task=next(m["content"] for m in reversed(body["messages"]) if m["role"]=="user")
                        approved=allow_cloud and isinstance(task,str) and consume(authorized_chat,task_key(task))
                        body["model"]="jarvis-hybrid" if approved else "jarvis-local"
                        print("[JARVIS] Chat dispatch:",body["model"],"(cloud authorization matched)" if approved else "(local-only or no matched consent)",flush=True)
                        data=json.dumps(body).encode("utf-8")
                    except (ValueError,TypeError,KeyError,StopIteration,AttributeError):
                        return web.json_response({"detail":"Invalid native chat request"},status=400)
                try: streaming=json.loads(data).get("stream") is True
                except (ValueError,TypeError,AttributeError):streaming=False
                if streaming:return await verified_stream(req,target,headers,data)
            async with req.app["http"].request(req.method,target,headers=headers,data=data,allow_redirects=False) as upstream:
                out={k:v for k,v in upstream.headers.items() if k.lower() in RESPONSE_HEADERS}
                if 300<=upstream.status<400 and upstream.headers.get("Location"):
                    loc=upstream.headers["Location"]
                    if loc.startswith("/") and not loc.startswith("//"):out["Location"]=loc
                    else: return web.json_response({"detail":"External redirects require native connector setup; use official CLI."},status=409)
                response=web.StreamResponse(status=upstream.status,headers=out)
                await response.prepare(req)
                async for chunk in upstream.content.iter_any(): await response.write(chunk)
                await response.write_eof()
                return response
        except (ConnectionResetError, asyncio.CancelledError): raise
        except Exception:
            raise web.HTTPBadGateway(text="Native API request did not complete. Check JARVIS console.")

    async def cloud(req):
        if req.method=="GET":return web.json_response(cloud_status if allow_cloud else {})
        if req.method!="POST":raise web.HTTPMethodNotAllowed(req.method,["GET","POST"])
        if hybrid:return web.json_response({"detail":"Hybrid provider keys are session environment credentials. Restart JARVIS after setting or clearing the appropriate key in PowerShell."},status=409)
        if not allow_cloud:return web.json_response({"detail":"Restart JARVIS with --allow-cloud before configuring paid/remote providers."},status=403)
        body=await req.json(); name=body.get("key"); value=body.get("value")
        if name not in SESSION_KEYS or not isinstance(value,str) or len(value)>8192 or any(c in value for c in "\r\n\x00"):
            raise web.HTTPBadRequest(text="Unsupported key")
        async with cloud_lock:
            # Native reload performs the actual engine update. No credentials written to disk.
            async with req.app["http"].post(backend+"/v1/cloud/reload",json={"keys":{name:value.strip()}},
                    headers={"Authorization":"Bearer "+key},allow_redirects=False) as res:
                result=await res.json()
                if not res.ok or result.get("status") not in ("ok","no_cloud"):
                    return web.json_response({"detail":"Native cloud reload failed; check provider availability and restart to reset session credentials."},status=502)
                cloud_status[name]=bool(value.strip())
                if not value.strip() and result.get("status")=="no_cloud":
                    return web.json_response({"detail":"Credential cleared from native environment, but restart JARVIS to unload the previous cloud engine."},status=409)
                if value.strip() and result.get("status")!="ok":
                    return web.json_response({"detail":"Key submitted but native cloud engine found no available models."},status=409)
        return web.json_response({"status":result["status"]})

    app.router.add_post("/rpc",rpc)
    app.router.add_get("/",signature_page)
    app.router.add_get("/unified-ui/jarvis-native.js",client_script)
    app.router.add_get("/integration/info",integration_info)
    app.router.add_route("*","/integration/cloud",cloud)
    app.router.add_get("/integration/workspace",workspace)
    app.router.add_post("/integration/artifact",artifact)
    app.router.add_post("/integration/test-project",test_project)
    app.router.add_get("/integration/memory-facts",fact_inventory)
    app.router.add_post("/integration/route",route_task)
    app.router.add_get("/integration/engineering",engineering_index)
    app.router.add_post("/integration/engineering",engineering_start)
    app.router.add_get("/integration/engineering/{id}",engineering_detail)
    app.router.add_post("/integration/engineering/{id}/stop",engineering_stop)
    for pattern in ("/v1/{rest:.*}","/api/{rest:.*}","/health","/openapi.json","/metrics"):
        app.router.add_route("*",pattern,proxy)
    return app,origin+"/entry/"+bootstrap

def run_ui(app, port):
    web.run_app(app,host="127.0.0.1",port=port,print=None,access_log=None)
