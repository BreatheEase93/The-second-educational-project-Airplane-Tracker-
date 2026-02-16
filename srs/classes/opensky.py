
from typing import List, Dict, Any

from srs.classes.abstract_for_working_with_API import AbstractForWorkingWithAPI


class OpenSky(AbstractForWorkingWithAPI):
    """Клиент для работы с OpenSky Network API (информация о самолетах)"""
    def __init__(self, base_url: str):
        super().__init__(base_url)

    def connect(self) -> bool:
        """Устанавливает соединение с API"""
        pass

    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        """Получает географические координаты страны"""
        raise NotImplementedError("OpenSky не поддерживает получение координат стран")

    def get_aircraft_in_area(self,
                             min_lat: float,
                             max_lat: float,
                             min_lon: float,
                             max_lon: float) -> List[Dict[str, Any]]:
        """Получает информацию о самолетах в указанной области"""
        pass