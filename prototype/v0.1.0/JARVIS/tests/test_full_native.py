"""Actual upstream CLI integration; deterministic local HTTP Ollama fixture."""
import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch
import httpx
import tomlkit

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from frontend_adapter import Adapter,make_ui_server
import native_config as cfg

class OllamaFixture(BaseHTTPRequestHandler):
    requests=[]
    def log_message(self,*args): pass
    def reply(self,value,status=200):
        b=json.dumps(value).encode()
        self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/tags": return self.reply({"models":[{"name":"fixture:latest","model":"fixture:latest","details":{"parameter_size":"4B"}}]})
        return self.reply({},404)
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path!="/api/chat": return self.reply({},404)
        self.requests.append(body)
        messages=body["messages"]
        if any(m.get("role")=="tool" for m in messages):
            content="Calculator fixture observed "+str([m.get("content") for m in messages if m.get("role")=="tool"][-1])
            msg={"role":"assistant","content":content}
        elif body.get("tools") and any(t["function"]["name"]=="calculator" for t in body["tools"]):
            msg={"role":"assistant","content":"","tool_calls":[{"function":{"name":"calculator","arguments":{"expression":"2+3*4"}}}]}
        else:
            msg={"role":"assistant","content":"[]"}
        return self.reply({"model":"fixture:latest","message":msg,"done":True,"done_reason":"stop","eval_count":8,"prompt_eval_count":12})

class FullNativeTests(unittest.TestCase):
    def test_ui_identical(self):
        self.assertEqual(hashlib.sha256((ROOT/"ui"/"signature-final.html").read_bytes()).hexdigest(),"9d662bab598e1ca29252430f3ef3ec5c3733ec3444441672008176e8f24f8992")

    def test_policy_and_config(self):
        with tempfile.TemporaryDirectory() as d:
            home=Path(d)/"home";work=Path(d)/"workspace"
            with patch.object(cfg,"HOME",home),patch.object(cfg,"WORKSPACE",work):
                p=cfg.initialize()
                c=tomlkit.parse(p.read_text())
                self.assertTrue(c["security"]["capabilities"]["default_deny"])
                self.assertEqual(c["security"]["allowed_dirs"],[str(work)])
                self.assertNotIn("shell_exec",c["tools"]["enabled"].split(","))
                cfg.initialize(browser=True,docker=True)
                c=tomlkit.parse(p.read_text())
                self.assertIn("code_interpreter_docker",c["tools"]["enabled"].split(","))
                self.assertNotIn("code_interpreter",c["tools"]["enabled"].split(","))
                grants=json.loads((home/"capabilities.json").read_text())["agents"][0]["grants"]
                self.assertNotIn({"capability":"code:execute","pattern":"*"},grants)

    def test_upstream_workspace_tool(self):
        from openjarvis.tools.file_write import FileWriteTool
        with tempfile.TemporaryDirectory() as d:
            work=Path(d)/"workspace"; work.mkdir()
            tool=FileWriteTool(allowed_dirs=[str(work)])
            target=work/"test.txt"
            self.assertTrue(tool.execute(path=str(target),content="native tool").success)
            self.assertEqual(target.read_text(),"native tool")
            outside=Path(d)/"outside.txt"
            self.assertFalse(tool.execute(path=str(outside),content="denied").success)
            self.assertFalse(outside.exists())

    def test_real_cli_and_ui_rpc(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            home=root/"home";work=root/"workspace"
            fake=ThreadingHTTPServer(("127.0.0.1",0),OllamaFixture)
            th=threading.Thread(target=fake.serve_forever,daemon=True);th.start()
            with patch.object(cfg,"HOME",home),patch.object(cfg,"WORKSPACE",work):
                config=cfg.initialize()
                env=cfg.environment()
            c=tomlkit.parse(config.read_text())
            c["engine"]["ollama"]["host"]=f"http://127.0.0.1:{fake.server_port}"
            # Disable background extraction in this fixture to isolate exact
            # calculator exchange, but retain SQLite storage and scheduler.
            c["memory"]["enabled"]=False
            c["speech"]["backend"]="faster-whisper"
            config.write_text(tomlkit.dumps(c))
            env["OPENJARVIS_API_KEY"]="fixture-test-key"
            for k in ("OPENAI_API_KEY","ANTHROPIC_API_KEY","GEMINI_API_KEY","GOOGLE_API_KEY","OPENROUTER_API_KEY","GROQ_API_KEY"):
                env.pop(k,None)
            with socket.socket() as sock:
                sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
            log=root/"cli.log"
            with log.open("w+") as out:
                proc=subprocess.Popen([sys.executable,"-m","openjarvis.cli","--verbose","serve","--host","127.0.0.1","--port",str(port),"--engine","ollama","--model","fixture:latest","--agent","orchestrator"],env=env,cwd=work,stdout=out,stderr=subprocess.STDOUT)
                ui=None;adapter=None;client=None
                try:
                    base=f"http://127.0.0.1:{port}"
                    client=httpx.Client(base_url=base,headers={"Authorization":"Bearer fixture-test-key"},trust_env=False,timeout=3)
                    deadline=time.monotonic()+80
                    while time.monotonic()<deadline:
                        if proc.poll() is not None: self.fail(log.read_text())
                        try:
                            r=client.get("/v1/info")
                            if r.is_success: break
                        except httpx.HTTPError: pass
                        time.sleep(.25)
                    else: self.fail(log.read_text())
                    self.assertEqual(r.json()["agent"],"orchestrator")
                    approvals=client.get("/v1/approvals/pending")
                    self.assertEqual(approvals.status_code,200,approvals.text)
                    self.assertEqual(approvals.json()["count"],0)
                    self.assertEqual(httpx.get(base+"/v1/info",trust_env=False).status_code,401)
                    adapter=Adapter(base,"fixture-test-key","fixture:latest",root,voice=False)
                    ui,url=make_ui_server(adapter,(ROOT/"ui"/"signature-final.html").read_text())
                    t=threading.Thread(target=ui.serve_forever,daemon=True);t.start()
                    origin,token=url.rsplit("/",1)
                    self.assertIn("window.pywebview",httpx.get(url,trust_env=False).text)
                    self.assertEqual(httpx.post(origin+"/rpc",json={"method":"send","args":["x"]},trust_env=False).status_code,403)
                    h={"Origin":origin,"X-Jarvis-Token":token}
                    reply=httpx.post(origin+"/rpc",headers=h,json={"method":"send","args":["Calculate 2+3*4"]},trust_env=False,timeout=35).json()
                    self.assertIn("14",reply["answer"],reply)
                    self.assertFalse(reply["result"]["execution_verified"])
                    self.assertTrue(any(m.get("role")=="tool" for b in OllamaFixture.requests for m in b["messages"]))
                    print("NATIVE CLI LOG:",log.read_text()[-3500:])
                finally:
                    if ui: ui.shutdown();ui.server_close()
                    if adapter: adapter.client.close()
                    if client: client.close()
                    proc.terminate()
                    try:proc.wait(timeout=10)
                    except subprocess.TimeoutExpired:proc.kill();proc.wait()
                    fake.shutdown();fake.server_close()
if __name__=="__main__":
    unittest.main()
