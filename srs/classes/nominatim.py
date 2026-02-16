
from typing import List, Dict, Any

from srs.classes.abstract_for_working_with_API import AbstractForWorkingWithAPI


class Nominatim(AbstractForWorkingWithAPI):
    """Клиент для работы с Nominatim API (координаты стран)"""
    def __init__(self, base_url: str):
        super().__init__(base_url)

    def connect(self) -> bool:
        """Устанавливает соединение с API"""
        pass

    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        """Получает географические координаты страны"""
        pass

    def get_aircraft_in_area(self,
                             min_lat: float,
                             max_lat: float,
                             min_lon: float,
                             max_lon: float) -> List[Dict[str, Any]]:
        """Получает информацию о самолетах в указанной области"""
        raise NotImplementedError("Nominatim не поддерживает получение информации о самолетах")