import logic


def make_sample():
    return [
        {"id": 1, "title": "Изучаем Python", "category": "программирование", "amount": 512, "completed": False},
        {"id": 2, "title": "Чистый код", "category": "программирование", "amount": 464, "completed": True},
        {"id": 3, "title": "Мастер и Маргарита", "category": "художественная", "amount": 480, "completed": True},
        {"id": 4, "title": "Краткая история времени", "category": "наука", "amount": 232, "completed": False},
    ]


def test_validate_ok():
    logic.validate_records(make_sample())


def test_validate_errors():
    try:
        logic.validate_records({})
        assert False
    except ValueError:
        pass

    bad = make_sample() + [{"id": 1, "title": "X", "category": "Y", "amount": 1, "completed": False}]
    try:
        logic.validate_records(bad)
        assert False
    except ValueError:
        pass

    bad = [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}]
    try:
        logic.validate_records(bad)
        assert False
    except ValueError:
        pass

    bad = [{"id": 1, "title": "A", "category": "B", "amount": 1, "completed": "true"}]
    try:
        logic.validate_records(bad)
        assert False
    except ValueError:
        pass


def test_next_id():
    assert logic.next_id([]) == 1
    assert logic.next_id(make_sample()) == 5


def test_add_record():
    records = make_sample()
    rec = logic.add_record(records, "  Новая книга  ", "  наука  ", 100)
    assert rec["id"] == 5
    assert rec["title"] == "Новая книга"
    assert rec["category"] == "наука"
    assert rec["amount"] == 100
    assert rec["completed"] is False
    assert len(records) == 5


def test_find():
    records = make_sample()
    assert [r["id"] for r in logic.find_records(records, "python")] == [1]
    assert [r["id"] for r in logic.find_records(records, "PY")] == [1]
    assert [r["id"] for r in logic.find_records(records, "код")] == [2]
    assert logic.find_records(records, "несуществующее") == []
    try:
        logic.find_records(records, "   ")
        assert False
    except ValueError:
        pass


def test_set_completed():
    records = make_sample()
    assert logic.set_completed(records, 1, True) is True
    assert records[0]["completed"] is True
    assert logic.set_completed(records, 999, True) is False


def test_delete():
    records = make_sample()
    assert logic.delete_record(records, 1) is True
    assert [r["id"] for r in records] == [2, 3, 4]
    assert logic.next_id(records) == 5
    assert logic.delete_record(records, 999) is False


def test_statistics():
    st = logic.statistics(make_sample())
    assert st["total"] == 4
    assert st["done"] == 2
    assert st["not_done"] == 2
    assert st["total_amount"] == 1688
    assert st["by_category"] == {
        "наука": 232,
        "программирование": 976,
        "художественная": 480,
    }


def test_statistics_empty():
    st = logic.statistics([])
    assert st["total"] == 0
    assert st["done"] == 0
    assert st["not_done"] == 0
    assert st["total_amount"] == 0
    assert st["by_category"] == {}


if __name__ == "__main__":
    test_validate_ok()
    test_validate_errors()
    test_next_id()
    test_add_record()
    test_find()
    test_set_completed()
    test_delete()
    test_statistics()
    test_statistics_empty()
    print("test_logic: все проверки пройдены")
