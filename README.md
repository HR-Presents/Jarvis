
<div align="center">

# JARVIS

### Autonomous Personal Intelligence System

**Voice · Intelligence · Research · Engineering · Automation**

Developed by **HR-Presents**

![Version](https://img.shields.io/badge/Version-0.1.0-0078D4?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows_x64-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge)
![Rust](https://img.shields.io/badge/Rust-Native_Runtime-222222?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Local_%26_Hybrid-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Functional_Prototype-555555?style=for-the-badge)

[Download JARVIS](https://github.com/HR-Presents/Jarvis/releases/tag/v0.1.0) · [Product Documentation](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Official-Product-Documentation.pdf) · [User Manual](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-User-Manual.pdf)

</div>

---

## Overview

JARVIS is a voice-first personal intelligence system designed to unify artificial intelligence, software engineering, internet research and desktop automation within a single Windows environment.

The system combines local language models, optional cloud intelligence, native execution tools, conversational memory and workspace-based engineering through an integrated desktop interface.

Unlike conventional conversational assistants, JARVIS is designed to translate natural-language instructions into supported, executable actions, bridging the gap between artificial intelligence and practical computing workflows.

Version 0.1.0 establishes the functional foundation of this architecture.

## Table of Contents

- [Core Capabilities](#core-capabilities)
- [System Architecture](#system-architecture)
- [Intelligence Engine](#intelligence-engine)
- [Voice Intelligence](#voice-intelligence)
- [Software Engineering](#software-engineering)
- [Windows Automation](#windows-automation)
- [Internet Research](#internet-research)
- [Memory and Context](#memory-and-context)
- [Technology Stack](#technology-stack)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Example Instructions](#example-instructions)
- [Security and Privacy](#security-and-privacy)
- [Engineering Verification](#engineering-verification)
- [Official Downloads](#official-downloads)
- [Repository Structure](#repository-structure)
- [Product Status](#product-status)
- [Licensing](#licensing)

## Core Capabilities

| Capability | Description |
| :--- | :--- |
| Conversational Intelligence | Natural-language interaction through local and optional cloud language models. |
| Voice Interaction | Speech recognition and audible response generation. |
| Hybrid AI Inference | Local inference with optional cloud-assisted processing. |
| Software Engineering | Workspace-based code generation, execution and testing. |
| Internet Research | Web search and information-assisted response generation. |
| Windows Automation | Supported application launching and system interaction. |
| System Intelligence | Hardware and operating-system information retrieval. |
| Conversational Memory | Native memory and contextual retrieval mechanisms. |
| Desktop Interface | Unified conversational and operational experience. |
| Controlled Execution | Tool-based execution within configured operational boundaries. |

## System Architecture

```mermaid
flowchart TD
    U[User] --> UI[JARVIS Desktop Interface]
    U --> V[Voice Interface]
    V --> UI

    UI --> C[Native Intelligence Runtime]

    C --> I[Inference Layer]
    I --> L[Local AI Models]
    I --> H[Optional Cloud Providers]

    C --> M[Memory and Retrieval]
    C --> T[Tool Execution Layer]

    T --> W[Windows Automation]
    T --> R[Internet Research]
    T --> E[Software Engineering]

    E --> D[Isolated Test Environment]

    C --> O[Response Generation]
    O --> UI
    O --> S[Speech Output]
```

The architecture separates user interaction, intelligence processing, contextual retrieval and tool execution.

This modular approach supports local inference, optional cloud integration and controlled execution of supported computing operations.

### Architectural Principles

- Modular intelligence and execution layers.
- Local inference availability.
- Explicit configuration for external AI services.
- Native runtime integration.
- Workspace-oriented engineering.
- Controlled system interaction.
- Human oversight of generated results.

## Intelligence Engine

JARVIS supports local and hybrid intelligence configurations.

### Local Intelligence

Local inference is provided through Ollama using compatible language models.

Development configurations include:

| Model | Parameters | Deployment |
| :--- | :--- | :--- |
| Qwen3.5 2B | Approximately 2 billion | Local |
| Qwen3.5 4B | Approximately 4 billion | Local |

Local inference enables supported conversational workflows without requiring a cloud AI subscription.

Internet-dependent operations continue to require network connectivity.

### Hybrid Intelligence

Hybrid operation enables optional cloud-assisted processing alongside local model availability.

Configured provider integrations include:

- Groq
- Google Gemini

Cloud processing requires explicit consent and user-supplied credentials.

Model availability, response quality and performance depend on the selected provider and system configuration.

### Inference Architecture

```mermaid
flowchart LR
    A[User Instruction] --> B[Intelligence Runtime]
    B --> C[Configured Inference Mode]
    C --> D[Local Inference]
    C --> E[Optional Cloud Inference]
    D --> F[Model Response]
    E --> F
    F --> G[Supported Tool Execution]
    F --> H[Conversational Response]
```

## Voice Intelligence

The voice subsystem provides spoken interaction through integrated speech recognition and speech synthesis.

### Speech Recognition

- Local speech transcription.
- Natural-language instruction processing.
- Integration with conversational workflows.
- Faster Whisper speech recognition.

### Speech Synthesis

- Audible AI-generated responses.
- Kokoro speech synthesis.
- Integration with the desktop conversational experience.

The speech subsystem was verified during development following dependency compatibility corrections.

## Software Engineering

JARVIS incorporates workspace-oriented software engineering capabilities designed to translate supported programming instructions into executable project artifacts.

### Engineering Capabilities

- Project creation.
- Source-code generation.
- Workspace file operations.
- Code implementation.
- Isolated execution.
- Automated test execution.
- Engineering result reporting.

### Engineering Workflow

```mermaid
flowchart LR
    A[User Requirements] --> B[Task Interpretation]
    B --> C[Workspace Generation]
    C --> D[Code Implementation]
    D --> E[Isolated Execution]
    E --> F[Test Verification]
    F --> G[Result Reporting]
```

### Verified Engineering Demonstration

During development, JARVIS generated a functional Python calculator project and executed its unit tests.

| Verification | Result |
| :--- | :--- |
| Project generation | Passed |
| Python source generation | Passed |
| Test execution | Passed |
| Calculator unit tests | 5/5 passed |

Generated software must be reviewed before production deployment.

## Windows Automation

The Windows integration enables controlled interaction with supported desktop operations.

### Verified Operations

- Launching Notepad.
- Retrieving processor information.
- Inspecting system memory.
- Retrieving hardware information.
- Retrieving operating-system information.

Additional operations depend on registered tools, application compatibility and execution permissions.

JARVIS does not claim unrestricted operating-system control.

## Internet Research

The research subsystem combines natural-language interaction with supported web search and information retrieval.

### Research Capabilities

- Web-assisted information retrieval.
- Search-based conversational responses.
- Information synthesis.
- Research-oriented user interaction.

Research results and model-generated interpretations should be independently verified before being used for consequential decisions.

## Memory and Context

JARVIS incorporates native conversational memory and contextual retrieval mechanisms.

The memory architecture supports contextual information retrieval within the configured runtime.

Memory behavior, persistence and retrieval quality depend on the underlying configuration and available context.

## Technology Stack

| Architectural Layer | Technology |
| :--- | :--- |
| Application Platform | Windows x64 |
| Backend Runtime | Python 3.12 |
| Native Components | Rust |
| User Interface | Web-based application interface |
| Local Inference | Ollama |
| Language Models | Qwen3.5 |
| Cloud Intelligence | Groq, Google Gemini |
| Speech Recognition | Faster Whisper |
| Speech Synthesis | Kokoro |
| Engineering Isolation | Docker |
| Windows Distribution | NSIS |
| Version Control | Git |
| Repository Hosting | GitHub |

## System Requirements

| Component | Requirement |
| :--- | :--- |
| Operating System | Windows x64 |
| Python | Python 3.12 with Python Launcher |
| Local AI Runtime | Ollama |
| Native Build Tools | Rust and Microsoft C++ Build Tools |
| Engineering Environment | Docker Desktop for isolated coding workflows |
| Network Connectivity | Required for dependency setup and internet-dependent features |
| Cloud Credentials | Optional, supplied by the user |
| Storage | Dependent on installed models and runtime components |
| Memory and GPU | Dependent on the selected model and workload |

The installer is unsigned and downloads required dependencies separately. It is not a fully offline installation package.

## Installation

### 1. Download JARVIS

Download the official Windows installer:

[Download JARVIS v0.1.0 Setup](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Setup-NSIS.exe)

### 2. Prepare the Environment

Install the required dependencies described in the official product documentation.

### 3. Install the Application

Run the Windows installer and complete the dependency setup process.

### 4. Configure Local Intelligence

Install and configure the required local language model.

### 5. Launch JARVIS

Launch the application using the installed shortcut.

### 6. Configure Optional Cloud Intelligence

Cloud provider credentials can be configured when hybrid inference is required.

For detailed installation, configuration and troubleshooting instructions, refer to the official documentation.

## Example Instructions

### Conversational Intelligence

```text
Explain the capabilities of this system.
```

### Windows Automation

```text
Open Notepad.
```

### System Intelligence

```text
Analyze my computer hardware.
```

### Internet Research

```text
Research recent developments in artificial intelligence.
```

### Software Engineering

```text
Create a Python calculator and run unit tests.
```

Execution depends on the available tools, selected inference model, system permissions and environment configuration.

## Security and Privacy

JARVIS incorporates controlled execution boundaries and explicit configuration for optional cloud inference.

### Security Considerations

- Local inference availability.
- Explicit cloud-processing consent.
- User-managed provider credentials.
- Workspace-oriented engineering operations.
- Isolated test execution.
- Restricted Windows tool availability.
- Human review of generated results.

### Cloud Processing

When hybrid processing is enabled, relevant prompts, conversation context, memory context and tool results may be processed by the configured external provider.

Users should review the privacy policies and configuration requirements of their selected providers.

JARVIS should not be granted unnecessary privileges or used for unattended consequential operations without appropriate safeguards.

## Engineering Verification

The following capabilities were demonstrated during development.

| Verification Area | Result |
| :--- | :--- |
| Conversational inference | Verified |
| Notepad launch | Verified |
| Hardware inspection | Verified |
| Web search | Verified |
| Audible speech | Verified |
| Python project generation | Verified |
| Calculator unit tests | 5/5 passed |
| Native Rust availability | Verified |
| Dependency consistency | Verified |
| Installer compilation | Verified |

These results represent development verification and do not constitute comprehensive independent certification across all supported devices.

## Official Downloads

All official distribution assets are available through the JARVIS v0.1.0 release.

| Release Asset | Download |
| :--- | :--- |
| Windows Installer | [Download Setup](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Setup-NSIS.exe) |
| Source Distribution | [Download Source](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Release-Source.zip) |
| Product Documentation | [Download Documentation](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Official-Product-Documentation.pdf) |
| User Manual | [Download User Manual](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-User-Manual.pdf) |
| Release Checksums | [Download SHA-256 Checksums](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/SHA256SUMS.txt) |

The checksum file covers the original installer and source archive. Individual documentation asset digests are available through GitHub release metadata.

## Repository Structure

```text
Jarvis/
├── README.md
├── assets/
├── requirements-audited.txt
└── prototype/
    └── v0.1.0/
        ├── JARVIS/
        ├── JARVIS.nsi
        └── release-source-manifest.json
```

| Directory or File | Purpose |
| :--- | :--- |
| assets/ | Repository assets |
| prototype/v0.1.0/JARVIS/ | Application source and runtime integration |
| JARVIS.nsi | Windows installer definition |
| release-source-manifest.json | Release source inventory |
| requirements-audited.txt | Audited dependency reference |

## Product Status

| Attribute | Information |
| :--- | :--- |
| Product | JARVIS |
| Developer | HR-Presents |
| Current Version | 0.1.0 |
| Release Classification | Functional Prototype |
| Target Platform | Windows x64 |
| Distribution | Windows Installer and Source Archive |
| Intelligence | Local and Optional Hybrid Inference |

The current release demonstrates the foundational intelligence, voice, research, engineering and Windows integration architecture.

### Known Limitations

- Variable language-model reliability.
- Restricted Windows automation coverage.
- Unsigned installer distribution.
- External dependency requirements.
- Incomplete cross-device validation.
- Generated results require independent review.

The prototype is not represented as a production-grade autonomous system.

## Licensing

Third-party components remain subject to their respective licenses and copyright notices, retained within the source distribution.

Repository availability does not independently establish licensing terms for every original project contribution.

---

<div align="center">

## HR-Presents

**Artificial Intelligence · Software Engineering · Intelligent Systems**

[GitHub Organization](https://github.com/HR-Presents) · [JARVIS Repository](https://github.com/HR-Presents/Jarvis) · [Official Release](https://github.com/HR-Presents/Jarvis/releases/tag/v0.1.0)

**JARVIS v0.1.0**

</div>

<div align="center">

# JARVIS

### Autonomous Personal Intelligence System

**Voice · Intelligence · Research · Engineering · Automation**

Developed by **HR-Presents**

![Version](https://img.shields.io/badge/Version-0.1.0-0078D4?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows_x64-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge)
![Rust](https://img.shields.io/badge/Rust-Native_Runtime-222222?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Local_%26_Hybrid-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Functional_Prototype-555555?style=for-the-badge)

[Download JARVIS](https://github.com/HR-Presents/Jarvis/releases/tag/v0.1.0) · [Product Documentation](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Official-Product-Documentation.pdf) · [User Manual](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-User-Manual.pdf)

</div>

---

## Overview

JARVIS is a voice-first personal intelligence system designed to unify artificial intelligence, software engineering, internet research and desktop automation within a single Windows environment.

The system combines local language models, optional cloud intelligence, native execution tools, conversational memory and workspace-based engineering through an integrated desktop interface.

Unlike conventional conversational assistants, JARVIS is designed to translate natural-language instructions into supported, executable actions, bridging the gap between artificial intelligence and practical computing workflows.

Version 0.1.0 establishes the functional foundation of this architecture.

## Table of Contents

- [Core Capabilities](#core-capabilities)
- [System Architecture](#system-architecture)
- [Intelligence Engine](#intelligence-engine)
- [Voice Intelligence](#voice-intelligence)
- [Software Engineering](#software-engineering)
- [Windows Automation](#windows-automation)
- [Internet Research](#internet-research)
- [Memory and Context](#memory-and-context)
- [Technology Stack](#technology-stack)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Example Instructions](#example-instructions)
- [Security and Privacy](#security-and-privacy)
- [Engineering Verification](#engineering-verification)
- [Official Downloads](#official-downloads)
- [Repository Structure](#repository-structure)
- [Product Status](#product-status)
- [Licensing](#licensing)

## Core Capabilities

| Capability | Description |
| :--- | :--- |
| Conversational Intelligence | Natural-language interaction through local and optional cloud language models. |
| Voice Interaction | Speech recognition and audible response generation. |
| Hybrid AI Inference | Local inference with optional cloud-assisted processing. |
| Software Engineering | Workspace-based code generation, execution and testing. |
| Internet Research | Web search and information-assisted response generation. |
| Windows Automation | Supported application launching and system interaction. |
| System Intelligence | Hardware and operating-system information retrieval. |
| Conversational Memory | Native memory and contextual retrieval mechanisms. |
| Desktop Interface | Unified conversational and operational experience. |
| Controlled Execution | Tool-based execution within configured operational boundaries. |

## System Architecture

```mermaid
flowchart TD
    U[User] --> UI[JARVIS Desktop Interface]
    U --> V[Voice Interface]
    V --> UI

    UI --> C[Native Intelligence Runtime]

    C --> I[Inference Layer]
    I --> L[Local AI Models]
    I --> H[Optional Cloud Providers]

    C --> M[Memory and Retrieval]
    C --> T[Tool Execution Layer]

    T --> W[Windows Automation]
    T --> R[Internet Research]
    T --> E[Software Engineering]

    E --> D[Isolated Test Environment]

    C --> O[Response Generation]
    O --> UI
    O --> S[Speech Output]
```

The architecture separates user interaction, intelligence processing, contextual retrieval and tool execution.

This modular approach supports local inference, optional cloud integration and controlled execution of supported computing operations.

### Architectural Principles

- Modular intelligence and execution layers.
- Local inference availability.
- Explicit configuration for external AI services.
- Native runtime integration.
- Workspace-oriented engineering.
- Controlled system interaction.
- Human oversight of generated results.

## Intelligence Engine

JARVIS supports local and hybrid intelligence configurations.

### Local Intelligence

Local inference is provided through Ollama using compatible language models.

Development configurations include:

| Model | Parameters | Deployment |
| :--- | :--- | :--- |
| Qwen3.5 2B | Approximately 2 billion | Local |
| Qwen3.5 4B | Approximately 4 billion | Local |

Local inference enables supported conversational workflows without requiring a cloud AI subscription.

Internet-dependent operations continue to require network connectivity.

### Hybrid Intelligence

Hybrid operation enables optional cloud-assisted processing alongside local model availability.

Configured provider integrations include:

- Groq
- Google Gemini

Cloud processing requires explicit consent and user-supplied credentials.

Model availability, response quality and performance depend on the selected provider and system configuration.

### Inference Architecture

```mermaid
flowchart LR
    A[User Instruction] --> B[Intelligence Runtime]
    B --> C[Configured Inference Mode]
    C --> D[Local Inference]
    C --> E[Optional Cloud Inference]
    D --> F[Model Response]
    E --> F
    F --> G[Supported Tool Execution]
    F --> H[Conversational Response]
```

## Voice Intelligence

The voice subsystem provides spoken interaction through integrated speech recognition and speech synthesis.

### Speech Recognition

- Local speech transcription.
- Natural-language instruction processing.
- Integration with conversational workflows.
- Faster Whisper speech recognition.

### Speech Synthesis

- Audible AI-generated responses.
- Kokoro speech synthesis.
- Integration with the desktop conversational experience.

The speech subsystem was verified during development following dependency compatibility corrections.

## Software Engineering

JARVIS incorporates workspace-oriented software engineering capabilities designed to translate supported programming instructions into executable project artifacts.

### Engineering Capabilities

- Project creation.
- Source-code generation.
- Workspace file operations.
- Code implementation.
- Isolated execution.
- Automated test execution.
- Engineering result reporting.

### Engineering Workflow

```mermaid
flowchart LR
    A[User Requirements] --> B[Task Interpretation]
    B --> C[Workspace Generation]
    C --> D[Code Implementation]
    D --> E[Isolated Execution]
    E --> F[Test Verification]
    F --> G[Result Reporting]
```

### Verified Engineering Demonstration

During development, JARVIS generated a functional Python calculator project and executed its unit tests.

| Verification | Result |
| :--- | :--- |
| Project generation | Passed |
| Python source generation | Passed |
| Test execution | Passed |
| Calculator unit tests | 5/5 passed |

Generated software must be reviewed before production deployment.

## Windows Automation

The Windows integration enables controlled interaction with supported desktop operations.

### Verified Operations

- Launching Notepad.
- Retrieving processor information.
- Inspecting system memory.
- Retrieving hardware information.
- Retrieving operating-system information.

Additional operations depend on registered tools, application compatibility and execution permissions.

JARVIS does not claim unrestricted operating-system control.

## Internet Research

The research subsystem combines natural-language interaction with supported web search and information retrieval.

### Research Capabilities

- Web-assisted information retrieval.
- Search-based conversational responses.
- Information synthesis.
- Research-oriented user interaction.

Research results and model-generated interpretations should be independently verified before being used for consequential decisions.

## Memory and Context

JARVIS incorporates native conversational memory and contextual retrieval mechanisms.

The memory architecture supports contextual information retrieval within the configured runtime.

Memory behavior, persistence and retrieval quality depend on the underlying configuration and available context.

## Technology Stack

| Architectural Layer | Technology |
| :--- | :--- |
| Application Platform | Windows x64 |
| Backend Runtime | Python 3.12 |
| Native Components | Rust |
| User Interface | Web-based application interface |
| Local Inference | Ollama |
| Language Models | Qwen3.5 |
| Cloud Intelligence | Groq, Google Gemini |
| Speech Recognition | Faster Whisper |
| Speech Synthesis | Kokoro |
| Engineering Isolation | Docker |
| Windows Distribution | NSIS |
| Version Control | Git |
| Repository Hosting | GitHub |

## System Requirements

| Component | Requirement |
| :--- | :--- |
| Operating System | Windows x64 |
| Python | Python 3.12 with Python Launcher |
| Local AI Runtime | Ollama |
| Native Build Tools | Rust and Microsoft C++ Build Tools |
| Engineering Environment | Docker Desktop for isolated coding workflows |
| Network Connectivity | Required for dependency setup and internet-dependent features |
| Cloud Credentials | Optional, supplied by the user |
| Storage | Dependent on installed models and runtime components |
| Memory and GPU | Dependent on the selected model and workload |

The installer is unsigned and downloads required dependencies separately. It is not a fully offline installation package.

## Installation

### 1. Download JARVIS

Download the official Windows installer:

[Download JARVIS v0.1.0 Setup](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Setup-NSIS.exe)

### 2. Prepare the Environment

Install the required dependencies described in the official product documentation.

### 3. Install the Application

Run the Windows installer and complete the dependency setup process.

### 4. Configure Local Intelligence

Install and configure the required local language model.

### 5. Launch JARVIS

Launch the application using the installed shortcut.

### 6. Configure Optional Cloud Intelligence

Cloud provider credentials can be configured when hybrid inference is required.

For detailed installation, configuration and troubleshooting instructions, refer to the official documentation.

## Example Instructions

### Conversational Intelligence

```text
Explain the capabilities of this system.
```

### Windows Automation

```text
Open Notepad.
```

### System Intelligence

```text
Analyze my computer hardware.
```

### Internet Research

```text
Research recent developments in artificial intelligence.
```

### Software Engineering

```text
Create a Python calculator and run unit tests.
```

Execution depends on the available tools, selected inference model, system permissions and environment configuration.

## Security and Privacy

JARVIS incorporates controlled execution boundaries and explicit configuration for optional cloud inference.

### Security Considerations

- Local inference availability.
- Explicit cloud-processing consent.
- User-managed provider credentials.
- Workspace-oriented engineering operations.
- Isolated test execution.
- Restricted Windows tool availability.
- Human review of generated results.

### Cloud Processing

When hybrid processing is enabled, relevant prompts, conversation context, memory context and tool results may be processed by the configured external provider.

Users should review the privacy policies and configuration requirements of their selected providers.

JARVIS should not be granted unnecessary privileges or used for unattended consequential operations without appropriate safeguards.

## Engineering Verification

The following capabilities were demonstrated during development.

| Verification Area | Result |
| :--- | :--- |
| Conversational inference | Verified |
| Notepad launch | Verified |
| Hardware inspection | Verified |
| Web search | Verified |
| Audible speech | Verified |
| Python project generation | Verified |
| Calculator unit tests | 5/5 passed |
| Native Rust availability | Verified |
| Dependency consistency | Verified |
| Installer compilation | Verified |

These results represent development verification and do not constitute comprehensive independent certification across all supported devices.

## Official Downloads

All official distribution assets are available through the JARVIS v0.1.0 release.

| Release Asset | Download |
| :--- | :--- |
| Windows Installer | [Download Setup](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Setup-NSIS.exe) |
| Source Distribution | [Download Source](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Release-Source.zip) |
| Product Documentation | [Download Documentation](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-Official-Product-Documentation.pdf) |
| User Manual | [Download User Manual](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/JARVIS-v0.1.0-User-Manual.pdf) |
| Release Checksums | [Download SHA-256 Checksums](https://github.com/HR-Presents/Jarvis/releases/download/v0.1.0/SHA256SUMS.txt) |

The checksum file covers the original installer and source archive. Individual documentation asset digests are available through GitHub release metadata.

## Repository Structure

```text
Jarvis/
├── README.md
├── assets/
├── requirements-audited.txt
└── prototype/
    └── v0.1.0/
        ├── JARVIS/
        ├── JARVIS.nsi
        └── release-source-manifest.json
```

| Directory or File | Purpose |
| :--- | :--- |
| assets/ | Repository assets |
| prototype/v0.1.0/JARVIS/ | Application source and runtime integration |
| JARVIS.nsi | Windows installer definition |
| release-source-manifest.json | Release source inventory |
| requirements-audited.txt | Audited dependency reference |

## Product Status

| Attribute | Information |
| :--- | :--- |
| Product | JARVIS |
| Developer | HR-Presents |
| Current Version | 0.1.0 |
| Release Classification | Functional Prototype |
| Target Platform | Windows x64 |
| Distribution | Windows Installer and Source Archive |
| Intelligence | Local and Optional Hybrid Inference |

The current release demonstrates the foundational intelligence, voice, research, engineering and Windows integration architecture.

### Known Limitations

- Variable language-model reliability.
- Restricted Windows automation coverage.
- Unsigned installer distribution.
- External dependency requirements.
- Incomplete cross-device validation.
- Generated results require independent review.

The prototype is not represented as a production-grade autonomous system.

## Licensing

Third-party components remain subject to their respective licenses and copyright notices, retained within the source distribution.

Repository availability does not independently establish licensing terms for every original project contribution.

---

<div align="center">

## HR-Presents

**Artificial Intelligence · Software Engineering · Intelligent Systems**

[GitHub Organization](https://github.com/HR-Presents) · [JARVIS Repository](https://github.com/HR-Presents/Jarvis) · [Official Release](https://github.com/HR-Presents/Jarvis/releases/tag/v0.1.0)

**JARVIS v0.1.0**

</div>
