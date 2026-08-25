from pathlib import Path

from auto_repair_search.raw_store import FileRawStore


def test_raw_store_is_content_addressed_and_idempotent(tmp_path: Path) -> None:
    store = FileRawStore(tmp_path)
    first = store.put(b'{"hello":"world"}')
    second = store.put(b'{"hello":"world"}')

    assert first.uri == second.uri
    assert first.path == second.path
    assert store.resolve(first.uri).read_bytes() == b'{"hello":"world"}'
