# JARVIS

**Voice-first intelligence with native Windows execution.**

A Windows desktop assistant developed by [HR-Presents](https://github.com/HR-Presents), connecting hybrid language-model inference to controlled software engineering, online research and desktop operations.

> Development showcase · Phase 5.1 architecture · Live target-device validation remains in progress.

## Core capabilities

| System | Capability |
|---|---|
| Software engineering | Multi-file Python generation, syntax checks, reviewed execution, repair proposals and revision restoration |
| Research | Search, page extraction, evidence ranking, citation screening and saved reports |
| Windows automation | Application and window operations, file management, UI interaction and telemetry |
| Voice | Local transcription, optional transcript review, capture controls and spoken responses |
| Intelligence | Cloud and local inference, native command routing and structured workflows |

## System architecture

![Logical system architecture](assets/system-architecture.svg)

Phase 5.1 extends the installed Python backend through an instrumented desktop bridge. The React interface delegates execution to the existing runtime rather than running a second inference server. Local storage retains conversation memory, workspace files and project revision records.

## Hybrid intelligence

![Intelligence routing](assets/intelligence-routing.svg)

Supported native requests can bypass language-model inference. Direct fast chat can use Groq when cloud access is enabled; coding retains a Gemini preference. Ollama provides local Qwen inference and applicable fallback. Ask only bypasses agent tools. Provider availability and quotas apply.

## Software engineering

![Reviewed engineering pipeline](assets/engineering-pipeline.svg)

Generation uses a file manifest and staged file creation with syntax checks. Execution requires separate approval. Project repair uses a reviewed proposal, tests on copies and explicit write approval before applying a passing candidate. Revision restoration checks content hashes. Startup success alone does not establish functional correctness.

## Voice and desktop execution

![Voice and desktop execution](assets/execution-lifecycle.svg)

Local speech recognition supports microphone monitoring, early finish, cancellation and optional transcript review. Workflow approval and cooperative stopping control subsequent dispatch; they cannot undo completed actions or interrupt every running operation.

## Engineering evidence

Previously documented development demonstrations:

| Operation | Observed result |
|---|---|
| Python calculator | Result: 42.0; exit code 0 |
| Notepad interaction | Content verified in the window and on disk |
| System information | Native Windows telemetry returned |
| Online research | Search results retrieved and reports saved |
| Neural speech | Local Kokoro speech generated and played |

These are development demonstrations, not independently reproduced benchmarks. Offline test harnesses use simulated providers and devices. Live workflow, provider, repair and target-device validation remain necessary.

## Technology

| Layer | Technologies |
|---|---|
| Interface | React, TypeScript, Vite, Tailwind CSS, Three.js |
| Desktop bridge | Python, pywebview |
| Intelligence | Groq, Gemini, Ollama, Qwen |
| Voice | Faster Whisper, SoundDevice, Kokoro (documented base runtime) |
| Windows | Win32, pywinauto, PyAutoGUI, psutil |
| Research | DDGS, HTTPX, Trafilatura |
| Persistence | SQLite, workspace files, OS keyring |

## Operational boundaries

Generated code and approved tests execute with the user's account privileges, not inside a full OS sandbox. Research citation checks do not establish source truth. Cloud requests may transmit submitted content to external providers. Project repairs are bounded by supported file layouts and test quality. No unrestricted Windows control, unlimited provider access or guaranteed autonomous correctness is claimed.

## Availability

This repository is a public engineering showcase; the application implementation and distribution package are not included. Architecture diagrams describe the documented Phase 5.1 design, not a certified deployment or exhaustive call graph.

---

**[HR-Presents](https://github.com/HR-Presents)** · Intelligence systems · Software engineering · Automation
