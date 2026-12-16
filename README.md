<div align="center">

# JARVIS

**A voice-first AI agent for Windows.**

Reason. Research. Build. Execute.

[![Python](https://img.shields.io/badge/Python-3.12-18181b?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-11-18181b?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_AI-18181b?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)
[![Gemini](https://img.shields.io/badge/Gemini-Cloud_AI-18181b?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)

[Features](#features) · [Architecture](#architecture) · [Quick Start](#quick-start) · [Usage](#usage) · [Security](#security)

</div>

---

## Introduction

**JARVIS is an AI agent that operates your computer, not just a chatbot that tells you how to.**

Built for Windows, JARVIS combines natural voice interaction, hybrid language model inference and native system automation to turn everyday instructions into executable tasks.

Write software, research the internet, manage applications or ask a technical question — through a single interface.

## Features

| | Capability | Implementation |
|:---:|:---|:---|
| `01` | **Autonomous Programming** | Generate, validate, execute, repair and restore software projects. |
| `02` | **Internet Research** | Search, extract, analyze and report information with source links. |
| `03` | **Windows Automation** | Launch applications, manage windows, inspect interfaces and automate supported operations. |
| `04` | **Neural Voice** | Local speech recognition and natural British English speech synthesis. |
| `05` | **Hybrid Intelligence** | Cloud reasoning, local inference and deterministic execution. |
| `06` | **Task Orchestration** | Structured planning, authorization, execution and outcome verification. |

## Architecture

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#18181b","primaryTextColor":"#ffffff","primaryBorderColor":"#52525b","lineColor":"#71717a","clusterBkg":"#71717a12","clusterBorder":"#71717a"}}}%%
flowchart TB
    USER(["USER"])

    subgraph INTERFACE["INTERFACE"]
        direction LR
        VOICE["Voice"]
        CHAT["Chat"]
    end

    CORE["JARVIS RUNTIME"]

    subgraph INTELLIGENCE["INTELLIGENCE"]
        direction LR
        ROUTER["Intent Router"]
        MODEL["Hybrid Inference"]
        PLAN["Task Planner"]
    end

    subgraph PROVIDERS["MODEL PROVIDERS"]
        direction LR
        GEMINI["Gemini"]
        QWEN["Ollama / Qwen"]
    end

    AUTH["Execution & Authorization"]

    subgraph ENGINES["EXECUTION ENGINES"]
        direction LR
        WINDOWS["Windows"]
        CODE["Programming"]
        RESEARCH["Research"]
    end

    VERIFY["Outcome Verification"]
    RESULT["Response Controller"]

    subgraph OUTPUT["OUTPUT"]
        direction LR
        TEXT["Text"]
        SPEECH["Neural Speech"]
        DATA[("Local Storage")]
    end

    USER --> VOICE & CHAT
    VOICE & CHAT --> CORE
    CORE --> ROUTER
    ROUTER --> MODEL & PLAN
    ROUTER -->|Native operation| AUTH
    MODEL <--> GEMINI & QWEN
    MODEL -->|Conversational response| RESULT
    PLAN --> AUTH
    AUTH --> WINDOWS & CODE & RESEARCH
    WINDOWS & CODE & RESEARCH --> VERIFY
    VERIFY --> RESULT
    RESULT --> TEXT & SPEECH
    CODE & RESEARCH --> DATA

    classDef core fill:#172554,stroke:#60a5fa,color:#ffffff,stroke-width:2px
    classDef engine fill:#052e2b,stroke:#34d399,color:#ffffff
    class CORE,AUTH,RESULT core
    class WINDOWS,CODE,RESEARCH engine
```

### Intelligence routing

JARVIS uses native execution for supported deterministic operations and language models for tasks requiring reasoning, planning or generation.

```mermaid
flowchart LR
    A["Instruction"] --> B{"Intent"}
    B -->|System operation| C["Native Tools"]
    B -->|Reasoning| D["Gemini"]
    B -->|Local inference| E["Qwen"]
    D -. Provider fallback .-> E
    C & D & E --> F["Response"]
```

### Voice pipeline

```text
Microphone
    │
    ▼
Faster Whisper Base
    │  INT8 · CPU
    ▼
JARVIS Runtime
    │
    ▼
Kokoro 82M
    │  bm_george · 24 kHz
    ▼
Audio Output
```

Speech recognition and synthesis operate locally. Cloud inference is optional, and native Windows speech synthesis provides a fallback when neural speech is unavailable.

## Engineering Stack

| Component | Technology |
|:---|:---|
| Language | Python 3.12 |
| Cloud inference | Google Gemini |
| Local inference | Ollama · Qwen |
| Speech recognition | Faster Whisper |
| Neural speech | Kokoro 82M · PyTorch |
| Audio | SoundDevice · NumPy |
| System automation | Win32 · Pywinauto · PyAutoGUI |
| Research | HTTP retrieval · Trafilatura |
| Persistence | SQLite · Local filesystem |
| Interface | HTML · CSS · JavaScript |
| Communication | Authenticated localhost HTTP |

## Quick Start

### Prerequisites

- Windows 11
- Python 3.12
- Git
- Microphone and audio output
- Gemini API credentials or a configured local inference environment

### Clone

```bash
git clone https://github.com/HR-Presents/Jarvis.git
cd Jarvis
```

### Local inference

Install [Ollama](https://ollama.com/) and download a compatible model:

```bash
ollama pull qwen3.5:2b
```

For systems with additional available memory:

```bash
ollama pull qwen3.5:4b
```

### Cloud inference

Obtain an API key through [Google AI Studio](https://aistudio.google.com/) and configure Gemini through the application settings.

Never commit API credentials to source control.

> **Development release:** The complete dependency installation procedure and distribution launcher are pending release validation.

## Usage

### Windows automation

```text
> Open Microsoft Edge.
> Show my system information.
> List all visible windows.
> Maximize the active window.
```

### Autonomous programming

```text
> Build a Python calculator.
> Check project.
> Run project with input 1|25|17|5
```

Observed execution output:

```text
Result: 42.0
Process exit code: 0
```

### Internet research

```text
> Research recent developments in artificial intelligence.
```

The research engine retrieves online sources, extracts accessible content, analyzes evidence and saves source-linked reports locally.

### Conversational intelligence

```text
> Explain Docker and Kubernetes.
> How does Linux manage processes?
> Explain the difference between TCP and UDP.
```

## Execution Model

```mermaid
stateDiagram-v2
    [*] --> Understanding
    Understanding --> Planning
    Planning --> Authorization
    Authorization --> Executing: Approved
    Authorization --> Cancelled: Denied
    Executing --> Verification
    Verification --> Completed: Confirmed
    Verification --> Partial: Unverified
    Verification --> Failed: Error
    Failed --> Planning: Supported recovery
    Completed --> [*]
    Partial --> [*]
    Cancelled --> [*]
    Failed --> [*]
```

JARVIS distinguishes between an accepted instruction and an observed execution outcome. Sensitive operations are subject to authorization, and incomplete or unverified actions are reported accordingly.

## Security

- Explicit authorization for sensitive operations.
- Structured tool validation and execution allowlists.
- Workspace-restricted file management.
- Authenticated localhost communication.
- Local credential management.
- Cooperative cancellation.
- Project backups and restoration.

Generated software should be reviewed before execution. Workspace restrictions are not equivalent to a complete operating system sandbox.

## Development Status

| System | Status |
|:---|:---|
| Hybrid intelligence | Demonstrated |
| Neural voice | Demonstrated |
| Speech recognition | Demonstrated |
| Native Windows operations | Demonstrated |
| Software generation and execution | Demonstrated |
| Internet retrieval | Demonstrated |
| Research synthesis | Under refinement |
| Complex workflows | Under validation |
| Application verification | Under refinement |
| Distribution package | Pending validation |

JARVIS is under active development. Its capabilities depend on available system permissions, hardware resources, configured inference providers and external service availability.

Research has no fixed application-level quota; external provider restrictions still apply.

---

<div align="center">

**Designed and engineered by HR-Presents**

[Organization](https://github.com/HR-Presents) · [Repository](https://github.com/HR-Presents/Jarvis) · [Issues](https://github.com/HR-Presents/Jarvis/issues)

`INTELLIGENCE / AUTOMATION / ENGINEERING`

</div>
