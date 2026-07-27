import json
from pathlib import Path
from threading import Lock

from config.config import Config
from utils.logger import Logger

logger = Logger.get_logger()

class JsonStore:
    _locks: dict[str, Lock] = {}

    def __init__(self, filename: str):
        self.data_dir = Config.BASE_DIR / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.path: Path = self.data_dir / filename

        # One lock per file path, shared across instances.
        self._lock = JsonStore._locks.setdefault(
            str(self.path), Lock()
        )
        if not self.path.exists():
            self._write({"items": [], "next_id": 1})

#  ---------- Low level IO ----------
    def _read(self) -> dict:
        try:
            with self.path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {"items": [], "next_id": 1}

    def _write(self, payload: dict) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, default=str)

#  ---------- Public API ----------
    def all(self) -> list[dict]:
        with self._lock:
            return list(self._read().get("items", []))

    def find(self, **filters) -> list[dict]:
        return [
            row for row in self.all()
            if all(row.get(k) == v for k, v in filters.items())
        ]

    def find_one(self, **filters) -> dict | None:
        results = self.find(**filters)
        return results[0] if results else None

    def insert(self, row: dict) -> dict:
        with self._lock:
            payload = self._read()
            row = dict(row)
            row["id"] = payload.get("next_id", 1)
            payload["next_id"] = row["id"] + 1
            payload.setdefault("items", []).append(row)
            self._write(payload)
            return row

    def delete(self, **filters) -> int:
        with self._lock:
            payload = self._read()
            items = payload.get("items", [])
            keep = [
                row for row in items
                if not all(row.get(k) == v for k, v in filters.items())
            ]
            removed = len(items) - len(keep)
            payload["items"] = keep
            self._write(payload)
            return removed
