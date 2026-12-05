import requests
data=requests.get("https://www.cbr-xml-daily.ru/daily_json.js").json()
rate = data["Valute"]["USD"]["Value"]
while True:
    rub=float(input("сколько рублей: "))
    if rub==0:
        break
    usd=rub/rate
    print(f"это {round(usd, 2)} долларов")