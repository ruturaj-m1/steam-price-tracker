import tempfile
from pathlib import Path

from database.json_store import JsonStore

def test_json_store_roundtrip(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        # JsonStore always writes under Config.BASE_DIR / "data",
        # so point BASE_DIR at a throwaway directory for this test.
        from config.config import Config
        monkeypatch.setattr(Config, "BASE_DIR", Path(tmp))

        store = JsonStore("data.json")
        row = store.insert({"id_marker": "1", "name": "Test"})
        assert row["name"] == "Test"

        all_rows = store.all()
        assert len(all_rows) == 1
        assert all_rows[0]["id_marker"] == "1"

        found = store.find_one(id_marker="1")
        assert found is not None

        removed = store.delete(id_marker="1")
        assert removed == 1
        assert store.all() == []