import requests
from say import say


def get_weather(city):
    """
    функция получает погоду по API
    """  
    response = requests.get(f"https://wttr.in/{city}?format=j1")
    if response.status_code == 200:
        data = response.json()
        current = data['current_condition'][0]
        temp = current['temp_C']
        desc = current['weatherDesc'][0]['value']
        humidity = current['humidity']
        return f"сейчас в {city} температура {temp} влажность {humidity} погодные условия {desc}"
    else:
        return "произшла ошибка"


text = get_weather("london")
say(125, 1.0, 0, text)
