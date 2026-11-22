def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком.")

    seen_ids = set()
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(f"Элемент {i}: должен быть словарем.")
        
        
        if "id" not in item:
            raise ValueError(f"Элемент {i}: отсутствует поле 'id'.")
        if type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"Элемент {i}: 'id' должен быть положительным целым числом.")
        if item["id"] in seen_ids:
            raise ValueError(f"Элемент {i}: повторяющийся 'id' = {item['id']}.")
        seen_ids.add(item["id"])

        
        if "userId" not in item:
            raise ValueError(f"Элемент {i}: отсутствует поле 'userId'.")
        if type(item["userId"]) is not int or item["userId"] <= 0:
            raise ValueError(f"Элемент {i}: 'userId' должен быть положительным целым числом.")

        
        if "title" not in item:
            raise ValueError(f"Элемент {i}: отсутствует поле 'title'.")
        if not isinstance(item["title"], str) or not item["title"].strip():
            raise ValueError(f"Элемент {i}: 'title' должен быть непустой строкой.")

        
        if "completed" not in item:
            raise ValueError(f"Элемент {i}: отсутствует поле 'completed'.")
        if type(item["completed"]) is not bool:
            raise ValueError(f"Элемент {i}: 'completed' должен быть логическим (true/false).")


def completion_counts(todos):
    counts = {}
    for item in todos:
        uid = item["userId"]
        if uid not in counts:
            counts[uid] = 0
        if item["completed"]:
            counts[uid] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    
    max_completed = max(counts.values())
    if max_completed == 0:
        return []
    
    
    leaders = [uid for uid, count in counts.items() if count == max_completed]
    return sorted(leaders)


def select_tasks(todos, user_id, parameter=None):
    
#Индивидуальный вариант 2: Возвращает список завершенных задач указанного пользователя.

    result = []
    for item in todos:
        if item["userId"] == user_id and item["completed"] is True:
            result.append(item)
    return result
