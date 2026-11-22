import json
from pathlib import Path
import analysis

def read_positive_integer():
    """Запрашивает положительное целое число с повторным вводом."""
    while True:
        user_input = input("Введите ID пользователя (целое > 0): ")
        try:
            value = int(user_input)
            if value > 0:
                return value
            else:
                print("Ошибка: число должно быть больше нуля.")
        except ValueError:
            print("Ошибка: нужно ввести целое число.")

def main():
    base_dir = Path(__file__).resolve().parent
    todos_path = base_dir / "todos.json"
    leaders_path = base_dir / "leaders.json"
    selected_path = base_dir / "selected.json"

    try:
        # 1. Чтение и проверка входных данных
        with open(todos_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        analysis.validate_todos(data)
        print("Данные todos.json успешно прочитаны и проверены.")

        # 2. Обязательный анализ
        counts = analysis.completion_counts(data)
        leaders = analysis.top_users(counts)
        print(f"\nКоличество завершенных задач по пользователям: {counts}")
        print(f"Лидеры (максимум завершенных): {leaders}")

        # Сохранение задач лидеров
        leaders_tasks = [task for task in data if task["userId"] in leaders and task["completed"]]
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leaders_tasks, file, ensure_ascii=False, indent=2)
        print(f"Задачи лидеров сохранены в {leaders_path.name}")

        # 3. Индивидуальный вариант 2
        print("\n--- Индивидуальный вариант 2 ---")
        user_id = read_positive_integer()
        
        selected = analysis.select_tasks(data, user_id)
        
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
        
        print(f"Найдено завершенных задач для пользователя {user_id}: {len(selected)}")
        print(f"Результат сохранен в {selected_path.name}")

    except FileNotFoundError:
        print(f"Ошибка: Файл {todos_path.name} не найден.")
    except json.JSONDecodeError as e:
        print(f"Ошибка формата JSON: {e}")
    except ValueError as e:
        print(f"Ошибка структуры данных: {e}")
    except UnicodeError:
        print("Ошибка кодировки файла. Ожидается UTF-8.")
    except OSError as e:
        print(f"Ошибка доступа к файловой системе: {e}")

if __name__ == "__main__":
    main()
