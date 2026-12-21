# Standalone installation. Requires Python 3.12 x64 and Ollama installed.
param([switch]$CoreOnly, [switch]$SkipRust)
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
$venv = Join-Path $PSScriptRoot ".venv"
$python = Join-Path $venv "Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    & py.exe -3.12 -m venv $venv
    if ($LASTEXITCODE -ne 0) { throw "Install 64-bit Python 3.12, then retry." }
}
& $python -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }
$extras = "server,memory-bm25,memory-pdf,tools-search,security-signing"
if (-not $CoreOnly) { $extras += ",desktop,voice,browser,inference-cloud,inference-google,inference-litellm,sandbox-docker,sandbox-wasm,memory-faiss,gpu-metrics" }
$source = Join-Path $PSScriptRoot "OpenJarvis"
& $python -m pip install "$source[$extras]" "httpx[socks]"
if ($LASTEXITCODE -ne 0) { throw "Official OpenJarvis dependency installation failed. Review pip output; no legacy fallback will be used." }
if (-not $SkipRust) {
    Write-Host "Building official OpenJarvis Rust extension (requires Rust 1.88+ and MSVC C++ Build Tools)..." -ForegroundColor Cyan
    $cargoBin = Join-Path $HOME ".cargo\bin"
    if (Test-Path $cargoBin) { $env:Path = "$cargoBin;$env:Path" }
    if (-not (Get-Command cargo.exe -ErrorAction SilentlyContinue)) {
        throw "Install Rustup and Visual Studio C++ Build Tools as described in README.md, then rerun. -SkipRust is a degraded core-only option."
    }
    & $python -m pip install (Join-Path $source "rust\crates\openjarvis-python")
    if ($LASTEXITCODE -ne 0) { throw "Native Rust build failed. No Python memory fallback is bundled. See README.md." }
    & $python -c "from openjarvis._rust_bridge import RUST_AVAILABLE; assert RUST_AVAILABLE; print('Native Rust extension verified')"
    if ($LASTEXITCODE -ne 0) { throw "Native Rust extension verification failed." }
} else {
    Write-Warning "Rust skipped: native memory and Rust-dependent functions are unavailable unless the extension is already installed."
}
# Validate speech runtime compatibility.
if (-not $CoreOnly) {
    & $python -c "import torch; import sys; sys.exit(0 if hasattr(torch.jit, 'script') else 1)"
    if ($LASTEXITCODE -ne 0) {
        & $python -m pip uninstall -y spacy-curated-transformers
        if ($LASTEXITCODE -ne 0) {
            throw "Speech compatibility repair failed."
        }
    }

    & $python -c "import spacy; spacy.load('en_core_web_sm')"
    if ($LASTEXITCODE -ne 0) {
        & $python -m spacy download en_core_web_sm
        if ($LASTEXITCODE -ne 0) {
            throw "English speech model installation failed."
        }
    }

    & $python -c "from kokoro import KPipeline; KPipeline(lang_code='b'); print('Kokoro speech pipeline verified')"
    if ($LASTEXITCODE -ne 0) {
        throw "Speech pipeline validation failed."
    }
}

& $python -m pip check
if ($LASTEXITCODE -ne 0) { throw "Dependency validation failed." }
if (-not $CoreOnly) {
    & $python -m playwright install chromium
    if ($LASTEXITCODE -ne 0) { throw "Chromium installation failed; retry before browser activation." }
}
Write-Host "Installation complete. Start Ollama and ensure your model is available (ollama list). Then run Start-JARVIS.cmd." -ForegroundColor Green
