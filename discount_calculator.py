
def calc_discount(amount, his_card):
    if his_card == True:
        return amount * 0.9
    else:
        return amount * 0.95
while True:

    money=float(input("сумма покупки: "))
    ask = input("у вас есть дисконтная карта?: ").lower()
    if ask == "да":
        final_price = calc_discount(money, True)
        print("вам присвоена скидка 10%")
        print(f"к оплате {final_price:.2f} рублей")
        break
    elif ask == "нет":
        final_price = calc_discount(money, False)
        print("ваша скидка 5%")
        print(f"к оплате {final_price:.2f} рублей")
        break
    else:
        print("введено некорректно")





