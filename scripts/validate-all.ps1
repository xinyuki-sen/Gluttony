$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path $PSScriptRoot -Parent
$RepoSkills = Join-Path $RepoRoot "skills"
$Validator = Join-Path $RepoSkills "vishnu\scripts\validate_skill.py"

$failed = 0
Get-ChildItem -Path $RepoSkills -Directory | ForEach-Object {
    python $Validator $_.FullName
    if ($LASTEXITCODE -ne 0) {
        $failed = 1
    }
}

python (Join-Path $PSScriptRoot "repo-checks.py")
if ($LASTEXITCODE -ne 0) {
    $failed = 1
}

exit $failed
