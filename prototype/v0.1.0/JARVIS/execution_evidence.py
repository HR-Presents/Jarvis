"""HR-Presents owner-facing evidence adapter; no inference or model dispatch."""
from __future__ import annotations
import base64, hashlib, json, os, stat, time, tomllib
from pathlib import Path, PurePosixPath
from datetime import datetime

MAX_FILE = 1024 * 1024
MAX_FILES = 200
MAX_TOTAL = 8 * MAX_FILE

def _ordinary(path: Path, directory=False):
    s = path.lstat()
    if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & 0x400:
        raise ValueError("Links and Windows reparse points are not permitted")
    if not (stat.S_ISDIR(s.st_mode) if directory else stat.S_ISREG(s.st_mode)):
        raise ValueError("Not an ordinary directory/file")
    if not directory and s.st_nlink != 1:
        raise ValueError("Hard-linked files are not permitted")
    return s

def safe_file(root: Path, relative: str):
    if not isinstance(relative, str) or not relative or len(relative)>512 or any(c in relative for c in "\\:\x00"):
        raise ValueError("Use a workspace-relative forward-slash path")
    parts=relative.split("/")
    if any(not p or p in (".","..") or p.endswith((".", " ")) for p in parts):
        raise ValueError("Invalid relative path")
    _ordinary(root, True)
    p=root
    for i, part in enumerate(parts):
        p=p/part
        _ordinary(p, i<len(parts)-1)
    if not p.resolve().is_relative_to(root.resolve()):
        raise ValueError("Outside workspace")
    return p

def read_file(root, relative, *, inspect_memory=False):
    p=safe_file(root,relative)
    if not inspect_memory:
        from openjarvis.security.file_policy import is_sensitive_file
        if is_sensitive_file(p): raise ValueError("Sensitive file denied")
    before=_ordinary(p)
    if before.st_size>MAX_FILE: raise ValueError("File exceeds 1 MiB limit")
    with p.open("rb") as f:
        opened=os.fstat(f.fileno())
        if (opened.st_dev,opened.st_ino)!=(before.st_dev,before.st_ino): raise ValueError("File changed")
        data=f.read(MAX_FILE+1)
        after=os.fstat(f.fileno())
    if len(data)>MAX_FILE or (after.st_size,after.st_mtime_ns)!=(before.st_size,before.st_mtime_ns) or safe_file(root,relative)!=p:
        raise ValueError("File changed during read")
    return data

def digest(data): return hashlib.sha256(data).hexdigest()

def snapshot(root):
    root=Path(root)
    files={}; scanned=0; size=0; partial=False
    if not root.exists(): return {"files":files,"partial":False}
    _ordinary(root,True)
    for folder,dirs,names in os.walk(root,followlinks=False):
        scanned+=len(dirs)
        if scanned>MAX_FILES:return {"files":files,"partial":True}
        accepted=[d for d in sorted(dirs) if _is_dir(Path(folder)/d)]
        if len(accepted)!=len(dirs):partial=True
        dirs[:]=accepted
        for name in sorted(names):
            scanned+=1
            if scanned>MAX_FILES or size>=MAX_TOTAL: return {"files":files,"partial":True}
            rel=(Path(folder)/name).relative_to(root).as_posix()
            try:
                data=read_file(root,rel)
                size+=len(data)
                files[rel]={"bytes":len(data),"sha256":digest(data)}
            except (OSError,ValueError): partial=True
    return {"files":files,"partial":partial}

def _is_dir(p):
    try: _ordinary(p,True); return True
    except (ValueError,OSError): return False

def changes(before,after):
    a,b=before["files"],after["files"]
    return {"created":[{"path":p,**b[p]} for p in b.keys()-a.keys()],
            "changed":[{"path":p,**b[p]} for p in b.keys()&a.keys() if a[p]!=b[p]],
            "removed_paths":sorted(a.keys()-b.keys()) if not after["partial"] else [],
            "partial":before["partial"] or after["partial"]}

def identify_trace(traces,previous,query,answer,start,end):
    # Upstream lacks an ID joining completion to trace. Exact pair and fresh
    # interval are necessary, never sufficient for cryptographic attribution.
    if not traces or not isinstance(previous,set): return None
    matches=[]
    for t in traces:
        try:
            ts=datetime.fromisoformat(t["created_at"].replace("Z","+00:00")).timestamp()
            if t["id"] not in previous and start<=ts<=end and t["query"]==query and t["result"]==answer:
                matches.append(t)
        except (KeyError,TypeError,ValueError): continue
    # Other runs in the interval can contaminate upstream event-bus traces.
    concurrent=[t for t in traces if t.get("id") not in previous]
    return matches[0] if len(matches)==1 and len(concurrent)==1 else None

def report(trace,delta,root):
    result={"trace_correlation":"unique matching native trace (not request-ID bound)" if trace else "unavailable or ambiguous",
            "trace_id":trace.get("id") if trace else None,"tool_observations":[],
            "workspace_changes":delta,"task_completion_verified":False,
            "note":"Workspace changes are observed, not attributed to the model. Tool results are not proof that the entire request succeeded."}
    if trace:
        for s in trace.get("steps",[]):
            if s.get("step_type")!="tool_call":continue
            i,o=s.get("input",{}),s.get("output",{})
            item={"tool":i.get("tool"),"success":o.get("success") is True}
            # No raw arguments, secrets, or tool output persisted to chat history.
            args=i.get("arguments",{})
            if item["tool"] in ("file_write","file_read") and isinstance(args,dict) and isinstance(args.get("path"),str):
                try:
                    p=Path(args["path"])
                    rel=p.relative_to(root).as_posix() if p.is_absolute() else p.as_posix()
                    data=read_file(root,rel)
                    item["workspace_file"]={"path":rel,"bytes":len(data),"sha256":digest(data)}
                    if item["tool"]=="file_write" and args.get("mode","write")=="write" and isinstance(args.get("content"),str):
                        item["exact_content_match"]=data==args["content"].encode("utf-8") or (os.name=="nt" and data==args["content"].replace("\n","\r\n").encode("utf-8"))
                except (ValueError,OSError): item["workspace_file"]="not verified"
            result["tool_observations"].append(item)
    return result

def test_bundle(root, files, entry, expected=None):
    """Generate a native Docker Python payload from exact host file bytes."""
    if not isinstance(files,list) or not 1<=len(files)<=20 or any(not isinstance(f,str) for f in files) or len(set(files))!=len(files) or entry not in files or not entry.endswith(".py"):
        raise ValueError("Select 1–20 files and a Python entry point")
    payload={}; manifest={}; total=0
    for f in files:
        data=read_file(root,f);total+=len(data)
        if total>64_000: raise ValueError("Selected files exceed 64 kB test limit")
        payload[f]=base64.b64encode(data).decode("ascii")
        manifest[f]=digest(data)
        if expected is not None and expected.get(f)!=manifest[f]:raise ValueError("Selected file changed; refresh inventory")
    # runpy executes only the selected copied entry, with no host mounts.
    code=("import base64, hashlib, pathlib, os, sys, runpy\n"
          "root=pathlib.Path('/tmp/jarvis-project'); root.mkdir()\n"
          f"files={payload!r}\nexpected={manifest!r}\n"
          "for name,encoded in files.items():\n"
          " p=root/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(base64.b64decode(encoded)); assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[name]\n"
          "os.chdir(root); sys.path.insert(0,str(root))\n"
          f"sys.path.insert(0,str((root/{entry!r}).parent)); sys.argv=[{entry!r}]; runpy.run_path(str(root/{entry!r}),run_name='__main__')\n")
    return code,manifest

def docker_allowed(root, agent="orchestrator"):
    # Owner action still requires existing native explicit tool grant. Never
    # change the config, policy, native tool defaults or install dependencies.
    cfg=tomllib.loads((root/"data/openjarvis/config.toml").read_text(encoding="utf-8"))
    sec=cfg.get("security",{}); cap=sec.get("capabilities",{})
    if not sec.get("enabled") or not cap.get("enabled") or not cap.get("default_deny") or sec.get("local_tool_bypass"):
        return False
    if "code_interpreter_docker" not in str(cfg.get("tools",{}).get("enabled","")).split(","): return False
    dirs=sec.get("allowed_dirs",[])
    if not isinstance(dirs,list) or not any((root/"workspace").resolve().is_relative_to(Path(d).resolve()) for d in dirs if isinstance(d,str) and d):return False
    from openjarvis.security.capabilities import CapabilityPolicy
    policy=CapabilityPolicy(policy_path=str(cap["policy_path"]),default_deny=True)
    return policy.check(agent,"code:execute","code_interpreter_docker")

def execute_test(root,files,entry,expected,agent="orchestrator"):
    if not docker_allowed(root,agent): raise ValueError("Native Docker tool must already be enabled and granted")
    if not isinstance(expected,dict):raise ValueError("Missing file hashes")
    code,manifest=test_bundle(root/"workspace",files,entry,expected)
    from openjarvis.tools.code_interpreter_docker import DockerCodeInterpreterTool
    r=DockerCodeInterpreterTool().execute(code=code)
    return {"runner":"official OpenJarvis DockerCodeInterpreterTool","files":manifest,"entry":entry,
            "success":r.success,"exit_code":r.metadata.get("exit_code"),"output":r.content,
            "note":"Exit status only; test assertions must be in the selected script. Container files are ephemeral; host files are not modified."}

def native_facts(root):
    # Read-only owner inspection. Do not merge facts into document store or
    # inject quarantined text into any model prompt.
    home=root/"data/openjarvis"
    out={"document_store":"Separate native /v1/memory endpoints","explicit_memory":"","automatic_facts":[]}
    for filename in ("MEMORY.md","memory_facts.jsonl"):
        if not (home/filename).exists():continue
        data=read_file(home,filename,inspect_memory=True).decode("utf-8")
        if filename=="MEMORY.md":out["explicit_memory"]=data
        else:
            out["automatic_facts"]=[json.loads(l) for l in data.splitlines() if l.strip()][:200]
    return out
