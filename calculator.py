while True:
    a = float(input("первое число: "))
    b = float(input("второе число: "))
    op = input("действие (+,-,*,/): ")
    if op == "0":
        break
    if op == "+":
        print(a+b)
    elif op == "-":
        print(a-b)
    elif op == "*":
        print(a*b)
    elif op == "/" and b != 0:
        print(a/b)
    elif op == "/":
        print("делить на 0 нельзя")
    else:
        print("не знаю такого действия")