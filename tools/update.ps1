param([string]$Python = "")
$ErrorActionPreference = "Stop"
# Refresh local generated distributions after reviewed canonical edits. No git pull or installer.
& (Join-Path $PSScriptRoot 'export.ps1') -Python $Python
& (Join-Path $PSScriptRoot 'validate.ps1') -Python $Python
