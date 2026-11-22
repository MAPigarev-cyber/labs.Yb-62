def validate_records(records):
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком.")

    seen_ids = set()
    for i, rec in enumerate(records):
        if not isinstance(rec, dict):
            raise ValueError(f"Запись {i}: должна быть словарём.")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in rec:
                raise ValueError(f"Запись {i}: отсутствует ключ '{key}'.")

        if type(rec["id"]) is not int or rec["id"] <= 0:
            raise ValueError(f"Запись {i}: 'id' должен быть положительным целым.")
        if rec["id"] in seen_ids:
            raise ValueError(f"Запись {i}: повторяющийся 'id' = {rec['id']}.")
        seen_ids.add(rec["id"])

        if not isinstance(rec["title"], str) or not rec["title"].strip():
            raise ValueError(f"Запись {i}: 'title' должен быть непустой строкой.")
        if not isinstance(rec["category"], str) or not rec["category"].strip():
            raise ValueError(f"Запись {i}: 'category' должен быть непустой строкой.")

        if type(rec["amount"]) is not int or rec["amount"] < 0:
            raise ValueError(f"Запись {i}: 'amount' должен быть целым >= 0.")

        if type(rec["completed"]) is not bool:
            raise ValueError(f"Запись {i}: 'completed' должен быть bool.")


def next_id(records):
    if not records:
        return 1
    return max(rec["id"] for rec in records) + 1


def add_record(records, title, category, amount):
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,}
    records.append(record)
    return record


def find_records(records, query):
    if not query or not query.strip():
        raise ValueError("Поисковый запрос не должен быть пустым.")
    q = query.strip().lower()
    return [rec for rec in records if q in rec["title"].lower()]


def set_completed(records, record_id, completed):
    for rec in records:
        if rec["id"] == record_id:
            rec["completed"] = bool(completed)
            return True
    return False


def delete_record(records, record_id):
    for i, rec in enumerate(records):
        if rec["id"] == record_id:
            del records[i]
            return True
    return False


def statistics(records):
    total = len(records)
    done = sum(1 for r in records if r["completed"])
    total_amount = sum(r["amount"] for r in records)
    by_cat = {}
    for r in records:
        cat = r["category"].strip()
        by_cat[cat] = by_cat.get(cat, 0) + r["amount"]
    return {
        "total": total,
        "done": done,
        "not_done": total - done,
        "total_amount": total_amount,
        "by_category": dict(sorted(by_cat.items())),
    }
