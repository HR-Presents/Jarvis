"""Launch upstream OpenJarvis CLI unchanged, then the existing UI transport."""
from __future__ import annotations
import argparse
import re
import os
import secrets
import socket
import subprocess
import sys
import time
import threading
import webbrowser
import httpx
from native_config import ROOT, HOME, WORKSPACE, environment, initialize
from native_proxy import create_app, run_ui, KEYS

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1",0))
        return s.getsockname()[1]

def main():
    p=argparse.ArgumentParser(description="JARVIS: native OpenJarvis backend")
    p.add_argument("--hybrid",action="store_true",help="Use native cloud providers with local Qwen fallback; requires --allow-cloud for cloud processing")
    p.add_argument("--agent",default="orchestrator")
    p.add_argument("--engine",default="ollama")
    p.add_argument("--model",default="qwen3.5:4b")
    p.add_argument("--browser",action="store_true",help="Persistently authorize native browser tools")
    p.add_argument("--docker-code",action="store_true",help="Persistently authorize native isolated Docker interpreter")
    p.add_argument("--windows-tools",action="store_true",help="Authorize limited Windows app launch and hardware inspection")
    p.add_argument("--no-voice",action="store_true")
    p.add_argument("--allow-cloud",action="store_true",help="Authorize cloud inference for this launch (hybrid: prompts, bounded workspace metadata, chat/history, memory context and permitted tool results)")
    p.add_argument("--no-browser-open",action="store_true")
    p.add_argument("--native-ui",action="store_true",help=argparse.SUPPRESS) # accepted for previous launch commands; only one UI
    p.add_argument("--ui-port",type=int,default=0,help="Local UI port (0 chooses a currently bindable port)")
    args=p.parse_args()
    env=environment()
    cloud_env=env.copy()
    if not args.ui_port:args.ui_port=free_port()
    if args.hybrid:
        if args.engine!="ollama":p.error("--hybrid manages its own engine; omit --engine or use ollama")
        if args.model not in ("qwen3.5:4b","qwen3.5:2b","jarvis-engineering:latest"):
            p.error("Hybrid fallback must use an installed Qwen model")
        # Saved native credentials could enable a direct alternate provider; do
        # not rewrite or delete them. Fail closed and keep legacy mode available.
        import tomllib
        stored=HOME/"cloud-keys.env"
        if stored.exists() and any(x.strip() and not x.lstrip().startswith("#") and "=" in x for x in stored.read_text(encoding="utf-8").splitlines()):
            p.error("Hybrid requires session environment keys, not saved native cloud keys; review existing keys or use ordinary launch.")
        stored=HOME/"credentials.toml"
        if stored.exists():
            with stored.open("rb") as f: sections=tomllib.load(f)
            if any(k in KEYS or k=="JARVIS_COMPAT_API_KEY" for v in sections.values() if isinstance(v,dict) for k in v):
                p.error("Hybrid requires session environment inference keys; saved native provider keys detected.")
        for k in (*KEYS,"JARVIS_COMPAT_API_KEY"):
            value=env.pop(k,None)
            env.pop("JARVIS_HYBRID_"+k,None)
            if args.allow_cloud and value and k in ("GROQ_API_KEY","GEMINI_API_KEY","GOOGLE_API_KEY","OPENAI_API_KEY","JARVIS_COMPAT_API_KEY"):
                env["JARVIS_HYBRID_"+k]=value
        env["JARVIS_HYBRID_AUTHORIZED"]="1" if args.allow_cloud else "0"
        env["JARVIS_HYBRID_LOCAL_MODEL"]=args.model
        env.setdefault("JARVIS_NUM_CTX","16384")
        env["LITELLM_LOCAL_MODEL_COST_MAP"]="True"
        env["LITELLM_LOG"]="ERROR"
        env["LITELLM_TELEMETRY"]="False"
        # Hybrid --allow-cloud is explicit session-wide consent for the disclosed
        # inference data scope. Native execution permissions remain separate.
        if args.allow_cloud:
            print("[JARVIS] SESSION CLOUD CONSENT: --allow-cloud authorizes configured Groq/Gemini/OpenAI-compatible providers to process prompts, bounded workspace metadata (paths, sizes, test counts and import names) for routing, chat/history, injected memory context and permitted tool results for this launch. No repeated discovery confirmation. Engineering and native tool approvals remain unchanged. Manual engineering remains local. To revoke cloud inference, stop JARVIS and restart without --allow-cloud.",flush=True)
        args.engine="jarvis-hybrid"
        args.model="jarvis-local"

    # Load the unchanged official source for native registry validation.
    sys.path.insert(0,env["PYTHONPATH"])
    os.environ.update({k:v for k,v in env.items() if k.startswith("OPENJARVIS_") or k=="HF_HOME"})
    if args.docker_code:
        docker_info = subprocess.run(["docker","info","--format","{{.OSType}}"],check=True,timeout=20,capture_output=True,text=True)
        if docker_info.stdout.strip() != "linux":
            p.error("Native Docker interpreter requires Linux containers.")
    initialize(args.browser,args.docker_code)
    if args.windows_tools:
        from jarvis_windows_config import enable_windows_tools
        enable_windows_tools(HOME)
        env["JARVIS_WINDOWS_TOOLS"] = "1"
    else:
        env.pop("JARVIS_WINDOWS_TOOLS", None)
    if not args.allow_cloud:
        for k in KEYS:
            env.pop(k,None)
        if args.engine in ("cloud","litellm","nim"):
            p.error("Explicit cloud engine requires --allow-cloud.")
        # Native engine discovery may still discover other local servers.
        # Native saved keys are restored by upstream from its isolated home.
        # Prevent a misleading local-only claim after configuring cloud keys.
        import tomllib
        cloud_file = HOME / "cloud-keys.env"
        if cloud_file.exists() and any(line.strip() and not line.lstrip().startswith("#") and "=" in line for line in cloud_file.read_text(encoding="utf-8").splitlines()):
            p.error("Saved cloud key file detected. Use --allow-cloud or review native configuration before starting.")
        credentials = HOME / "credentials.toml"
        if credentials.exists():
            with credentials.open("rb") as f:
                sections = tomllib.load(f)
            cloud_keys = KEYS
            if any(key in cloud_keys and value for section in sections.values() if isinstance(section,dict) for key,value in section.items()):
                p.error("Saved cloud credentials detected. Use --allow-cloud explicitly or remove them using native tools.")
    import openjarvis.agents  # register official agents; no local replacements
    from openjarvis.core.registry import AgentRegistry
    if not AgentRegistry.contains(args.agent):
        p.error("Unknown native agent: "+args.agent)
    key=secrets.token_urlsafe(48)
    env["OPENJARVIS_API_KEY"]=key
    port=free_port()
    address=f"http://127.0.0.1:{port}"
    cmd=[sys.executable,*([str(ROOT/"hybrid_serve.py")] if args.hybrid else ["-m","openjarvis.cli"]),"serve","--host","127.0.0.1","--port",str(port),
         "--engine",args.engine,"--model",args.model,"--agent",args.agent]
    print("[JARVIS] Starting original OpenJarvis CLI:", " ".join(cmd[1:]),flush=True)
    proc=subprocess.Popen(cmd,env=env,cwd=WORKSPACE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding="utf-8",errors="replace")
    agent_failed=threading.Event()
    # Session-wide last successful inference, not per-message attribution.
    inference_lock=threading.Lock()
    last_inference=None
    def inference_status():
        with inference_lock:
            return dict(last_inference) if last_inference else None
    def forward_output():
        nonlocal last_inference
        for line in proc.stdout:
            print(line,end="",flush=True)
            match=re.fullmatch(r"\[JARVIS\] Inference completed via (groq|gemini|openai|compatible|ollama)/([A-Za-z0-9._:/-]{1,160})",line.strip())
            if match:
                with inference_lock:
                    last_inference={"provider":match[1],"model":match[2]}
            if "failed to load:" in line and "Agent '" in line:
                agent_failed.set()
    threading.Thread(target=forward_output,daemon=True).start()
    client=httpx.Client(base_url=address,headers={"Authorization":"Bearer "+key},trust_env=False,timeout=5)
    server=None
    try:
        deadline=time.monotonic()+180
        while time.monotonic()<deadline:
            if agent_failed.is_set():
                raise RuntimeError("Native agent failed to instantiate; refusing engine-only fallback.")
            if proc.poll() is not None:
                raise RuntimeError("Native backend exited. Read the console above.")
            try:
                r=client.get("/v1/info")
                if r.is_success and r.json().get("model"):
                    info=r.json()
                    if agent_failed.is_set():
                        raise RuntimeError("Native agent failed to load.")
                    break
            except (httpx.HTTPError,ValueError):
                pass
            time.sleep(.5)
        else:
            raise RuntimeError("Native backend startup timed out.")
        print("[JARVIS] Native API ready:",info,flush=True)
        server,url=create_app(address,key,ROOT,port=args.ui_port,allow_cloud=args.allow_cloud,cloud_env=cloud_env if args.hybrid else env,voice=not args.no_voice,agent=args.agent,hybrid=args.hybrid,inference_status=inference_status)
        # Open only after aiohttp has bound the stable UI port.
        import asyncio
        async def open_ui(app):
            async def later():
                await asyncio.sleep(.8)
                print("Private UI URL (do not share):",url,flush=True)
                if not args.no_browser_open:
                    webbrowser.open_new_tab(url)
                print("[JARVIS] Unified JARVIS signature interface ready.",flush=True)
            asyncio.create_task(later())
        server.on_startup.append(open_ui)
        run_ui(server,args.ui_port)
    except KeyboardInterrupt:
        pass
    finally:
        client.close()
        if proc.poll() is None:
            proc.terminate()
            try: proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()

if __name__=="__main__": main()
