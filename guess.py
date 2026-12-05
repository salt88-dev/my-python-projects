import random

secret=random.randint(1, 100)
print("привет, ты в игре угадай число")

attempts = 7
while attempts > 0:

    guess=int(input("введи число, а я скажу число больше или меньше:"))
    attempts -= 1
    print(f"Осталось попыток: {attempts}")
    if (secret) == guess:
        print("угадал!!")
        break
    elif (secret) > guess:
        print("загаданное число больше")
    elif (secret) < guess:
        print("загаданное число меньше")
else:
    print(f"попытки кончились было загаданно число {secret}")
