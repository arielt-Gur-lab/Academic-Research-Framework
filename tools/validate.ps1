param([string]$Python = "")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
if (-not $Python) { $Python = Join-Path $root '.venv\Scripts\python.exe' }
Push-Location -LiteralPath $root
try {
    & $Python tools/test.py
    if ($LASTEXITCODE -ne 0) { throw "Unit/integration tests failed." }
    & $Python benchmarks/run.py
    if ($LASTEXITCODE -ne 0) { throw "Benchmarks failed." }
    & $Python tools/validate.py
    if ($LASTEXITCODE -ne 0) { throw "Structural validation failed." }
} finally { Pop-Location }
