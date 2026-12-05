print("ДАРОВА! ты в дневнике тренировок и массы")
print("че будем делать?")
print("1-записать вес")
print("2-записать тренировку")
print("3-показать прогресс")
choice = input()
if choice == "1":
    ves = input("сколько щас весишь?: ") 
    with open("progress.txt", "a" , encoding="utf-8") as file:
        file.write(f"вес: {ves} кг\n")
    
    print("записал!")
elif choice == "2":
    print("ну давай запишем тренировку")
    tren = input("пиши: ")
    print(f"{tren},все записал твою новую тренировку")
    with open("progress.txt", "a" , encoding="utf-8") as file: 
        file.write(f"тренировка: {tren}\n")
        print("все, записал!")          
elif choice == "3":
    print("твой прогресс:")
    with open("progress.txt", "r" , encoding="utf-8") as file:
        print(file.read())
else:
    print("такой функции я не знаю")







