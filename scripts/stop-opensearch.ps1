$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$docker = Get-Command docker -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source
if (-not $docker) {
    $docker = "C:\Program Files\Docker\Docker\resources\bin\docker.exe"
}

Set-Location $root
& $docker compose -f infra\docker-compose.yml down
exit $LASTEXITCODE
