import json
from pathlib import Path

from logic import validate_records


def load_records(path):
    p = Path(path)
    if not p.exists():
        return []

    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Некорректный JSON: {e}")
    except UnicodeError as e:
        raise ValueError(f"Ошибка кодировки: {e}")

    validate_records(data)
    return data


def save_records(path, records):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
