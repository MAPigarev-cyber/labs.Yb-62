import json
from analysis import validate_todos, completion_counts, top_users, select_tasks

def test_validate():
    valid = [{"id": 1, "userId": 5, "title": "A", "completed": True}]
    validate_todos(valid)
    
    try:
        validate_todos({})
        assert False
    except ValueError:
        pass

    try:
        validate_todos([
            {"id": 1, "userId": 5, "title": "A", "completed": True},
            {"id": 1, "userId": 5, "title": "B", "completed": False}])
        assert False
    except ValueError:
        pass

    try:
        validate_todos([{"id": 1, "userId": 5, "title": "A", "completed": "false"}])
        assert False
    except ValueError:
        pass

    try:
        validate_todos([{"id": True, "userId": 5, "title": "A", "completed": True}])
        assert False
    except ValueError:
        pass

def test_counts_and_leaders():
    todos = [
        {"id": 1, "userId": 5, "title": "A", "completed": True},
        {"id": 2, "userId": 5, "title": "B", "completed": False},
        {"id": 3, "userId": 10, "title": "C", "completed": True},
        {"id": 4, "userId": 10, "title": "D", "completed": True},
        {"id": 5, "userId": 5, "title": "E", "completed": True}]
    counts = completion_counts(todos)
    assert counts == {5: 2, 10: 2}
    assert top_users(counts) == [5, 10]

    assert top_users({}) == []
    assert completion_counts([]) == {}

    todos_false = [{"id": 1, "userId": 1, "title": "A", "completed": False}]
    counts_false = completion_counts(todos_false)
    assert counts_false == {1: 0}
    assert top_users(counts_false) == []

def test_select_tasks_variant_2():
    todos = [
        {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
        {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
        {"id": 3, "userId": 10, "title": "Строки", "completed": True},
        {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
        {"id": 5, "userId": 5, "title": "Списки", "completed": True}]
    
    result = select_tasks(todos, 5)
    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 5

    assert select_tasks(todos, 999) == []

    todos_no_complete = [{"id": 1, "userId": 1, "title": "A", "completed": False}]
    assert select_tasks(todos_no_complete, 1) == []

def test_json_roundtrip():
    todos = [{"id": 1, "userId": 5, "title": "A", "completed": True}]
    res = select_tasks(todos, 5)
    dumped = json.dumps(res)
    loaded = json.loads(dumped)
    assert loaded == res

if __name__ == "__main__":
    test_validate()
    test_counts_and_leaders()
    test_select_tasks_variant_2()
    test_json_roundtrip()
    print("Все тесты пройдены успешно!")
