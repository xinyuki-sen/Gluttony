$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path $PSScriptRoot -Parent
$RepoSkills = Join-Path $RepoRoot "skills"

$Targets = @(
    "$env:USERPROFILE\.gemini\config\skills",   # Antigravity
    "$env:USERPROFILE\.claude\skills",          # Claude Code
    "$env:USERPROFILE\.agents\skills",          # Codex / OpenCode / Universal .agents
    "$env:USERPROFILE\.cursor\skills"           # Cursor
)

$Skills = Get-ChildItem -Path $RepoSkills -Directory
$ValidNames = @($Skills | ForEach-Object { $_.Name })

foreach ($TargetRoot in $Targets) {
    if (-not (Test-Path $TargetRoot)) {
        New-Item -ItemType Directory -Path $TargetRoot -Force | Out-Null
    }

    # 1. Remove stale/dangling junctions that point to removed/renamed skills in this repo
    Get-ChildItem -Path $TargetRoot -Force -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            $linkTarget = ($_.Target | Select-Object -First 1)
            if ($linkTarget -and $linkTarget.StartsWith($RepoSkills, [System.StringComparison]::OrdinalIgnoreCase)) {
                if ((-not (Test-Path $linkTarget)) -or ($ValidNames -notcontains $_.Name)) {
                    cmd /c rmdir "`"$($_.FullName)`"" | Out-Null
                    Write-Host "REMOVED stale link: $($_.FullName)" -ForegroundColor DarkYellow
                }
            }
        }
    }

    # 2. Ensure junctions exist for all current skills
    foreach ($Skill in $Skills) {
        $LinkPath = Join-Path $TargetRoot $Skill.Name

        if (Test-Path $LinkPath) {
            $item = Get-Item $LinkPath -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $existingTarget = ($item.Target | Select-Object -First 1)
                if ($existingTarget -eq $Skill.FullName) {
                    continue
                }
                cmd /c rmdir "`"$LinkPath`"" | Out-Null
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
