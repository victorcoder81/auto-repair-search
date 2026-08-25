$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root "backend\.venv\Scripts\python.exe"
$frontend = Join-Path $root "frontend\dist\index.html"

if (-not (Test-Path $python)) {
    throw "Python environment missing. Follow the fresh-clone setup in README.md."
}

if (-not (Test-Path $frontend)) {
    throw "Frontend build missing. Run 'cd frontend; pnpm install; pnpm build' first."
}

Set-Location $root
$docker = Get-Command docker -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source
if (-not $docker) {
    $docker = "C:\Program Files\Docker\Docker\resources\bin\docker.exe"
}
if (-not (Test-Path $docker)) {
    throw "Docker is required for OpenSearch. Start Docker Desktop and retry."
}

& $docker compose -f infra\docker-compose.yml up -d --wait
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$env:SEARCH_BACKEND = "opensearch"
$env:OPENSEARCH_URL = "http://localhost:9200"
& $python -m auto_repair_search.standalone_server
