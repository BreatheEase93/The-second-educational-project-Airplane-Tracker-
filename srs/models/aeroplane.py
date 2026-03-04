from typing import Optional, Union


class Aeroplanes:
    """Класс, представляющий информацию о самолете"""

    __slots__ = (
        'icao24',
        'callsign',
        'country_of_registration',
        'time_position',
        'last_contact',
        'longitude',
        'latitude',
        'baro_altitude',
        'on_ground',
        'velocity',
        'true_track',
        'vertical_rate',
        'sensors',
        'geo_altitude',
        'squawk',
        'spi',
        'position_source',
    )

    def __init__(
        self,
        icao24: str,
        callsign: Optional[str],
        country_of_registration: Optional[str],
        time_position: Optional[int],
        last_contact: Optional[int],
        longitude: Optional[float],
        latitude: Optional[float],
        baro_altitude: Optional[float],
        on_ground: Optional[bool],
        velocity: Optional[float],
        true_track: Optional[float],
        vertical_rate: Optional[float],
        sensors: Optional[list],
        geo_altitude: Optional[float],
        squawk: Optional[str],
        spi: Optional[bool],
        position_source: Optional[int],
    ) -> None:
        """
        Инициализация объекта самолета

        Аргументы:
            icao24: Уникальный идентификатор самолета (24-битный адрес)
            callsign: Позывной самолета
            country_of_registration: Страна регистрации
            time_position: Время последнего обновления позиции
            last_contact: Время последнего контакта
            longitude: Долгота
            latitude: Широта
            baro_altitude: Барометрическая высота
            on_ground: Флаг нахождения на земле
            velocity: Скорость
            true_track: Истинный курс
            vertical_rate: Вертикальная скорость
            sensors: Список сенсоров
            geo_altitude: Географическая высота
            squawk: Код squawk
            spi: Флаг специальной обработки
            position_source: Источник позиции
        """
        self.icao24: str = self._validate_icao24(icao24)
        self.callsign: Optional[str] = callsign.strip() if callsign else None
        self.country_of_registration: Optional[str] = country_of_registration
        self.time_position: Optional[int] = time_position
        self.last_contact: Optional[int] = last_contact
        self.longitude: Optional[float] = longitude
        self.latitude: Optional[float] = latitude
        self.baro_altitude: float = self._validate_float(baro_altitude)
        self.on_ground: Optional[bool] = on_ground
        self.velocity: float = self._validate_float(velocity)
        self.true_track: Optional[float] = true_track
        self.vertical_rate: Optional[float] = vertical_rate
        self.sensors: Optional[list] = sensors
        self.geo_altitude: Optional[float] = geo_altitude
        self.squawk: Optional[str] = squawk
        self.spi: Optional[bool] = spi
        self.position_source: Optional[int] = position_source

    def _validate_icao24(self, icao24: str) -> str:
        """
        Проверка корректности ICAO24 кода

        Аргументы:
            icao24: ICAO24 код для проверки

        Возвращает:
            Очищенный ICAO24 код

        Исключения:
            ValueError: если код пустой или не строка
        """
        if not icao24 or not isinstance(icao24, str):
            raise ValueError("Некорректный ICAO24")
        return icao24.strip()

    def _validate_float(self, value: Optional[Union[float, int, str]]) -> float:
        """Преобразование значения в float с обработкой None"""
        if value is None:
            return 0.0
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0.0

    def __lt__(self, other: 'Aeroplanes') -> bool:
        """
        Магический метод для оператора '<' (меньше)
        Сравнивает самолеты по скорости
        """
        if not isinstance(other, Aeroplanes):
            return NotImplemented
        return self.velocity < other.velocity

    def __gt__(self, other: 'Aeroplanes') -> bool:
        """
        Магический метод для оператора '>' (больше)
        Сравнивает самолеты по скорости
        """
        if not isinstance(other, Aeroplanes):
            return NotImplemented
        return self.velocity > other.velocity

    def compare(self, other: 'Aeroplanes') -> str:
        """Сравнение двух самолетов по скорости и высоте с использованием магических методов"""
        name1: str = self.callsign or self.icao24
        name2: str = other.callsign or other.icao24

        # Сравнение скоростей с использованием магических методов
        if self > other:
            speed_diff: float = self.velocity - other.velocity
            speed_result: str = f"{name1} быстрее чем {name2} на {speed_diff:.1f} м/с"
        elif self < other:
            speed_diff = other.velocity - self.velocity
            speed_result = f"{name2} быстрее чем {name1} на {speed_diff:.1f} м/с"
        else:
            speed_result = f"Скорости равны: {self.velocity:.1f} м/с"

        # Сравнение высот
        alt_diff: float = self.baro_altitude - other.baro_altitude
        if alt_diff > 0:
            alt_result: str = f"у {name1} высота больше на {alt_diff:.1f} м"
        elif alt_diff < 0:
            alt_result = f"у {name1} высота меньше на {abs(alt_diff):.1f} м"
        else:
            alt_result = f"высота одинаковая: {self.baro_altitude:.1f} м"

        return f"{speed_result}, а {alt_result}"
