<div align="center">

# J . A . R . V . I . S

### Personal Intelligence & Autonomous Execution System

`LISTEN` ── `UNDERSTAND` ── `REASON` ── `EXECUTE`

<br>

![Python](https://img.shields.io/badge/PYTHON-3.12-09090b?style=for-the-badge&logo=python&logoColor=60a5fa)
![Windows](https://img.shields.io/badge/WINDOWS-NATIVE-09090b?style=for-the-badge&logo=windows&logoColor=60a5fa)
![AI](https://img.shields.io/badge/INTELLIGENCE-HYBRID-09090b?style=for-the-badge&logo=googlegemini&logoColor=60a5fa)
![Voice](https://img.shields.io/badge/VOICE-NEURAL-09090b?style=for-the-badge&logoColor=60a5fa)

**An engineering project by [HR-Presents](https://github.com/HR-Presents)**

[Architecture](#system-architecture) · [Capabilities](#execution-engines) · [Intelligence](#intelligence-runtime) · [Deployment](#deployment)

</div>

---

## Beyond the conversational interface

JARVIS is an agentic intelligence system that connects language models to native computer operations.

Built around a voice-first interaction model, JARVIS integrates software engineering, internet research, operating system automation and conversational intelligence into a single execution environment.

The architecture is designed to move beyond passive assistance — interpreting intent, selecting appropriate tools, coordinating operations and returning observable results.

```text
USER       "Jarvis, build a Python calculator."

JARVIS     Interpreting requirements.
           Generating project files.
           Validating Python syntax.
           Project created.

USER       "Run project with input 1|25|17|5"

OUTPUT     Result: 42.0
           Process exit code: 0
```

*Illustrative interaction based on a demonstrated development execution.*

---

## System Architecture

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"monospace","primaryColor":"#111827","primaryTextColor":"#f8fafc","primaryBorderColor":"#475569","lineColor":"#64748b","clusterBkg":"#64748b0a","clusterBorder":"#64748b"}}}%%
flowchart TB
    USER(("USER"))

    subgraph INTERACTION["01 / HUMAN INTERFACE"]
        direction LR
        MIC["Voice Input"]
        CHAT["Text Input"]
        STT["Whisper STT"]
        MIC --> STT
    end

    subgraph CONTROL["02 / CONTROL PLANE"]
        direction TB
        RUNTIME["JARVIS Runtime"]
        INTENT["Intent Classification"]
        NATIVE["Deterministic Routing"]
        PLANNER["Workflow Planning"]
        RUNTIME --> INTENT
        INTENT --> NATIVE
        INTENT --> PLANNER
    end

    subgraph INTELLIGENCE["03 / INTELLIGENCE PLANE"]
        direction LR
        PROVIDER["Inference Router"]
        CLOUD["Gemini"]
        LOCAL["Ollama / Qwen"]
        PROVIDER --> CLOUD
        PROVIDER --> LOCAL
        CLOUD -. Fallback .-> LOCAL
    end

    subgraph EXECUTION["04 / EXECUTION PLANE"]
        direction TB
        AUTH["Authorization & Validation"]
        WIN["Windows Engine"]
        ENG["Engineering Engine"]
        RES["Research Engine"]
        AUTH --> WIN & ENG & RES
    end

    subgraph ASSURANCE["05 / RESULT PROCESSING"]
        direction LR
        VERIFY["Outcome Verification"]
        RESPONSE["Response Controller"]
        VERIFY --> RESPONSE
    end

    subgraph OUTPUT["06 / OUTPUT & PERSISTENCE"]
        direction LR
        DISPLAY["Text Interface"]
        TTS["Kokoro Neural TTS"]
        STORAGE[("Local Storage")]
    end

    USER --> MIC & CHAT
    STT & CHAT --> RUNTIME
    INTENT --> PROVIDER
    PLANNER <--> PROVIDER
    NATIVE & PLANNER --> AUTH
    WIN & ENG & RES --> VERIFY
    CLOUD & LOCAL --> RESPONSE
    RESPONSE --> DISPLAY & TTS
    ENG & RES --> STORAGE
    DISPLAY & TTS --> USER

    classDef control fill:#0f172a,stroke:#60a5fa,color:#ffffff,stroke-width:2px
    classDef model fill:#172554,stroke:#818cf8,color:#ffffff
    classDef engine fill:#052e2b,stroke:#2dd4bf,color:#ffffff
    classDef storage fill:#27272a,stroke:#a1a1aa,color:#ffffff

    class RUNTIME,INTENT,AUTH,RESPONSE control
    class PROVIDER,CLOUD,LOCAL model
    class WIN,ENG,RES,VERIFY engine
    class STORAGE storage
```

The system separates language interpretation from operational execution. Deterministic tools handle supported native commands, while language models provide reasoning, planning and generation capabilities.

---

## Execution Engines

### `01` — Autonomous Software Engineering

A controlled engineering environment capable of translating natural language requirements into executable software.

| Module | Responsibility |
|:---|:---|
| Project generation | Generate single-file and multi-file Python applications |
| Validation | Inspect source code and validate syntax |
| Execution | Run generated programs and collect runtime output |
| Diagnostics | Inspect errors and identify potential repairs |
| Recovery | Preserve backups and restore project files |
| Persistence | Maintain access to previously generated projects |

```mermaid
flowchart LR
    A["Requirements"] --> B["Generate"]
    B --> C["Authorize"]
    C --> D["Validate"]
    D --> E["Execute"]
    E --> F{"Outcome"}
    F -->|Success| G["Report"]
    F -->|Error| H["Diagnose"]
    H --> I["Repair"]
    I --> D
```

### `02` — Research Intelligence

An evidence-oriented research pipeline for discovering, retrieving and analyzing online information.

```text
Research request
  ├── Query expansion
  ├── Multi-provider search
  ├── Source selection
  ├── Webpage extraction
  ├── Evidence analysis
  └── Source-linked research report
```

Research is not restricted by a fixed application-level usage quota. External provider limits, website restrictions and network availability apply.

### `03` — Native Windows Automation

Direct integration with supported Windows interfaces and system APIs.

| Domain | Operations |
|:---|:---|
| Applications | Discovery, launching and window detection |
| Windows | Switch, minimize, maximize, restore and close |
| Interaction | Keyboard shortcuts, scrolling and interface inspection |
| Filesystem | Authorized file creation, reading, searching and organization |
| Telemetry | CPU, memory, storage and battery information |
| Orchestration | Structured multi-step desktop operations |

Native operations do not require a language model call for every action.

### `04` — Neural Voice Interface

A local speech pipeline optimized for CPU-compatible operation.

```mermaid
flowchart LR
    MIC["Microphone"] --> STT["Whisper Base"]
    STT --> CORE["JARVIS"]
    CORE --> PREP["Speech Processing"]
    PREP --> TTS["Kokoro 82M"]
    TTS --> AUDIO["24 kHz Audio"]
    TTS -. Fallback .-> WIN["Windows TTS"]
    WIN --> AUDIO
```

| Parameter | Configuration |
|:---|:---|
| Recognition model | Whisper Base English |
| Recognition precision | INT8 |
| Speech model | Kokoro 82M |
| Voice profile | `bm_george` |
| Language | British English |
| Speech output | 24 kHz |
| Execution device | CPU |
| Fallback | Windows speech synthesis |

### `05` — Conversational Intelligence

A unified conversational interface supporting technical assistance, contextual reasoning, code generation and general-purpose interaction.

Voice remains the primary interaction mechanism, with text providing an alternative for detailed instructions and reviewing results.

---

## Intelligence Runtime

JARVIS uses a hybrid inference architecture rather than depending on a single model provider.

| Provider | Execution | Responsibility |
|:---|:---:|:---|
| Google Gemini | Cloud | Reasoning, planning and generation |
| Qwen | Local | Conversational inference and fallback |
| Ollama | Local | Model hosting and inference |
| Native Python | Local | Deterministic system operations |

```mermaid
flowchart TD
    A["Incoming Request"] --> B{"Intent Classification"}
    B -->|Native operation| C["Deterministic Execution"]
    B -->|Reasoning| D{"Cloud Available?"}
    B -->|Multi-step operation| E["Workflow Planner"]

    D -->|Yes| F["Gemini"]
    D -->|No| G["Local Qwen"]
    F -. Provider failure .-> G

    E --> H["Validated Action Plan"]
    H --> I["Authorization"]
    I --> C

    C & F & G --> J["Structured Response"]
```

### Design Principles

- **Local-first execution** — supported system operations execute on the host.
- **Hybrid reasoning** — configurable local and cloud intelligence.
- **Deterministic routing** — avoid unnecessary inference for predictable operations.
- **Modular execution** — specialized engines for distinct operational domains.
- **Observable outcomes** — distinguish execution requests from confirmed results.

---

## Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-111827?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-111827?style=for-the-badge&logo=pytorch&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-111827?style=for-the-badge&logo=ollama&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-111827?style=for-the-badge&logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-111827?style=for-the-badge&logo=sqlite&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-111827?style=for-the-badge&logo=numpy&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-111827?style=for-the-badge&logo=javascript&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-111827?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-111827?style=for-the-badge&logo=css3&logoColor=white)

</div>

| Layer | Implementation |
|:---|:---|
| Runtime | Python 3.12 |
| Intelligence | Gemini, Ollama, Qwen |
| Speech | Faster Whisper, Kokoro 82M |
| Audio | PyTorch, SoundDevice, NumPy |
| Desktop integration | Win32, Pywinauto, PyAutoGUI |
| Research | HTTP retrieval, Trafilatura |
| Storage | SQLite, local filesystem |
| Interface | HTML, CSS, JavaScript |
| Transport | Authenticated localhost HTTP |

---

## Deployment

JARVIS is designed to operate on a Windows host without requiring container infrastructure or a dedicated GPU.

```mermaid
flowchart TB
    USER(("User"))

    subgraph HOST["WINDOWS HOST"]
        UI["Browser Interface"]
        API["Local HTTP API"]
        CORE["JARVIS Runtime"]
        VOICE["Local Speech Models"]
        OLLAMA["Ollama / Qwen"]
        OS["Windows APIs"]
        DB[("Local Data")]

        UI <--> API
        API <--> CORE
        CORE <--> VOICE & OLLAMA & OS & DB
    end

    subgraph EXTERNAL["EXTERNAL SERVICES"]
        GEMINI["Gemini API"]
        INTERNET["Internet Sources"]
    end

    USER <--> UI
    CORE <--> GEMINI & INTERNET
```

### Recommended Environment

| Component | Configuration |
|:---|:---|
| Operating system | Windows 11 x64 |
| Python | 3.12 |
| Processor | Modern multi-core x64 CPU |
| Memory | 16–32 GB |
| GPU | Optional |
| Audio | Microphone and audio output |

Hardware recommendations remain provisional pending deployment benchmarking.

### Repository

```bash
git clone https://github.com/HR-Presents/Jarvis.git
cd Jarvis
```

### Local Intelligence

Install [Ollama](https://ollama.com/) and configure a compatible model.

```bash
ollama pull qwen3.5:2b
```

### Cloud Intelligence

Configure Google Gemini using credentials obtained from [Google AI Studio](https://aistudio.google.com/).

API credentials must remain outside version-controlled source files.

The complete installation manifest and distribution launcher are pending release verification.

---

## Operational Security

JARVIS incorporates a controlled execution architecture intended to preserve user authority over sensitive operations.

```text
Instruction
    │
    ▼
Intent validation
    │
    ▼
Authorization ────── Denied ──► Cancelled
    │
    ▼
Supported tool execution
    │
    ▼
Outcome verification
    │
    ├── Confirmed
    ├── Partial / Unverified
    └── Failed
```

| Control | Purpose |
|:---|:---|
| Authorization | User approval for sensitive operations |
| Tool validation | Restrict execution to supported interfaces |
| Workspace boundaries | Restrict managed project and file operations |
| Session authentication | Protect local browser communication |
| Credential management | Keep provider credentials outside source code |
| Cancellation | Cooperatively interrupt supported tasks |
| Recovery | Preserve project backups and restoration options |

Generated software requires review before execution. Workspace boundaries are not a complete operating system sandbox.

---

## Engineering Status

| Subsystem | Development validation |
|:---|:---:|
| Hybrid AI inference | Demonstrated |
| Neural speech synthesis | Demonstrated |
| Voice recognition | Demonstrated |
| Windows application launching | Demonstrated |
| System telemetry | Demonstrated |
| Software generation | Demonstrated |
| Program execution | Demonstrated |
| Internet retrieval | Demonstrated |
| Research synthesis | Refinement |
| Application verification | Refinement |
| Complex workflows | Validation |
| Client deployment | Pending |

JARVIS is an active engineering project. Development demonstrations do not imply unrestricted Windows control, independently verified research accuracy or production certification.

---

<div align="center">

### HR-PRESENTS

**Artificial Intelligence · Systems Engineering · Automation**

[![GitHub](https://img.shields.io/badge/HR--Presents-09090b?style=for-the-badge&logo=github&logoColor=white)](https://github.com/HR-Presents)

<br>

**J . A . R . V . I . S**

`INTELLIGENCE IS THE INPUT. EXECUTION IS THE OUTPUT.`

</div>
