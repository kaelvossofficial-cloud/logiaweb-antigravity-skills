param(
    [switch]$Global,
    [string]$Target = "",
    [switch]$IncludeAgentsMd
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsDir = Join-Path $RepoRoot "skills"

if (-not (Test-Path $SkillsDir) -or (Get-ChildItem $SkillsDir -Directory).Count -eq 0) {
    Write-Host "Syncing upstream skills into ./skills first..." -ForegroundColor Cyan
    python "$RepoRoot\scripts\sync_skills.py"
}

if ($Global) {
    $Dest = Join-Path $env:USERPROFILE ".gemini\config\skills"
} elseif ($Target -ne "") {
    $Dest = $Target
} else {
    $Dest = Join-Path (Get-Location) ".agents\skills"
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null

$Count = 0
Get-ChildItem $SkillsDir -Directory | ForEach-Object {
    $DestSkill = Join-Path $Dest $_.Name
    if (Test-Path $DestSkill) { Remove-Item $DestSkill -Recurse -Force }
    Copy-Item $_.FullName -Destination $DestSkill -Recurse -Force
    $Count++
}

if ($IncludeAgentsMd -and -not $Global) {
    $ProjectRoot = Split-Path -Parent (Split-Path -Parent $Dest)
    Copy-Item (Join-Path $RepoRoot "AGENTS.md") -Destination (Join-Path $ProjectRoot "AGENTS.md") -Force
}

Write-Host "Installed $Count Antigravity skills into: $Dest" -ForegroundColor Green
Write-Host "Restart Antigravity or run '/skills reload' in Antigravity CLI to activate." -ForegroundColor Yellow
