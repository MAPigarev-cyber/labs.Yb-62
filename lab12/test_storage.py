import json
from pathlib import Path
from tempfile import TemporaryDirectory

import storage


SAMPLE = [
    {"id": 1, "title": "A", "category": "X", "amount": 10, "completed": False},
    {"id": 2, "title": "B", "category": "Y", "amount": 20, "completed": True},
]


def test_load_missing_returns_empty():
    with TemporaryDirectory() as d:
        path = Path(d) / "data.json"
        assert storage.load_records(path) == []


def test_save_and_load_roundtrip():
    with TemporaryDirectory() as d:
        path = Path(d) / "data.json"
        storage.save_records(path, SAMPLE)
        restored = storage.load_records(path)
        assert restored == SAMPLE


def test_load_invalid_json():
    with TemporaryDirectory() as d:
        path = Path(d) / "data.json"
        path.write_text("{not valid", encoding="utf-8")
        try:
            storage.load_records(path)
            assert False
        except ValueError:
            pass


def test_load_invalid_structure():
    with TemporaryDirectory() as d:
        path = Path(d) / "data.json"
        path.write_text(json.dumps([{"id": 1}]), encoding="utf-8")
        try:
            storage.load_records(path)
            assert False
        except ValueError:
            pass


if __name__ == "__main__":
    test_load_missing_returns_empty()
    test_save_and_load_roundtrip()
    test_load_invalid_json()
    test_load_invalid_structure()
    print("test_storage: все проверки пройдены")
