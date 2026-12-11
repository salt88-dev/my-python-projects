import requests

api_key = "5af6376ac9b798508018efa8f53be4d9"
city = input("Введите город: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    description = data['weather'][0]['description']
    
    print(f"Погода в городе {city}:")
    print(f"Температура: {temp}°C (ощущается как {feels_like}°C)")
    print(f"На улице: {description}")
else:
    print("Город не найден. Попробуй еще раз.")