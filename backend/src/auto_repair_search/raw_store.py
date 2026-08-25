"""Content-addressed storage for immutable source payloads."""

import hashlib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class StoredArtifact:
    content_sha256: str
    uri: str
    path: Path


class FileRawStore:
    def __init__(self, root: Path) -> None:
        self.root = root

    def put(self, payload: bytes, suffix: str = ".json") -> StoredArtifact:
        digest = hashlib.sha256(payload).hexdigest()
        path = self.root / "sha256" / digest[:2] / f"{digest}{suffix}"
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_bytes(payload)
        return StoredArtifact(digest, f"raw://sha256/{digest}", path)

    def resolve(self, uri: str) -> Path:
        prefix = "raw://sha256/"
        if not uri.startswith(prefix):
            raise ValueError(f"Unsupported raw artifact URI: {uri}")
        digest = uri.removeprefix(prefix)
        matches = list((self.root / "sha256" / digest[:2]).glob(f"{digest}.*"))
        if len(matches) != 1:
            raise FileNotFoundError(uri)
        return matches[0]
