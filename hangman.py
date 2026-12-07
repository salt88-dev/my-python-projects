import random
words = ["питон", "компьютер", "программист", "телеграм", "интернет"]
while True:
    secret = random.choice(words)
    live = 6
    display_word = ["_"] * len(secret)
    while live > 0:
        print("\n" + " ".join(display_word))
        print(f"жизней: {live}")
        guess = input("введи букву: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("эй, введи ОДНУ букву")
            continue
        if guess in secret:
            for index, letter in enumerate(secret):
                if letter == guess:
                    display_word[index] = guess
        else:
            print("такой буквы нет")
            live -= 1
        if "_" not in display_word:
            print(f"\nты победил! слово было: {secret}")
            break
    if live == 0:
        print(f"\nТы проиграл! загаданное слово: {secret}")
    again = input("\nсыграем еще раз? (да/нет): ").lower()
    if again != "да":
        print("пока!")
        break