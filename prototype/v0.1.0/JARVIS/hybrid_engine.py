"""Optional HR-Presents inference policy; delegates all inference to native engines.

No agent, tool execution, task-specific answers or permission grants here.
"""
from __future__ import annotations
import asyncio, json, logging, os, threading, time
from dataclasses import dataclass
from urllib.parse import urlsplit
import httpx
from jarvis_reliability import usable
from openjarvis.core.registry import EngineRegistry
from openjarvis.engine._stubs import InferenceEngine, StreamChunk, ResponseFormat
from openjarvis.engine._base import estimate_prompt_tokens, EngineContextLengthError
from openjarvis.engine.ollama import OllamaEngine
from openjarvis.engine.litellm import LiteLLMEngine

LOCAL = "jarvis-local"
HYBRID = "jarvis-hybrid"
GROQ_MODELS = ("openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b")
KEY_NAMES = ("GROQ_API_KEY","GEMINI_API_KEY","GOOGLE_API_KEY","OPENAI_API_KEY","JARVIS_COMPAT_API_KEY")
LOG = logging.getLogger("jarvis.hybrid")

@dataclass(frozen=True, repr=False)
class Candidate:
    provider: str
    model: str
    key: str
    models_url: str
    tools: bool
    base: str | None = None

def checked_base(raw):
    p=urlsplit(raw)
    if p.scheme!="https" or not p.hostname or p.username or p.password or p.query or p.fragment:
        raise ValueError("Compatible endpoint must be an explicitly trusted HTTPS API base")
    return raw.rstrip("/")

def safe_model(raw):
    if not raw or len(raw)>160 or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-._/:" for c in raw):
        raise ValueError("Invalid configured provider model ID")
    return raw

def build_candidates(env):
    result=[]
    key=lambda n:env.get("JARVIS_HYBRID_"+n,"").strip()
    if key("GROQ_API_KEY"):
        for i, model in enumerate(GROQ_MODELS):
            # GPT-OSS models support native structured tools. Qwen's account
            # listing alone does not establish tool compatibility.
            result.append(Candidate("groq",model,key("GROQ_API_KEY"),"https://api.groq.com/openai/v1/models",i<2 or env.get("JARVIS_GROQ_QWEN_TOOLS")=="1"))
    gemini=env.get("JARVIS_GEMINI_MODEL","").strip()
    if gemini and (key("GEMINI_API_KEY") or key("GOOGLE_API_KEY")):
        result.append(Candidate("gemini",safe_model(gemini),key("GEMINI_API_KEY") or key("GOOGLE_API_KEY"),"https://generativelanguage.googleapis.com/v1beta/models",env.get("JARVIS_GEMINI_TOOLS")=="1"))
    model=env.get("JARVIS_OPENAI_MODEL","").strip()
    if model and key("OPENAI_API_KEY"):
        result.append(Candidate("openai",safe_model(model),key("OPENAI_API_KEY"),"https://api.openai.com/v1/models",env.get("JARVIS_OPENAI_TOOLS")=="1"))
    compat=env.get("JARVIS_COMPAT_MODEL","").strip()
    if compat and key("JARVIS_COMPAT_API_KEY"):
        base=checked_base(env.get("JARVIS_COMPAT_BASE",""))
        result.append(Candidate("compatible",safe_model(compat),key("JARVIS_COMPAT_API_KEY"),base+"/models",env.get("JARVIS_COMPAT_TOOLS")=="1",base))
    return result

class ProviderUnavailable(RuntimeError):
    pass

def classify(exc):
    """Return sanitized category and cooldown; never expose SDK error text."""
    code=getattr(exc,"status_code",None)
    if code is None:
        code=getattr(getattr(exc,"response",None),"status_code",None)
    if code in (401,403): return "authorization",600
    if code==429:
        headers=getattr(getattr(exc,"response",None),"headers",{}) or {}
        try: delay=max(60,min(900,int(float(headers.get("Retry-After",60)))))
        except (ValueError,TypeError,OverflowError):delay=60
        return "quota",delay
    if code in (400,404,413,422): return "request/model rejected",120
    if code in (408,409,500,502,503,504) or isinstance(code,int) and code>=500: return "service",45
    if isinstance(exc,(httpx.TransportError,TimeoutError,ConnectionError)) or type(exc).__name__ in ("APIConnectionError","Timeout","APITimeoutError","ServiceUnavailableError"):return "connectivity",45
    # Unexpected programming/security errors are not retryable or fallbackable.
    return None,0

class Availability:
    def __init__(self, clock=time.monotonic):
        self.clock=clock
        self.lock=threading.RLock()
        self.cache={}
        self.cooldown={}
    def ready(self,c):
        with self.lock:
            if self.cooldown.get((c.provider,c.model),0)>self.clock() or self.cooldown.get((c.provider,c.models_url),0)>self.clock():return False
            cached=self.cache.get((c.provider,c.models_url))
            return None if not cached or cached[0]<=self.clock() else c.model in cached[1]
    def fail(self,c,category,seconds):
        with self.lock:
            k=(c.provider,c.models_url if category in ("authorization","connectivity","service") else c.model)
            self.cooldown[k]=self.clock()+seconds
        LOG.warning("Hybrid %s/%s unavailable: %s; cooldown %ss",c.provider,c.model,category,seconds)
    def discover(self,c):
        known=self.ready(c)
        if known is not None:return known
        headers={"x-goog-api-key":c.key} if c.provider=="gemini" else {"Authorization":"Bearer "+c.key}
        try:
            with httpx.Client(timeout=3.5,trust_env=False,follow_redirects=False) as client:
                with client.stream("GET",c.models_url,headers=headers) as response:
                    response.raise_for_status()
                    data=bytearray()
                    for chunk in response.iter_bytes():
                        data.extend(chunk)
                        if len(data)>2_000_000:raise ProviderUnavailable("model catalog too large")
            body=json.loads(data)
            if c.provider=="gemini":
                ids={x["name"].removeprefix("models/") for x in body["models"] if "generateContent" in x.get("supportedGenerationMethods",[])}
            else:
                ids={x["id"] for x in body["data"] if x.get("active",True) is not False}
        except Exception as exc:
            category,delay=classify(exc)
            self.fail(c,category or "catalog unavailable",delay or 60)
            return False
        with self.lock:self.cache[(c.provider,c.models_url)]=(self.clock()+300,ids)
        return c.model in ids

def cloud_order(candidates,tools=False,structured=False):
    # Strongest verified tool-capable option first for tool or structured requests;
    # cheap fast 20B first for ordinary text. Other integrations are configurable.
    rank={"openai/gpt-oss-120b":0,"openai/gpt-oss-20b":1} if tools or structured else {"openai/gpt-oss-20b":0,"qwen/qwen3.8-27b":1,"openai/gpt-oss-120b":2}
    return sorted((c for c in candidates if not (tools or structured) or c.tools),key=lambda c:rank.get(c.model,3))

def tool_fragments(calls):
    return [{"index":i,"id":v.get("id",""),"type":"function","function":{"name":v.get("name",""),"arguments":v.get("arguments","{}")}} for i,v in enumerate(calls or [])]

@EngineRegistry.register("jarvis-hybrid")
class HybridEngine(InferenceEngine):
    engine_id="jarvis-hybrid"
    is_cloud=True # NEVER treated as a locally bypassable security path
    def __init__(self, *, env=None, local=None, capability=None, make_cloud=None):
        env=os.environ if env is None else env
        self.enabled=env.get("JARVIS_HYBRID_AUTHORIZED")=="1"
        self.candidates=build_candidates(env) if self.enabled else []
        self.local_models=list(dict.fromkeys([safe_model(env.get("JARVIS_HYBRID_LOCAL_MODEL","qwen3.5:2b")), "qwen3.5:2b","qwen3.5:4b"]))
        self.num_ctx=max(4096,min(32768,int(env.get("JARVIS_NUM_CTX","16384"))))
        self.local=local if local is not None else OllamaEngine(host="http://127.0.0.1:11434",timeout=180)
        self.availability=capability or Availability()
        self.make_cloud=make_cloud or (lambda c:LiteLLMEngine(api_base=c.base))
        self.providers={}
        self.priority=env.get("JARVIS_CLOUD_PRIORITY","groq,gemini,openai,compatible").split(",")
        if sorted(self.priority)!=sorted(("groq","gemini","openai","compatible")):raise ValueError("JARVIS_CLOUD_PRIORITY must list all four providers once")
    def list_models(self):
        return [LOCAL,HYBRID] if self.enabled else [LOCAL]
    def can_serve(self,model):return model in self.list_models() or model in self.local_models
    def health(self):
        # Actual catalog check happens only after approved request. Startup can
        # succeed during an outage to permit automatic recovery.
        return bool(self.candidates) or self.local.health()
    def generate(self,messages,*,model,temperature=.7,max_tokens=1024,**kwargs):
        if not self.can_serve(model):raise ValueError("Unknown or unauthorized hybrid model alias")
        tools=kwargs.get("tools");rf=kwargs.get("response_format")
        has_images=any(getattr(m,"images",None) or isinstance(getattr(m,"content",None),list) for m in messages)
        # Only pass request semantics to the provider; never accept arbitrary
        # endpoint, key, callbacks or provider-routing overrides from a caller.
        options={k:kwargs[k] for k in ("tools","tool_choice","response_format","stop") if kwargs.get(k) is not None}
        if isinstance(rf,ResponseFormat):
            options["response_format"]={"type":rf.type}
            if rf.type=="json_schema":options["response_format"]["json_schema"]=rf.schema
        if model==HYBRID and self.enabled and not has_images:
            attempts=0; probes=0; per_provider={}
            for c in sorted(cloud_order(self.candidates,bool(tools),bool(rf)),key=lambda c:self.priority.index(c.provider)):
                if attempts>=3 or probes>=6:break
                if per_provider.get(c.provider,0)>=2:continue
                probes+=1
                if not self.availability.discover(c):continue
                attempts+=1
                per_provider[c.provider]=per_provider.get(c.provider,0)+1
                engine=self.providers.setdefault((c.provider,c.model),self.make_cloud(c))
                actual=("openai" if c.provider=="compatible" else c.provider)+"/"+c.model
                try:
                    result=engine.generate(messages,model=actual,temperature=temperature,max_tokens=max_tokens,
                        **options,api_key=c.key,timeout=10,num_retries=0)
                except Exception as exc:
                    category,delay=classify(exc)
                    if category is None:raise ProviderUnavailable("Native provider failed unexpectedly; no inference replay") from None
                    self.availability.fail(c,category,delay)
                    continue
                if not usable(result, bool(tools)):
                    self.availability.fail(c,"empty or invalid completion",30)
                    continue
                print(f"[JARVIS] Inference completed via {c.provider}/{c.model}",flush=True)
                return result
        try:
            installed=set(self.local.list_models())
            selected=next((m for m in ([model] if model in self.local_models else [])+self.local_models if m in installed),None)
            if not selected:raise ProviderUnavailable("No configured local Qwen model is installed")
            # Refuse likely context overflow rather than silently discarding
            # history, tool schemas or evidence during offline recovery.
            estimate=estimate_prompt_tokens(messages)+len(json.dumps(tools or [],ensure_ascii=False))//3+512
            if not has_images and estimate+max_tokens>self.num_ctx:
                raise EngineContextLengthError("Offline local context budget exceeded; start a fresh chat or increase JARVIS_NUM_CTX within RAM limits")
            print(f"[JARVIS] Inference via local Ollama/{selected}",flush=True)
            result=self.local.generate(messages,model=selected,temperature=temperature,max_tokens=max_tokens,
                **options,num_ctx=self.num_ctx,think=False)
            if not usable(result, bool(tools)):
                print("[JARVIS] Local inference returned no usable completion",flush=True)
                return {"content":"", "tool_calls":[], "finish_reason":"stop", "usage":{}}
            print(f"[JARVIS] Inference completed via ollama/{selected}",flush=True)
            return result
        except (ProviderUnavailable,EngineContextLengthError):raise
        except Exception:raise ProviderUnavailable("Local Ollama inference unavailable; start Ollama and verify installed models") from None
    async def stream(self,messages,*,model,**kwargs):
        result=await asyncio.to_thread(self.generate,messages,model=model,**kwargs)
        if result.get("content"):yield result["content"]
    async def stream_full(self,messages,*,model,**kwargs):
        # Buffer ONE genuine native completion; no retry after downstream output.
        result=await asyncio.to_thread(self.generate,messages,model=model,**kwargs)
        yield StreamChunk(content=result.get("content"),tool_calls=tool_fragments(result.get("tool_calls")) or None,
            finish_reason=result.get("finish_reason") or "stop",usage=result.get("usage"),
            content_blocks=result.get("content_blocks"),tool_results=result.get("tool_results"))
    def close(self):
        self.local.close()
        for engine in self.providers.values():engine.close()
