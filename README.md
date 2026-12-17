# ⚡ J.A.R.V.I.S.

### Autonomous Personal Intelligence & Execution System

Voice-First · Hybrid Intelligence · Native Windows Automation · Reviewed Software Engineering

**From natural language to verifiable action.**

![Windows](https://img.shields.io/badge/Platform-Windows%2011-0078D4) ![Python](https://img.shields.io/badge/Python-3.12-3776AB) ![React](https://img.shields.io/badge/React-19-149ECA) ![Inference](https://img.shields.io/badge/Inference-Hybrid-6366F1) ![Distribution](https://img.shields.io/badge/Distribution-Private-64748B)

---

<a name="overview"></a>

## 🌐 Overview

JARVIS is a Windows desktop intelligence system connecting conversational AI with specialized research, software engineering and computer automation tools. The Phase 5.1 launcher extends the installed Python backend through runtime wrappers and a React desktop interface.

**Release profile:** Phase 5.1 · Windows desktop · Private distribution. This public repository documents the architecture and deployment of the authorized package.

<a name="navigation"></a>

## 🧭 Navigation

[Purpose](#why-jarvis) · [Capabilities](#core-capabilities) · [Architecture](#platform-architecture) · [Routing](#intelligence-routing) · [Engineering](#software-engineering) · [Repair](#project-repair-and-restoration) · [Research](#internet-research) · [Windows](#windows-execution) · [Voice](#voice-lifecycle) · [Controls](#workflow-controls) · [Validation](#demonstration-and-validation) · [Technology](#technology) · [Installation](#installation) · [Configuration](#configuration) · [Testing](#testing) · [Troubleshooting](#troubleshooting)

---

## ⚡ Quick Start

Already have the authorized backend and Phase 5.1 package? With the backend virtual environment and models installed, run:

```powershell
$env:JARVIS_ROOT = "$HOME\HR-Presents\JARVIS"
Set-Location "$HOME\HR-Presents\JARVIS-Phase5-1"
& "$env:JARVIS_ROOT\.venv\Scripts\python.exe" .\launch.py --check
if ($LASTEXITCODE -eq 0) { .\Start-Jarvis.cmd }
```

New installation? Follow the [full deployment guide](#installation) below. The public repository does not contain the executable package.

<a name="why-jarvis"></a>

## 🎯 Why JARVIS?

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class G decision;
    class H decision;
    class R decision;
```

<a name="core-capabilities"></a>

## 🚀 Core Capabilities

| Domain | Implemented scope | Boundary |
|---|---|---|
| Intelligence | Groq, Gemini and local Ollama inference | Provider quotas and model limitations apply |
| Engineering | Multi-file Python generation, syntax checks and reviewed writes | Generated code is not automatically proven correct |
| Project lifecycle | Project selection, tests, repair proposals and restoration | Restricted project format; tests are unsandboxed |
| Research | Search, extraction, citation screening and saved reports | Citation checks do not establish factual truth |
| Windows | Application, window, file and system-information tools | Supported operations only; verification varies |
| Voice | Local transcription, transcript review and speech output | No background listening or wake-word detection in Phase 5.1 |

---

<a name="platform-architecture"></a>

## 🏗️ Platform Architecture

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
    style UI fill:#dbeafe,stroke:#2563eb,color:#172554
    style EXT fill:#ede9fe,stroke:#7c3aed,color:#2e1065
    style BASE fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style TOOLS fill:#dcfce7,stroke:#16a34a,color:#14532d
    style STORE fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
```

The extension launcher reuses the installed backend, models and virtual environment. It redirects the desktop interface and adds wrappers rather than deploying a second model server. Connections are logical component relationships, not an exhaustive call graph.

---

<a name="intelligence-routing"></a>

## 🧠 Intelligence Routing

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class A decision;
    class F decision;
    class M decision;
    class R decision;
    class S decision;
```

Cloud-first ordinary direct chat omits earlier conversation turns; local-only chat can use memory. Coding and tool requests retain their own routing rules. The precise fallback chain depends on the installed backend and settings. Local inference has a bounded retry for certain incomplete outputs.

---

<a name="software-engineering"></a>

## ⚙️ Software Engineering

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class A decision;
    class T decision;
    class V decision;
```

Generation supports up to 12 root-level files and requires a root `main.py`. Syntax and direct-import checks are not behavioral verification. A write failure may leave a partial directory. Execution requires separate approval.

<a name="project-repair-and-restoration"></a>

## 🔧 Project Repair and Restoration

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class A decision;
    class D decision;
    class F decision;
    class T decision;
    class V decision;
    class W decision;
```

Test selection prioritizes explicit cases, unittest modules, recognized calculator tests, then startup checks. Startup success alone does not establish correctness. Repair cannot add modules or modify test files. Tests run with the user's account privileges, not in a security sandbox. Restoration cannot reverse external side effects.

---

<a name="internet-research"></a>

## 🔍 Internet Research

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class R decision;
    class V decision;
```

Release comparisons support selected OpenAI, Google and Anthropic pages. Changed layouts, inaccessible sources and missing dates may produce incomplete results. General research checks reference consistency but does not independently certify source accuracy.

---

<a name="windows-execution"></a>

## 💻 Windows Execution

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class A decision;
    class H decision;
    class I decision;
```

The targeted Notepad path checks a newly observed window, a blank editor and exact text readback. This verification does not generalize to every desktop action. File and window tools have operation-specific checks and permissions.

<a name="voice-lifecycle"></a>

## 🎙️ Voice Lifecycle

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class D decision;
    class R decision;
    class V decision;
```

Phase 5.1 documents a 700 ms silence cutoff after detected speech, five seconds without speech and a 12-second capture cap. Cancellation cannot undo dispatched requests and may wait for transcription or model loading to return.

---

<a name="workflow-controls"></a>

## 🔐 Workflow Controls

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
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f;
    classDef boundary fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e;
    class A decision;
    class N decision;
    class S decision;
    class V decision;
```

The stop-after-step control is cooperative: it does not interrupt a running tool or reverse a completed action. Long reviews expire after ten minutes. Cloud requests may transmit user content to external providers. Workspace checks and approval prompts do not constitute an OS sandbox.

---

<a name="demonstration-and-validation"></a>

## 🧪 Demonstration and Validation

| Demonstration | Reported development observation |
|---|---|
| Python calculator | Result `42.0`, exit code `0` |
| Notepad | Text verified in the window and on disk |
| System information | Native Windows telemetry returned |
| Research | Search results and saved reports |
| Speech | Local speech generation and playback |

These are previously reported demonstrations, not fresh benchmark results. Phase documentation describes offline tests with simulated providers, devices and browser bridges. Live microphone, WebView, multi-app workflows, provider latency and repair behavior still require target-device validation.

<a name="technology"></a>

## 🛠️ Technology

| Layer | Technologies |
|---|---|
| Desktop interface | React, TypeScript, Vite, Tailwind CSS, Three.js, Python WebView |
| Runtime | Python, SQLite |
| Intelligence | Groq, Gemini, Ollama / Qwen |
| Voice | Faster Whisper, SoundDevice, local speech synthesis |
| Windows | pywinauto, Win32, PyAutoGUI, psutil |
| Research | DDGS, HTTPX, Trafilatura |
| Credentials | Python keyring |


---

<a name="installation"></a>

## 📦 Installation & Deployment

> **Distribution notice:** This public repository contains documentation only. Obtain the authorized backend and Phase 5.1 package from HR-Presents before installing. No public installer or download URL is currently documented. Cloning this repository does not install the application.

### 1. Prepare Windows

| Component | Audited environment / prerequisite |
|---|---|
| Operating system | Windows 11; WebView2 runtime and working audio devices |
| Python | 3.12.10 |
| Node.js / npm | 26.14.0 / 11.21.3; only needed for frontend rebuild |
| Ollama | 0.40.22; required for local inference and local repair |
| Storage and memory | Model-dependent; 0.8B, 2B and 4B models occupied approximately 1.3, 2.7 and 3.3 GB respectively |
| Network | Required for cloud inference, online research and initial dependency/model downloads |

These versions describe the audited environment, not certified minimum requirements. Install Python from [python.org](https://www.python.org/downloads/), Ollama from [ollama.com](https://ollama.com/download/windows), and, if rebuilding, Node.js from [nodejs.org](https://nodejs.org/). Install [WebView2](https://developer.microsoft.com/microsoft-edge/webview2/) if missing.

### 2. Extract the authorized distribution

Extract both folders under a directory of your choice. The following commands assume this layout:

```text
HR-Presents/
├── JARVIS/
│   ├── desktop.py
│   ├── jarvis/
│   ├── frontend/
│   ├── models/
│   └── .venv/             # create or reuse locally
└── JARVIS-Phase5-1/
    ├── Start-Jarvis.cmd
    ├── launch.py
    ├── routing.py
    ├── dist/index.html
    └── package.json
```

Keep all supplied files, not just the ones shown above. The extension needs a compatible backend, original desktop entry point and voice assets.

```powershell
$env:JARVIS_ROOT = "$HOME\HR-Presents\JARVIS"
$phase = "$HOME\HR-Presents\JARVIS-Phase5-1"
Test-Path "$env:JARVIS_ROOT\desktop.py"
Test-Path "$phase\dist\index.html"
Test-Path "$phase\Start-Jarvis.cmd"
```

All three checks should return `True`.

### 3. Prepare the Python environment

If the supplied installation already has a working virtual environment, reuse it. Do not copy a virtual environment from a different machine and assume it is portable. For a fresh environment:

```powershell
Set-Location $env:JARVIS_ROOT
py -3.12 -m venv .venv
$python = "$env:JARVIS_ROOT\.venv\Scripts\python.exe"
& $python --version
& $python -m pip install --upgrade pip
```

Install the dependency manifest supplied with the authorized backend. If that manifest is named `requirements.txt`, use:

```powershell
& $python -m pip install -r requirements.txt
& $python -m pip check
```

If no release manifest is supplied, the [audited dependency snapshot](requirements-audited.txt) records the exact observed Python environment. Save that file locally and use it as a reconstruction candidate:

```powershell
& $python -m pip install -r "$HOME\Downloads\requirements-audited.txt"
& $python -m pip check
```

Prefer the authorized release manifest when available. The snapshot includes transitive and optional packages; it is not a validated portable lockfile. Obtain the matching voice assets with the private package. Clean-machine installation remains unverified.

### 4. Prepare local inference

```powershell
ollama --version
ollama pull qwen3.5:2b
ollama list
```

Optional alternatives, if supported by the installed model configuration:

```powershell
ollama pull qwen3.5:0.8b
ollama pull qwen3.5:4b
```

Ensure Ollama is running and the model selected by the backend is installed. Pulling a model does not automatically change the application's configured model.

<a name="configuration"></a>

## 🔑 Provider Configuration

| Provider | Role | Setup |
|---|---|---|
| Groq | Fast cloud conversation | Obtain a key from [Groq Console](https://console.groq.com/) |
| Gemini | Cloud coding route | Obtain a key from [Google AI Studio](https://aistudio.google.com/) |
| Ollama | Local inference and repair | Run the local service and install the configured model |

Open the application using the launch steps below. In Settings, save and test the desired Groq or Gemini key and select Cloud first or Local only. Earlier development demonstrations used Groq `openai/gpt-oss-20b` and `openai/gpt-oss-120b`; these are historical tested models, not confirmed current defaults. The audited local inventory contains `qwen3.5:0.8b`, `qwen3.5:2b` and `qwen3.5:4b`. The exact Gemini model and active routing defaults are release-dependent and were not established by the installation audit. Credentials are managed by the Python backend using keyring. Never commit keys or paste them into the README. Cloud quotas and availability apply; local-only chat does not make internet research offline.

## ▶️ Launch JARVIS

```powershell
$env:JARVIS_ROOT = "$HOME\HR-Presents\JARVIS"
Set-Location "$HOME\HR-Presents\JARVIS-Phase5-1"
& "$env:JARVIS_ROOT\.venv\Scripts\python.exe" .\launch.py --check
```

Expected compatibility output:

```text
DesktopAPI imports and all five methods are available.
```

Then start the application:

```powershell
.\Start-Jarvis.cmd
```

```mermaid
sequenceDiagram
    participant U as Windows user
    participant L as Phase 5.1 launcher
    participant B as Installed desktop.py
    participant W as PyWebView
    U->>L: Start-Jarvis.cmd
    L->>L: Resolve JARVIS_ROOT and virtual environment
    L->>B: Check DesktopAPI compatibility
    L->>L: Install in-memory routing wrappers
    L->>B: desktop.main()
    B->>W: Create desktop window
    Note over L,W: Redirect original page to Phase 5.1 dist/index.html
    W-->>U: Desktop interface
```

The launcher does not overwrite the backend. Opening `dist/index.html` directly is not equivalent to launching JARVIS because it lacks the Python bridge.

### Rebuild the frontend (optional)

The prebuilt distribution already includes `dist`. For authorized source packages with a lockfile, the package documentation specifies Node.js 22.12+:

```powershell
Set-Location "$HOME\HR-Presents\JARVIS-Phase5-1"
npm.cmd ci
npm.cmd run build
```

<a name="testing"></a>

## 🧪 Testing & Acceptance

Run the compatibility check above first. For the optional bridge harness, when `test_bridge.py` is supplied:

```powershell
$python = "$env:JARVIS_ROOT\.venv\Scripts\python.exe"
& $python -m pip install playwright
& $python -m playwright install chromium
& $python .\test_bridge.py "$env:JARVIS_ROOT\desktop.py"
```

This harness substitutes service dependencies; it is not a live provider or Windows automation test. Use only trusted source files.

| Manual smoke test | Expected observation |
|---|---|
| `Show me my system information` | Native system information returned |
| `Open a new Notepad window and type HR-Presents` | Review approval, then inspect exact text readback |
| `Research the history of Python` | Source-linked output or explicit incomplete result |
| `Build project a Python calculator with main.py and operations.py` | Reviewed file generation; separately approve tests |
| Press Voice and speak a harmless request | Transcription and response; inspect transcript if review is enabled |

<a name="troubleshooting"></a>

## 🛠️ Troubleshooting

| Symptom | Check / recovery |
|---|---|
| Virtual environment not found | Set `JARVIS_ROOT` to the extracted backend and verify `.venv\Scripts\python.exe` |
| Missing frontend or backend | Extract both complete packages and check `dist/index.html` and `desktop.py` |
| Incompatible DesktopAPI | Use the matching backend release; do not bypass compatibility checks |
| Blank window | Check WebView2 and launch through the CMD file, not the HTML page |
| Local model unavailable | Check `ollama list`, service status and configured model |
| Cloud request fails | Test the provider in Settings; check connectivity and quotas |
| No microphone input | Check Windows microphone permissions and selected input device |
| Unexpected behavior after upgrade | Close the app and launch the previous compatible desktop version; generated files and settings persist |


<a name="operational-boundaries"></a>

## 🛡️ Operational Boundaries

JARVIS is a development-stage system for supported desktop tasks. It does not guarantee unrestricted computer control, unlimited provider access, correct generated software or independently verified research. Review generated code and sensitive actions before execution. Public documentation does not include private source, credentials or client data.

---

## 🧭 Release & Engineering Roadmap

| Milestone | Status |
|---|---|
| Phase 5.1 desktop integration | Implemented in audited package |
| Reviewed engineering and project repair | Implemented; live acceptance pending |
| Clean Windows installation | Planned validation |
| Provider latency and task success benchmarks | Planned measurement |
| Release-specific dependency lock and distribution checks | Planned validation |

## 👥 Development

Developed by **[HR-Presents](https://github.com/HR-Presents)**.

Intelligence systems · Software engineering · Automation
