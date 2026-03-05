from datetime import datetime

from srs.api.adapter import APIAdapter
from srs.file_handler.file_json import JSONFileHandler
from srs.models.aeroplane import Aeroplanes


def print_header(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def main():

    print_header("ДОБРО ПОЖАЛОВАТЬ В ПРОГРАММУ МОНИТОРИНГА САМОЛЕТОВ")

    country = input("\nВведите название страны для поиска самолетов: ").strip()
    print(f"\nЗапрашиваем данные о самолетах в воздушном пространстве {country}...")

    data = APIAdapter().get_aeroplanes(country)
    print(f"Найдено {len(data['states'])} самолетов")

    planes = [Aeroplanes(*state) for state in data['states']]
    print(f"Обработано {len(planes)} самолетов")

    filename = f"aeroplanes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    JSONFileHandler(filename).add(planes)
    print(f"Данные сохранены в файл: {filename}")

    print_header("ТОП САМОЛЕТОВ ПО ВЫСОТЕ")
    n = int(input("Введите количество самолетов: "))

    sorted_planes = sorted(planes, key=lambda p: p.baro_altitude, reverse=True)[:n]
    for i, plane in enumerate(sorted_planes, 1):
        name = plane.callsign or plane.icao24
        print(f"{i}. {name} | Высота: {plane.baro_altitude:.1f} м | Страна: {plane.country_of_registration}")

    print_header("ПОИСК ПО СТРАНЕ РЕГИСТРАЦИИ")
    search_country = input("Введите страну: ").strip().lower()

    filtered = [p for p in planes if p.country_of_registration.lower() == search_country]
    print(f"\nНайдено {len(filtered)} самолетов")

    for i, plane in enumerate(filtered, 1):
        name = plane.callsign or plane.icao24
        print(f"{i}. {name} | Высота: {plane.baro_altitude:.1f} м | Скорость: {plane.velocity:.1f} м/с")

    print_header("РАБОТА ПРОГРАММЫ ЗАВЕРШЕНА")
