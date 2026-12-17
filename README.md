# JARVIS

### Autonomous Personal Intelligence & Execution System

Voice-First · Hybrid Intelligence · Native Windows Automation · Reviewed Software Engineering

**From natural language to verifiable action.**

---

## Overview

JARVIS is a Windows desktop intelligence system connecting conversational AI with specialized research, software engineering and computer automation tools. The Phase 5.1 launcher extends the installed Python backend through runtime wrappers and a React desktop interface.

This repository is a public engineering showcase, not a source distribution. The workflows describe documented implementation behavior; live validation is incomplete.

## Navigation

[Purpose](#why-jarvis) · [Capabilities](#core-capabilities) · [Architecture](#platform-architecture) · [Routing](#intelligence-routing) · [Engineering](#software-engineering) · [Repair](#project-repair-and-restoration) · [Research](#internet-research) · [Windows](#windows-execution) · [Voice](#voice-lifecycle) · [Controls](#workflow-controls) · [Validation](#demonstration-and-validation) · [Technology](#technology)

---

## Why JARVIS?

A conversational answer and a completed computer operation are different outcomes. JARVIS separates interpretation, authorization, execution and verification so that supported tasks can produce observable results rather than merely descriptions of intended actions.

```mermaid
flowchart LR
    U[User request] --> R{Request type}
    R -->|Conversation| C[Model response]
    R -->|Supported task| T[Runtime tools]
    T --> G{Approval required?}
    G -->|Yes| H{User decision}
    H -->|Decline| X[Cancel]
    H -->|Approve| E[Execute]
    G -->|No| E
    E --> V[Inspect available evidence]
    V --> O[Report outcome and limitations]
    C --> O
```

## Core Capabilities

| Domain | Implemented scope | Boundary |
|---|---|---|
| Intelligence | Groq, Gemini and local Ollama inference | Provider quotas and model limitations apply |
| Engineering | Multi-file Python generation, syntax checks and reviewed writes | Generated code is not automatically proven correct |
| Project lifecycle | Project selection, tests, repair proposals and restoration | Restricted project format; tests are unsandboxed |
| Research | Search, extraction, citation screening and saved reports | Citation checks do not establish factual truth |
| Windows | Application, window, file and system-information tools | Supported operations only; verification varies |
| Voice | Local transcription, transcript review and speech output | No background listening or wake-word detection in Phase 5.1 |

---

## Platform Architecture

```mermaid
flowchart TB
    subgraph UI[DESKTOP INTERACTION]
        direction LR
        V[Voice] --> F[React and TypeScript interface]
        T[Text] --> F
        F --> B[Python WebView bridge]
    end
    subgraph EXT[PHASE 5.1 EXTENSION LAYER]
        direction LR
        R[Routing wrappers]
        L[Live session controls]
        P[Permission review]
        G[Generation and project extensions]
    end
    subgraph BASE[INSTALLED PYTHON BACKEND]
        direction LR
        A[Agent]
        RT[Runtime]
        W[Workflow engine]
        I[Hybrid intelligence]
        RT --> A
        RT --> W
        A --> I
    end
    subgraph TOOLS[SPECIALIZED TOOLS]
        direction LR
        WIN[Windows tools]
        RES[Research]
        ENG[Engineering and project runner]
    end
    subgraph STORE[LOCAL PERSISTENCE]
        direction LR
        M[(SQLite memory)]
        WS[Workspace]
        LOG[Project logs and backups]
        K[Credential keyring]
    end
    B --> R
    B --> L
    R --> RT
    R --> G
    R --> P
    G --> ENG
    A --> WIN
    A --> RES
    A --> ENG
    W --> WIN
    A --> M
    ENG --> WS
    G --> LOG
    I --> K
    RT --> OUT[Result and response]
    OUT --> F
```

The extension launcher reuses the installed backend, models and virtual environment. It redirects the desktop interface and adds wrappers rather than deploying a second model server. Connections are logical component relationships, not an exhaustive call graph.

---

## Intelligence Routing

```mermaid
flowchart TB
    U[Current input] --> M{Composer mode}
    M -->|Ask only| C[Standalone chat]
    M -->|Normal or voice| R{Supported native intent?}
    R -->|System information or supported arithmetic| N[Local deterministic handling]
    R -->|Other| A{Task or direct chat?}
    A -->|Task| T[Agent or workflow runtime]
    A -->|Direct chat| C
    C --> S{Cloud enabled?}
    S -->|No| O[Ollama local inference]
    S -->|Yes| G[Groq-first ordinary fast chat]
    G --> F{Provider result usable?}
    F -->|Yes| Z[Response]
    F -->|No| FB[Configured provider fallback]
    FB --> Z
    O --> Z
    N --> Z
    T --> Z
    T -. Coding mode .-> GM[Gemini-first backend coding route]
```

Cloud-first ordinary direct chat omits earlier conversation turns; local-only chat can use memory. Coding and tool requests retain their own routing rules. The precise fallback chain depends on the installed backend and settings. Local inference has a bounded retry for certain incomplete outputs.

---

## Software Engineering

```mermaid
flowchart TB
    U[Build project request] --> P[Plan root file manifest]
    P --> G[Generate individual files]
    G --> V{Syntax and entry checks pass?}
    V -->|No| X[Reject generation]
    V -->|Yes| A{Approve file creation?}
    A -->|No| X
    A -->|Yes| W[Write workspace files]
    W --> D[Check contents on disk]
    D --> O[Report creation outcome]
    O -. Separate user request .-> T{Approve project test?}
    T -->|No| K[Keep project unchanged]
    T -->|Yes| S[Run selected test suite]
    S --> R[Report actual test results]
```

Generation supports up to 12 root-level files and requires a root `main.py`. Syntax and direct-import checks are not behavioral verification. A write failure may leave a partial directory. Execution requires separate approval.

## Project Repair and Restoration

```mermaid
flowchart TB
    P[Select saved project] --> C[Inspect and test with approval]
    C --> F{Behavior tests fail?}
    F -->|No| OK[Report result]
    F -->|Yes| L[Local repair proposal]
    L --> D{Approve proposed diff?}
    D -->|No| K[Preserve original files]
    D -->|Yes| T{Approve retest?}
    T -->|No| K
    T -->|Yes| R[Test repaired copies]
    R --> V{Behavior suite passes?}
    V -->|No| K
    V -->|Yes| W{Approve writing repair?}
    W -->|No| K
    W -->|Yes| B[Backup and apply revision]
    B --> H[Record revision and diagnostics]
    H -. Later restore request .-> S[Review restore diff and hashes]
    S --> A{Approved and unchanged?}
    A -->|Yes| E[Backup current version and restore]
    A -->|No| K
```

Test selection prioritizes explicit cases, unittest modules, recognized calculator tests, then startup checks. Startup success alone does not establish correctness. Repair cannot add modules or modify test files. Tests run with the user's account privileges, not in a security sandbox. Restoration cannot reverse external side effects.

---

## Internet Research

```mermaid
flowchart TB
    Q[Research request] --> R{Supported official release comparison?}
    R -->|Yes| O[Collect selected official vendor pages]
    O --> D[Extract dated matching excerpts]
    D --> C[Report comparison or partial coverage]
    R -->|No| S[Search and select results]
    S --> U[URL safety checks]
    U --> E[Read and extract page content]
    E --> K[Rank evidence]
    K --> A[Generate synthesis]
    A --> V{Citation and completeness checks}
    V -->|Usable| F[Source-linked report]
    V -->|Incomplete| P[Evidence-only or unsuccessful report]
    C --> W[Saved research output]
    F --> W
    P --> W
```

Release comparisons support selected OpenAI, Google and Anthropic pages. Changed layouts, inaccessible sources and missing dates may produce incomplete results. General research checks reference consistency but does not independently certify source accuracy.

---

## Windows Execution

```mermaid
flowchart TB
    Q[Windows request] --> I{Supported operation}
    I -->|System information| S[Read native telemetry]
    I -->|Desktop or file action| P[Resolve target and action]
    P --> A{Approval required?}
    A -->|Yes| H{User approves?}
    H -->|No| C[Cancel]
    H -->|Yes| E[Execute supported tool]
    A -->|No| E
    E --> V[Inspect available postconditions]
    V --> R[Report confirmed or unverified outcome]
    S --> R
    I -->|Unsupported| U[Report limitation or use applicable runtime route]
```

The targeted Notepad path checks a newly observed window, a blank editor and exact text readback. This verification does not generalize to every desktop action. File and window tools have operation-specific checks and permissions.

## Voice Lifecycle

```mermaid
flowchart TB
    U[Press Voice] --> C[Capture microphone audio]
    C --> D{Capture outcome}
    D -->|Cancel or no speech| X[Discard or report no input]
    D -->|Speech captured| T[Local Whisper transcription]
    T --> R{Transcript review enabled?}
    R -->|Yes| E[Editable composer draft]
    E --> S[User submits]
    R -->|No| S
    S --> A[Runtime dispatch]
    A --> O[Text response]
    O --> V{Voice output enabled?}
    V -->|Yes| P[Speech synthesis]
    V -->|No| N[Text only]
```

Phase 5.1 documents a 700 ms silence cutoff after detected speech, five seconds without speech and a 12-second capture cap. Cancellation cannot undo dispatched requests and may wait for transcription or model loading to return.

---

## Workflow Controls

```mermaid
flowchart TB
    Q[Multi-step request] --> P[Generate structured plan]
    P --> V{Plan valid and nonempty?}
    V -->|No| X[Reject plan]
    V -->|Yes| A{Approve reviewed plan?}
    A -->|No| X
    A -->|Yes| S{Stop requested?}
    S -->|Yes| C[Prevent subsequent dispatch]
    S -->|No| E[Execute next step]
    E --> R[Record step outcome]
    R --> N{Further steps permitted?}
    N -->|Yes| S
    N -->|No| F[Return workflow result]
```

The stop-after-step control is cooperative: it does not interrupt a running tool or reverse a completed action. Long reviews expire after ten minutes. Cloud requests may transmit user content to external providers. Workspace checks and approval prompts do not constitute an OS sandbox.

---

## Demonstration and Validation

| Demonstration | Reported development observation |
|---|---|
| Python calculator | Result `42.0`, exit code `0` |
| Notepad | Text verified in the window and on disk |
| System information | Native Windows telemetry returned |
| Research | Search results and saved reports |
| Speech | Local speech generation and playback |

These are previously reported demonstrations, not fresh benchmark results. Phase documentation describes offline tests with simulated providers, devices and browser bridges. Live microphone, WebView, multi-app workflows, provider latency and repair behavior still require target-device validation.

## Technology

| Layer | Technologies |
|---|---|
| Desktop interface | React, TypeScript, Vite, Tailwind CSS, Three.js, Python WebView |
| Runtime | Python, SQLite |
| Intelligence | Groq, Gemini, Ollama / Qwen |
| Voice | Faster Whisper, SoundDevice, local speech synthesis |
| Windows | pywinauto, Win32, PyAutoGUI, psutil |
| Research | DDGS, HTTPX, Trafilatura |
| Credentials | Python keyring |

## Operational Boundaries

JARVIS is a development-stage system for supported desktop tasks. It does not guarantee unrestricted computer control, unlimited provider access, correct generated software or independently verified research. Review generated code and sensitive actions before execution. Public documentation does not include private source, credentials or client data.

---

**[HR-Presents](https://github.com/HR-Presents)** · Intelligence systems · Software engineering · Automation
