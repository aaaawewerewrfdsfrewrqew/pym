import requests

apikey="0675ff8f42060ca56685d4a5823cc7ec"
while True:
 city=input("Введіть назву міста: ")
 unit=input("Введіть одиниці вимірювання (metric, imperial): ")
 url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}&units={unit}&lang=ua"
 
 response=requests.get(url)

 if response.status_code==200:
     data=response.json()
     city=data["name"]
     country=data["sys"]["country"]
     temp=data["main"]["temp"]
     weather_desc=data["weather"][0]["description"]
     hum=data["main"]["humidity"]
     wind_speed=data["wind"]["speed"]

     print(f"=== Країна, місто:", country, city)
     print(f"=== Температура {temp}°C")
     print(f"=== Опис погоди:", weather_desc)
     print(f"=== Вологість: {hum}% ===")
     print(f"=== Швидкість вітру: {wind_speed} м/с")
 else:
    print(f"Помилка, код: {response.status_code}")
    if response.status_code==404:
        print("Місто не знайдено. Перевірте правильність введення назви міста.")
    elif response.status_code==500: 
        print("Помилка сервера. Спробуйте пізніше")
    else:
        print("Сталася помилка при отриманні даних про погоду.")
 resp=input("Хочете зробити ще один запит? (+/-): ")
 if resp=="+":
    continue
 elif resp=="-":
    exit()
