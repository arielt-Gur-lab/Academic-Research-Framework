param([string]$Python = "python")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $root
try {
    & $Python -c "import sys; assert sys.version_info >= (3,11), 'Python 3.11+ required'; print(sys.version)"
    if ($LASTEXITCODE -ne 0) { throw "Choose a working Python 3.11+ executable with -Python." }
    if (-not (Test-Path -LiteralPath '.venv\Scripts\python.exe')) {
        & $Python -m venv --without-pip .venv
        if ($LASTEXITCODE -ne 0) { throw "Virtual environment creation failed." }
    }
    & '.\.venv\Scripts\python.exe' tools/export.py
    if ($LASTEXITCODE -ne 0) { throw "Export failed." }
    & '.\.venv\Scripts\python.exe' tools/validate.py
    if ($LASTEXITCODE -ne 0) { throw "Validation failed." }
    Write-Output 'Repository setup complete. Run tools/validate.ps1 for tests.'
} finally { Pop-Location }
