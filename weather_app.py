import os
import requests
from dotenv import load_dotenv

# Загружаем переменные из .env — ключ попадает в os.environ
load_dotenv()
API_KEY = os.getenv("API_KEY")


def get_coordinates(city: str) -> tuple[float, float]:
    """
    Получает координаты (lat, lon) по названию города
    через OpenWeather Geocoding API.
    Возвращает кортеж (lat, lon) или None при ошибке.
    """
    url = (
        f"http://api.openweathermap.org/geo/1.0/direct"
        f"?q={city}&limit=1&lang=ru&appid={API_KEY}"
    )
    response = requests.get(url)

    if response.status_code == 401:
        print("Ошибка: невалидный API-ключ. Проверь файл .env.")
        return None

    if response.status_code != 200:
        print(f"Ошибка геокодинга: статус {response.status_code}")
        return None

    data = response.json()

    if not data:
        print(f"Город «{city}» не найден. Проверь название.")
        return None

    lat = data[0]["lat"]
    lon = data[0]["lon"]
    return lat, lon


def get_weather_by_coordinates(lat: float, lon: float) -> dict:
    """
    Получает текущую погоду по координатам
    через OpenWeather Current Weather API.
    Возвращает словарь с данными или None при ошибке.
    """
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&units=metric&lang=ru&appid={API_KEY}"
    )
    response = requests.get(url)

    if response.status_code == 401:
        print("Ошибка: невалидный API-ключ. Проверь файл .env.")
        return None

    if response.status_code != 200:
        print(f"Ошибка получения погоды: статус {response.status_code}")
        return None

    return response.json()


def main():
    """Точка входа: запрашивает город, выводит погоду."""
    city = input("Введи название города: ").strip()

    if not city:
        print("Название города не может быть пустым.")
        return

    # Шаг 1: получаем координаты
    coords = get_coordinates(city)
    if coords is None:
        return

    lat, lon = coords

    # Шаг 2: получаем погоду по координатам
    weather = get_weather_by_coordinates(lat, lon)
    if weather is None:
        return

    # Извлекаем нужные данные из ответа
    temp = weather["main"]["temp"]
    description = weather["weather"][0]["description"]

    print(f"Погода в {city}: {temp}°C, {description}")


if __name__ == "__main__":
    main()
