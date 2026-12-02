param([string]$Python = "")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
if (-not $Python) { $Python = Join-Path $root '.venv\Scripts\python.exe' }
Push-Location -LiteralPath $root
try {
    & $Python tools/export.py
    if ($LASTEXITCODE -ne 0) { throw "Export failed." }
    & $Python tools/validate.py
    if ($LASTEXITCODE -ne 0) { throw "Validation failed." }
} finally { Pop-Location }
