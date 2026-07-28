$ErrorActionPreference = 'Stop'

$toolRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPath = Join-Path $toolRoot '.venv'
$pythonPath = Join-Path $venvPath 'Scripts\python.exe'

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    throw 'uv is not installed or is not available on PATH.'
}

uv venv --python 3.12 $venvPath
uv pip install --python $pythonPath `
    'faster-whisper>=1.1,<2' `
    'jsonschema>=4.23,<5'

Write-Host 'Base environment is ready. The selected Whisper model downloads on first use.'
Write-Host 'WhisperX/pyannote is an optional heavy step and is not installed automatically.'
