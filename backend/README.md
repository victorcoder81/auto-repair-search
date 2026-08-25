# Python backend

The backend separates four concerns:

1. `raw_store.py` preserves the exact source response by SHA-256.
2. `normalization.py` maps source-specific fields into Pydantic contracts.
3. `search.py` defines the search boundary and provides an offline implementation.
4. `app.py` exposes the operations through FastAPI; `standalone_server.py` runs the
   complete local app using only Python's standard library plus Pydantic.

Run the tests from this directory:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

The FastAPI tests are skipped if the optional web dependencies are unavailable.
