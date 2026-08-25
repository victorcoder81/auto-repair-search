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
$env:SEARCH_BACKEND = "memory"
& $python -m auto_repair_search.standalone_server
