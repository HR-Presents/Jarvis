# JARVIS v0.1.0 — Functional Prototype

**HR-Presents · Powered by OpenJarvis · Windows x64**

A working demonstration of a local-first personal AI assistant. This is an early prototype, not a production-ready autonomous Windows controller.

## Capabilities demonstrated

- Conversational assistant with hybrid Groq/Gemini-compatible inference and Ollama Qwen fallback (provider availability and credentials required).
- Limited Windows automation: launch supported applications and inspect CPU, GPU and RAM.
- Internet search via native OpenJarvis tools; sources and summaries should be independently checked.
- Workspace file creation and Python engineering, with isolated Docker unittest execution and recorded evidence. A calculator project was generated and its five tests passed both in the isolated runner and independently on Windows.
- Native memory integration, local Faster Whisper and Kokoro speech, and the custom JARVIS orbital interface. Voice playback was verified on the development installation after dependency correction.

## Installation

1. Download `JARVIS-v0.1.0-Setup-NSIS.exe` from the GitHub release. Compare its SHA-256 with `SHA256SUMS.txt`. The prototype installer is unsigned; obtain it only from the official HR-Presents repository.
2. Install 64-bit Python 3.12 (with the `py` launcher), Ollama, Rust 1.88+ and Microsoft C++ Build Tools with Windows SDK. Install Docker Desktop with Linux containers for isolated code tests. Internet and disk space are required for dependencies and model downloads. Ollama models and third-party runtimes are not bundled.
3. Start Ollama and Docker. Run `ollama pull qwen3.5:4b` (or `ollama pull qwen3.5:2b` for smaller hardware).
4. Run the EXE and select **Install runtime dependencies**. Wait for the native Rust, speech and dependency checks to finish. If the step fails, fix the prerequisite and use **Repair Dependencies** from the Start menu. First-time model and dependency downloads can take substantial time.
5. Launch JARVIS from the Start menu. The shortcut selects local Qwen 4B and explicitly enables the existing browser, Docker and limited Windows tool grants. It requires Docker to be ready. Keep the console open and stop older JARVIS instances before starting another.

For a lighter local start or to avoid enabling optional tools, open PowerShell in the installed JARVIS folder:

```powershell
.\Start-JARVIS.cmd --model qwen3.5:2b
```

To enable optional hybrid cloud inference, obtain your own API keys from [Groq Console](https://console.groq.com/keys) and [Google AI Studio](https://aistudio.google.com/app/apikey). In PowerShell, enter only the provider keys you wish to use; never post them in chat, issues or source code:

```powershell
$key = Read-Host 'Groq API key' -AsSecureString
$env:GROQ_API_KEY = [System.Net.NetworkCredential]::new('', $key).Password
Remove-Variable key
$key = Read-Host 'Gemini API key' -AsSecureString
$env:GEMINI_API_KEY = [System.Net.NetworkCredential]::new('', $key).Password
Remove-Variable key
.\Start-JARVIS.cmd --hybrid --allow-cloud --model qwen3.5:2b --browser --docker-code --windows-tools
```

`--allow-cloud` is explicit consent for this launch to process prompts, bounded workspace metadata, chat history, memory context and permitted tool results with configured providers. Restart without it to revoke cloud inference. Native tool grants and approvals remain separate; inspect or revoke permissions in the existing settings/configuration. Manual engineering remains local. Internet research and dependency/model downloads can use the network even in local inference mode. API quotas, connectivity and service availability apply.

## Files, privacy and removal

The runtime keeps configuration, memory and chat data in `data` and generated files in `workspace`, under the installed JARVIS folder. Keep the private session URL and credentials private. No developer keys, private workspace, chat history, installed virtual environment or model caches are shipped. The NSIS uninstall entry removes shortcuts, registration and launcher files while retaining the remaining files/data by design. Back up personal data before manually removing the remaining installation directory. The installer does not remove shared Python, Ollama, Docker, Rust or C++ tools.

## Known limitations

The prototype supports a limited set of registered Windows actions, not unrestricted desktop control; engineering and web-search answers still need review. Cloud providers may fail or fall back locally. Model context, tool selection, speech and timing depend on hardware and provider behavior. The demonstrated tests do not certify all features or clean-machine installation on arbitrary hardware. The dependency installer resolves packages at setup time; builds are not guaranteed bit-for-bit reproducible.

## Source and attribution

The vendored [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) snapshot is included in `OpenJarvis/` with its original [Apache 2.0 license](OpenJarvis/LICENSE) and existing source notices. HR-Presents supplies the JARVIS UI, launch/compatibility integration, engineering workflow and limited Windows adapters; some vendored Python integration files were modified by the JARVIS project. The upstream source is not represented as authored by HR-Presents. This source export is the working prototype snapshot, not a complete upstream Git checkout. Runtime files and build output are excluded.
