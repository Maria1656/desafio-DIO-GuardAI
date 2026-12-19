# Instala a skill bônus no diretório global do Gemini do usuário atual.
$ErrorActionPreference = "Stop"
$source = Join-Path $PSScriptRoot "..\.agents\skills\coffee-traceability-mentor"
$destination = Join-Path $HOME ".gemini\config\skills\coffee-traceability-mentor"

if (-not (Test-Path (Join-Path $source "SKILL.md"))) {
    throw "SKILL.md não encontrado em: $source"
}

New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item -Path (Join-Path $source "*") -Destination $destination -Recurse -Force
Write-Host "Skill instalada em: $destination"
