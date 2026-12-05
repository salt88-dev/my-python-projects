
print("привет ты в программе 'трекер расходов'")
balance=float(input("введи сколько сейчас у тебя денежных средств: "))
count=0
spend=0
while True:

    amount=float(input("сколько ты сейчас собрался тратить?: "))
    if amount>balance:
        print("у тебя не хватит денег на это")  
        continue
    balance-=amount
    count+=1
    spend+=amount
    print(f"у тебя остается еще {balance}")
    if amount==0:
        break
    if balance == 0:
        print("твои деньги закончились")
        break
print(f"всего операций: {count}")
print(f"всего потрачено: {spend}")