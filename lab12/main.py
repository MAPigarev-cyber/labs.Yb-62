from pathlib import Path

import logic
import storage


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data.json"


def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не должно быть пустым. Повторите ввод.")


def input_non_negative_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно ввести целое число.")
            continue
        if value < 0:
            print("Число не должно быть отрицательным.")
            continue
        return value


def show_records(records):
    if not records:
        print("Нет записей.")
        return
    for rec in sorted(records, key=lambda r: r["id"]):
        status = "прочитана" if rec["completed"] else "не прочитана"
        print(
            f"[{rec['id']}] {rec['title']} | категория: {rec['category']} | "
            f"{rec['amount']} стр. | {status}")


def cmd_add(records):
    title = input_non_empty("Название книги: ")
    category = input_non_empty("Категория: ")
    amount = input_non_negative_int("Количество страниц: ")
    rec = logic.add_record(records, title, category, amount)
    print(f"Добавлена книга с ID {rec['id']}.")


def cmd_find(records):
    query = input_non_empty("Подстрока названия: ")
    try:
        found = logic.find_records(records, query)
    except ValueError as e:
        print(f"Ошибка: {e}")
        return
    if not found:
        print("Ничего не найдено.")
        return
    for rec in found:
        status = "прочитана" if rec["completed"] else "не прочитана"
        print(f"[{rec['id']}] {rec['title']} ({status})")


def cmd_toggle(records):
    if not records:
        print("Список пуст.")
        return
    rec_id = input_non_negative_int("ID книги: ")
    print("1 — отметить как прочитанную")
    print("2 — отметить как не прочитанную")
    choice = input("Выбор: ").strip()
    if choice == "1":
        new_status = True
    elif choice == "2":
        new_status = False
    else:
        print("Неверный выбор, данные не изменены.")
        return
    if logic.set_completed(records, rec_id, new_status):
        print("Статус обновлён.")
    else:
        print(f"Книга с ID {rec_id} не найдена.")


def cmd_delete(records):
    if not records:
        print("Список пуст.")
        return
    rec_id = input_non_negative_int("ID книги для удаления: ")
    if not any(r["id"] == rec_id for r in records):
        print(f"Книга с ID {rec_id} не найдена.")
        return
    answer = input(f"Удалить книгу с ID {rec_id}? (да/нет): ").strip().lower()
    if answer != "да":
        print("Удаление отменено.")
        return
    logic.delete_record(records, rec_id)
    print("Книга удалена.")


def cmd_stats(records):
    st = logic.statistics(records)
    print(f"Всего записей: {st['total']}")
    print(f"Прочитано: {st['done']}")
    print(f"Не прочитано: {st['not_done']}")
    print(f"Суммарно страниц: {st['total_amount']}")
    if st["by_category"]:
        print("По категориям:")
        for cat, amount in st["by_category"].items():
            print(f"  {cat}: {amount}")
    else:
        print("По категориям: (пусто)")


def cmd_save(records):
    try:
        storage.save_records(DATA_PATH, records)
    except OSError as e:
        print(f"Не удалось сохранить: {e}")
        return False
    print("Данные сохранены.")
    return True


def ask_save_on_exit(records):
    while True:
        answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
        if answer == "да":
            return cmd_save(records)
        if answer == "нет":
            return True
        print("Ответьте 'да' или 'нет'.")


def main():
    try:
        records = storage.load_records(DATA_PATH)
    except (ValueError, OSError) as e:
        print(f"Ошибка загрузки данных: {e}")
        print("Файл не будет перезаписан. Исправьте data.json и запустите снова.")
        return

    if not DATA_PATH.exists():
        print("Файл data.json не найден. Начинаем с пустого списка.")

    menu = (
        "\nМеню:\n"
        "1. Показать записи\n"
        "2. Добавить книгу\n"
        "3. Найти по названию\n"
        "4. Изменить статус\n"
        "5. Удалить запись\n"
        "6. Показать статистику\n"
        "7. Сохранить данные\n"
        "8. Выйти\n")

    while True:
        print(menu)
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            show_records(records)
        elif choice == "2":
            cmd_add(records)
        elif choice == "3":
            cmd_find(records)
        elif choice == "4":
            cmd_toggle(records)
        elif choice == "5":
            cmd_delete(records)
        elif choice == "6":
            cmd_stats(records)
        elif choice == "7":
            cmd_save(records)
        elif choice == "8":
            if ask_save_on_exit(records):
                print("До свидания.")
                break
        else:
            print("Неизвестная команда. Попробуйте снова.")


if __name__ == "__main__":
    main()
