import random
import string

chars = string.ascii_letters + string.digits

def generate_password(length):
    password = random.choices(chars, k = length)
    return "".join(password)
while True:
    try:

        length = int(input("из скольки символов будет пароль?: "))
        break
    except ValueError:
        print("введите число!")

print(f"твой пароль: {generate_password(length)}")






