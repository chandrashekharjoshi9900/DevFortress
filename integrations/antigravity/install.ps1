# Install DevFortress skills into a target project or global Antigravity config (Windows PowerShell)
param(
    [string]$TargetProject = "",
    [switch]$Global
)

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$SkillsSrc = Join-Path $RepoRoot ".agents\skills"

if ($Global) {
    $Dest = Join-Path $env:USERPROFILE ".gemini\config\skills"
} elseif ($TargetProject -ne "") {
    $Dest = Join-Path $TargetProject ".agents\skills"
} else {
    Write-Error "Specify -TargetProject <path> or -Global."
    exit 1
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
Copy-Item -Path (Join-Path $SkillsSrc "*") -Destination $Dest -Recurse -Force
Write-Host "Installed DevFortress skills to $Dest"
