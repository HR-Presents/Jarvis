<div align="center">

# J.A.R.V.I.S.

### Autonomous Intelligence. Native Execution.

`VOICE-FIRST` / `HYBRID INTELLIGENCE` / `WINDOWS NATIVE`

![Status](https://img.shields.io/badge/STATUS-ACTIVE_DEVELOPMENT-0d1117?style=flat-square&labelColor=161b22&color=238636)
![Architecture](https://img.shields.io/badge/ARCHITECTURE-AGENTIC-0d1117?style=flat-square&labelColor=161b22)
![Platform](https://img.shields.io/badge/PLATFORM-WINDOWS-0d1117?style=flat-square&labelColor=161b22)

**Designed & Engineered by [HR-Presents](https://github.com/HR-Presents)**

</div>

---

## About

JARVIS is a voice-driven autonomous AI agent engineered to connect human intelligence with computer execution.

It integrates language models, neural speech, native operating system interfaces and specialized execution engines into a unified personal intelligence system.

From developing software and conducting internet research to controlling Windows applications, JARVIS translates natural language into structured, actionable operations.

The objective is simple: **an AI system capable of doing the work, not merely explaining how to do it.**

## Core Systems

<table>
<tr>
<td width="50%">

### Autonomous Software Engineering

- Natural language to executable software
- Multi-file project generation
- Source code analysis
- Runtime diagnostics
- Code repair and validation
- Project recovery and persistence

</td>
<td width="50%">

### Internet Research

- Multi-provider search
- Intelligent query expansion
- Web content extraction
- Evidence-oriented analysis
- Source-linked findings
- Persistent research reports

</td>
</tr>
<tr>
<td width="50%">

### Native Windows Automation

- Application discovery and launching
- Window and interface management
- Keyboard and desktop interaction
- Filesystem operations
- Real-time system telemetry
- Multi-step task execution

</td>
<td width="50%">

### Neural Voice Intelligence

- Local speech recognition
- Natural neural speech synthesis
- British English voice profile
- CPU-compatible inference
- Interruptible audio playback
- Native speech fallback

</td>
</tr>
<tr>
<td colspan="2">

### Hybrid Conversational Intelligence

Cloud-based reasoning, local language models and deterministic native tools operate through a unified intelligence runtime. JARVIS selects appropriate execution paths according to the nature of the instruction and configured provider availability.

</td>
</tr>
</table>

## System Architecture

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"monospace","primaryColor":"#161b22","primaryTextColor":"#e6edf3","primaryBorderColor":"#30363d","lineColor":"#64748b","clusterBkg":"#64748b08","clusterBorder":"#64748b"}}}%%
flowchart TB
    USER(("USER"))

    subgraph UI["01 ─ INTERACTION"]
        direction LR
        MIC["Voice Input"]
        TEXT["Text Input"]
        STT["Whisper"]
        MIC --> STT
    end

    subgraph CORE["02 ─ ORCHESTRATION"]
        direction TB
        RUNTIME["Runtime Controller"]
        INTENT["Intent Classification"]
        PLANNER["Task Planner"]
        RUNTIME --> INTENT
        INTENT --> PLANNER
    end

    subgraph AI["03 ─ INTELLIGENCE"]
        direction LR
        NATIVE["Native Tools"]
        GEMINI["Gemini"]
        QWEN["Qwen / Ollama"]
        GEMINI -. Fallback .-> QWEN
    end

    CONTROL["Authorization & Action Validation"]

    subgraph EXEC["04 ─ EXECUTION ENGINES"]
        direction LR
        WINDOWS["Windows"]
        ENGINEERING["Engineering"]
        RESEARCH["Research"]
    end

    subgraph RESULT["05 ─ RESULT PROCESSING"]
        direction LR
        VERIFY["Verification"]
        RESPONSE["Response Controller"]
        VERIFY --> RESPONSE
    end

    subgraph OUTPUT["06 ─ OUTPUT"]
        direction LR
        DISPLAY["Text Response"]
        KOKORO["Neural Speech"]
        STORAGE[("Local Persistence")]
    end

    USER --> MIC & TEXT
    STT & TEXT --> RUNTIME
    INTENT --> NATIVE & GEMINI & QWEN
    PLANNER <--> GEMINI
    PLANNER <--> QWEN
    PLANNER & NATIVE --> CONTROL
    CONTROL --> WINDOWS & ENGINEERING & RESEARCH
    WINDOWS & ENGINEERING & RESEARCH --> VERIFY
    GEMINI & QWEN --> RESPONSE
    RESPONSE --> DISPLAY & KOKORO
    ENGINEERING & RESEARCH --> STORAGE

    classDef core fill:#0d2137,stroke:#58a6ff,color:#ffffff,stroke-width:2px
    classDef intelligence fill:#172554,stroke:#818cf8,color:#ffffff
    classDef engine fill:#0d2925,stroke:#3fb950,color:#ffffff
    classDef output fill:#161b22,stroke:#8b949e,color:#ffffff

    class RUNTIME,INTENT,CONTROL core
    class GEMINI,QWEN,NATIVE,PLANNER intelligence
    class WINDOWS,ENGINEERING,RESEARCH engine
    class VERIFY,RESPONSE,DISPLAY,KOKORO,STORAGE output
```

JARVIS separates intelligence from execution through a layered architecture. Natural language instructions are interpreted by the runtime, routed to appropriate intelligence or execution components, and processed into structured responses.

## Intelligence Engine

JARVIS implements a hybrid reasoning architecture combining three computational approaches.

| Intelligence layer | Responsibility |
|:---|:---|
| **Deterministic Execution** | Direct execution of supported native operations without unnecessary model inference. |
| **Cloud Intelligence** | Advanced reasoning, task planning and generation through Google Gemini. |
| **Local Intelligence** | Local inference and provider fallback through Ollama and Qwen. |

```mermaid
flowchart LR
    INPUT["Instruction"] --> ROUTER{"Intent Router"}

    ROUTER -->|Native| TOOL["Deterministic Tools"]
    ROUTER -->|Reasoning| CLOUD["Gemini"]
    ROUTER -->|Local| LOCAL["Qwen"]

    CLOUD -. Fallback .-> LOCAL

    TOOL & CLOUD & LOCAL --> OUTPUT["Unified Response"]

    classDef node fill:#161b22,stroke:#58a6ff,color:#ffffff
    class INPUT,ROUTER,TOOL,CLOUD,LOCAL,OUTPUT node
```

## Neural Voice Architecture

```text
  AUDIO INPUT
       │
       ▼
  ┌─────────────────────────────────────┐
  │ FASTER WHISPER                      │
  │ Base English · INT8 · CPU           │
  └──────────────────┬──────────────────┘
                     │
                     ▼
  ┌─────────────────────────────────────┐
  │ JARVIS INTELLIGENCE RUNTIME         │
  │ Interpretation · Reasoning · Action │
  └──────────────────┬──────────────────┘
                     │
                     ▼
  ┌─────────────────────────────────────┐
  │ KOKORO 82M                          │
  │ bm_george · Neural Speech · 24 kHz  │
  └──────────────────┬──────────────────┘
                     │
                     ▼
  AUDIO OUTPUT
```

Speech recognition and synthesis execute locally, with optional cloud intelligence for reasoning and native Windows speech synthesis as a fallback.

## Execution Lifecycle

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Understand
    Understand --> Plan
    Plan --> Authorize
    Authorize --> Execute: Approved
    Authorize --> Cancelled: Denied
    Execute --> Verify
    Verify --> Completed: Confirmed
    Verify --> Partial: Unverified
    Verify --> Failed: Error
    Failed --> Plan: Supported recovery
    Completed --> [*]
    Partial --> [*]
    Cancelled --> [*]
    Failed --> [*]
```

The execution architecture incorporates structured action validation, authorization, observable result verification and supported recovery mechanisms.

Accepted operations and verified outcomes are treated separately.

## Engineering Demonstration

### Autonomous Programming

A generated Python calculator was successfully executed within the JARVIS development environment.

**Natural language instruction**

```text
Build a Python calculator.
```

**Program execution**

```text
Run project with input 1|25|17|5
```

**Observed result**

```text
Result: 42.0
Process exit code: 0
```

The engineering engine supports project generation, syntax validation, controlled execution, runtime output collection and persistent project management.

## Technology Stack

<div align="center">

### Artificial Intelligence

![Gemini](https://img.shields.io/badge/Google_Gemini-161b22?style=for-the-badge&logo=googlegemini&logoColor=58a6ff)
![Ollama](https://img.shields.io/badge/Ollama-161b22?style=for-the-badge&logo=ollama&logoColor=white)
![Qwen](https://img.shields.io/badge/Qwen-161b22?style=for-the-badge&logoColor=white)

### Voice & Machine Learning

![Whisper](https://img.shields.io/badge/Faster_Whisper-161b22?style=for-the-badge&logo=openai&logoColor=white)
![Kokoro](https://img.shields.io/badge/Kokoro_82M-161b22?style=for-the-badge)
![PyTorch](https://img.shields.io/badge/PyTorch-161b22?style=for-the-badge&logo=pytorch&logoColor=EE4C2C)
![NumPy](https://img.shields.io/badge/NumPy-161b22?style=for-the-badge&logo=numpy&logoColor=58a6ff)

### Core Engineering

![Python](https://img.shields.io/badge/Python-161b22?style=for-the-badge&logo=python&logoColor=3776AB)
![Windows](https://img.shields.io/badge/Win32_API-161b22?style=for-the-badge&logo=windows&logoColor=0078D4)
![SQLite](https://img.shields.io/badge/SQLite-161b22?style=for-the-badge&logo=sqlite&logoColor=58a6ff)

### Interface

![HTML5](https://img.shields.io/badge/HTML5-161b22?style=for-the-badge&logo=html5&logoColor=E34F26)
![CSS3](https://img.shields.io/badge/CSS3-161b22?style=for-the-badge&logo=css3&logoColor=1572B6)
![JavaScript](https://img.shields.io/badge/JavaScript-161b22?style=for-the-badge&logo=javascript&logoColor=F7DF1E)

</div>

## Engineering Principles

| Principle | Implementation |
|:---|:---|
| Local-first execution | Native operations execute directly on the Windows host. |
| Hybrid intelligence | Configurable local and cloud inference providers. |
| Modular architecture | Specialized engines for distinct operational domains. |
| Human authority | Explicit authorization for sensitive operations. |
| Observable execution | Distinction between requested and confirmed outcomes. |
| Persistent intelligence | Local conversation, project and research storage. |
| Controlled communication | Authenticated localhost interface and credential management. |

## Project Status

JARVIS is an active engineering project with demonstrated neural speech, hybrid inference, native Windows operations, software generation, program execution and internet retrieval.

Complex workflow reliability, application verification and research synthesis remain under refinement. Generated software requires appropriate review, and external service limits apply to online capabilities.

---

<div align="center">

# HR-PRESENTS

**Artificial Intelligence · Systems Engineering · Autonomous Automation**

[![GitHub](https://img.shields.io/badge/Explore_HR--Presents-161b22?style=for-the-badge&logo=github&logoColor=white)](https://github.com/HR-Presents)

<br>

**J.A.R.V.I.S.**

*Beyond conversation. Into execution.*

</div>
