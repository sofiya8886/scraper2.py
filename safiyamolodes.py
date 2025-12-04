from urllib.request import urlopen
import json
API_KEY = "8b18f513ac9b46d96c666f87"   
API_URL = "https://v6.exchangerate-api.com/v6/8b18f513ac9b46d96c666f87/pair/EUR/TJS"

amount = float(input("Введите сумму в евро: "))
response = urlopen(API_URL).read().decode()

if not response:
    print("NOpe")

data = json.loads(response)
if data.get("result") == "success":
    rate = data["conversion_rate"]
    converted = amount * rate

    print(f"Курс EUR → TJS: {rate}")
    print(f"{amount} EUR = {converted} TJS")

else:
    print("Ошибка API:", data.get("error-type"))
