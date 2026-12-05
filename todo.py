tasks=[]
while True:
    print("1 - показать дела: ")
    print("2 - добавить дело: ")
    print("3 - удалить дело: ")
    print("0 - выход")
    choise=input("выбери пункт: ")
    if choise=="0":
        break
    elif choise=="1":
        if not tasks:
            print("список пуст")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
    elif choise=="2":
        task=input("что добавить?: ")
        tasks.append(task)
        print("добавлено")
    elif choise=="3":
        num=int(input("номер дела: "))
        if 1<=num<=len(tasks):
            tasks.pop(num-1)    
            print("удалено")
        else:
            print("нет такого номера")
    else:
        print("нет такого пункта")
