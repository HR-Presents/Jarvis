"""Process-local registration of an optional native inference engine extension."""
import importlib
import os
import sys

def main():
    if os.environ.get("JARVIS_HYBRID_AUTHORIZED") not in ("0","1"):
        raise SystemExit("Start hybrid mode through Start-JARVIS.cmd")
    from hybrid_engine import HybridEngine
    if os.environ.get("JARVIS_HYBRID_AUTHORIZED")=="1":
        try:
            import litellm
            litellm.telemetry=False
            litellm.suppress_debug_info=True
            litellm.set_verbose=False
        except ImportError:
            raise SystemExit("Native LiteLLM optional dependency missing; install the official inference-litellm extra first")
    from openjarvis.core.config import load_config
    from openjarvis.security.guardrails import GuardrailsEngine
    from openjarvis import security
    cfg=load_config()
    if not (cfg.security.enabled and cfg.security.scan_input and cfg.security.scan_output
            and (cfg.security.secret_scanner or cfg.security.pii_scanner)
            and not cfg.security.local_engine_bypass and not cfg.security.local_tool_bypass
            and cfg.security.capabilities.enabled and cfg.security.capabilities.default_deny):
        raise SystemExit("Hybrid mode requires the existing native security scans and default-deny capabilities; review configuration without weakening it.")
    original=security.setup_security
    def enforced(*args,**kwargs):
        sec=original(*args,**kwargs)
        if not isinstance(sec.engine,GuardrailsEngine) or sec.capability_policy is None:
            raise RuntimeError("Hybrid mode refuses missing native security enforcement")
        return sec
    security.setup_security=enforced
    # The official serve command otherwise appends unwrapped discovered engines
    # to MultiEngine. Restrict discovery only in this child process; the selected
    # registered engine still delegates to native providers and native Ollama.
    mod=importlib.import_module("openjarvis.cli.serve")
    mod.discover_engines=lambda config: []
    from openjarvis.cli import main as native_main
    native_main()

if __name__=="__main__":main()
