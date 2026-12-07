import json
import os


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


tasks = load_tasks()

while True:
    os.system("cls" if os.name == "nt" else "clear")

    print("1 - Добавить")
    print("2 - Показать")
    print("3 - Удалить")
    print("4 - Выход")

    r = input("Выбери действие: ")

    if r == "1":
        new_task = {
            "name": input("Введите название задачи: "),
            "done": False
        }

        tasks.append(new_task)
        save_tasks(tasks)

        print("Задача добавлена!")

    elif r == "2":
        if not tasks:
            print("Нет задач")
        else:
            for index, task in enumerate(tasks, start=1):
                if task["done"]:
                    print(f"{index}. [V] {task['name']}")
                else:
                    print(f"{index}. [ ] {task['name']}")

    elif r == "3":
        if not tasks:
            print("Нет задач для удаления")
        else:
            delete = input("Какую задачу удалить (по номеру): ")

            try:
                number = int(delete)

                if 1 <= number <= len(tasks):
                    deleted_task = tasks.pop(number - 1)
                    save_tasks(tasks)
                    print(f"Удалена задача: {deleted_task['name']}")
                else:
                    print("Нет задачи с таким номером")

            except ValueError:
                print("Введи число, а не буквы")

    elif r == "4":
        print("Пока!")
        break

    else:
        print("Неизвестная команда")

    input("\nНажми Enter, чтобы продолжить...")