$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path $PSScriptRoot -Parent
$HooksDir = Join-Path $RepoRoot ".git\hooks"

if (-not (Test-Path $HooksDir)) {
    throw "Git hooks directory not found at $HooksDir"
}

$PreCommit = @"
#!/bin/sh
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "scripts/validate-all.ps1"
"@

$PostSync = @"
#!/bin/sh
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "scripts/sync-local.ps1"
"@

[System.IO.File]::WriteAllText((Join-Path $HooksDir "pre-commit"), $PreCommit.Replace("`r`n", "`n"))
[System.IO.File]::WriteAllText((Join-Path $HooksDir "post-commit"), $PostSync.Replace("`r`n", "`n"))
[System.IO.File]::WriteAllText((Join-Path $HooksDir "post-merge"), $PostSync.Replace("`r`n", "`n"))

Write-Host "Installed pre-commit, post-commit, and post-merge hooks in $HooksDir" -ForegroundColor Green
