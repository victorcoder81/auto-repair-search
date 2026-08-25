$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$python = Join-Path $backend ".venv\Scripts\python.exe"
$ruff = Join-Path $backend ".venv\Scripts\ruff.exe"

Set-Location $backend
& $python -m pytest -p no:cacheprovider --basetemp=.pytest-tmp
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $ruff check src tests
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $ruff format --check src tests
exit $LASTEXITCODE
