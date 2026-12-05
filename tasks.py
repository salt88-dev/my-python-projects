tasks = []
while True:
    print("1-добавить задачи")
    print("2-показать задачи")
    print("3-выйти")
    print("4-удалить задачу")
    choice = input("твое действие?: ")
    if choice == "1":
        task = input("добавь задачу: ")
        tasks.append(task)  
    elif choice == "2":
        if not tasks:
            print("список задач пуст")
        else:
            print(tasks)  
    elif choice == "3":
        break
    elif choice == "4":
        if not tasks:
            print("нечего удалять")
        else:
            print(tasks)
            delete_tasks = input("какую удаляем?: ")
            if delete_tasks in tasks:
                tasks.remove(delete_tasks)
                print("задача успешно удалена")
            else:
                print("такой задачи нету")
    else:
        print("неизвестная команда")


