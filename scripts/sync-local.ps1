$ErrorActionPreference = "Stop"

$RepoSkills = Join-Path (Split-Path $PSScriptRoot -Parent) "skills"

$Targets = @(
    "$env:USERPROFILE\.gemini\config\skills",   # Antigravity
    "$env:USERPROFILE\.claude\skills",          # Claude Code
    "$env:USERPROFILE\.agents\skills",          # Codex / Universal .agents
    "$env:USERPROFILE\.cursor\skills"           # Cursor
)

$Skills = Get-ChildItem -Path $RepoSkills -Directory

foreach ($TargetRoot in $Targets) {
    if (-not (Test-Path $TargetRoot)) {
        New-Item -ItemType Directory -Path $TargetRoot -Force | Out-Null
    }

    foreach ($Skill in $Skills) {
        $LinkPath = Join-Path $TargetRoot $Skill.Name

        if (Test-Path $LinkPath) {
            $item = Get-Item $LinkPath -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $item.Delete()
            } else {
                Write-Host "SKIP (real folder exists): $LinkPath" -ForegroundColor Yellow
                continue
            }
        }

        cmd /c mklink /J "`"$LinkPath`"" "`"$($Skill.FullName)`"" | Out-Null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "FAILED: $LinkPath" -ForegroundColor Red
        } else {
            Write-Host "LINKED: $LinkPath -> $($Skill.FullName)" -ForegroundColor Green
        }
    }
}
