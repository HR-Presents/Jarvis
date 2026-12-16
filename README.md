<div align="center">

<img src="assets/banner.svg" alt="JARVIS — autonomous personal intelligence" width="100%" />

**Voice-first intelligence with native Windows execution.**

[Architecture](#architecture) · [Intelligence](#intelligence) · [Engineering](#engineering) · [Technology](#technology)

</div>

## Overview

JARVIS connects natural-language reasoning to real computer operations. Its hybrid runtime combines local speech models, cloud and local language models, and deterministic Windows tools to generate software, retrieve online evidence and execute supported desktop tasks.

## Core systems

| System | Engineering capability |
|:--|:--|
| **Software engineering** | Multi-file Python generation, syntax validation, controlled execution, diagnostics and recovery. |
| **Research** | Query expansion, search, content extraction, evidence analysis and saved reports. |
| **Windows automation** | Application discovery, window management, desktop interaction, file operations and telemetry. |
| **Voice** | Local recognition and neural speech synthesis with native speech fallback. |
| **Conversational intelligence** | Hybrid inference, contextual interaction and structured task planning. |

## Architecture

<img src="assets/architecture.svg" alt="Logical system architecture" width="100%" />

The runtime separates interpretation from execution. Supported native commands can bypass model inference; sensitive actions require authorization. Outcome processing distinguishes confirmed results from accepted or unverified actions.

## Intelligence

<img src="assets/intelligence.svg" alt="Hybrid intelligence routing" width="100%" />

Gemini provides cloud reasoning, while Qwen through Ollama provides local inference and fallback. Structured workflows coordinate supported tools rather than granting unrestricted system access.

<img src="assets/voice.svg" alt="Neural voice pipeline" width="100%" />

## Engineering

Development demonstrations include:

| Operation | Observed result |
|:--|:--|
| Generate and run a Python calculator | `Result: 42.0` · exit code `0` |
| Launch Notepad and write text | Content verified in the window and on disk |
| Retrieve system information | Native Windows telemetry returned |
| Conduct online research | Search results retrieved and reports saved |
| Neural speech | Local Kokoro speech generated and played |

The local interface supports voice, text, approvals, task state and source-linked results. Local HTTP authentication, credential management, workspace boundaries and cooperative cancellation provide operational controls; they do not constitute a full OS sandbox.

## Technology

| Layer | Technologies |
|:--|:--|
| Runtime | Python 3.12 · SQLite |
| Intelligence | Gemini · Qwen · Ollama |
| Speech | Faster Whisper · Kokoro 82M · PyTorch · SoundDevice |
| Desktop | Win32 · UI Automation · PyAutoGUI · psutil |
| Research | DDGS · HTTPX · Trafilatura |
| Interface | HTML · CSS · JavaScript · localhost HTTP |

<sub>Development status: core capabilities demonstrated; complex workflows, application verification, research synthesis and client deployment remain under validation. External service limits apply.</sub>

---

<div align="center">

**[HR-Presents](https://github.com/HR-Presents)**

Intelligence systems · Software engineering · Automation

</div>
