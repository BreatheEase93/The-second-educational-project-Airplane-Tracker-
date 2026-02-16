from abc import ABC, abstractmethod
from typing import List, Dict, Any


class AbstractForWorkingWithAPI(ABC):
    """Абстрактный класс для работы с API"""
    def __init__(self, base_url: str):
        self.base_url = base_url

    @abstractmethod
    def connect(self) -> bool:
        """Устанавливает соединение с API"""
        pass

    @abstractmethod
    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        """Получает географические координаты страны"""
        pass

    @abstractmethod
    def get_aircraft_in_area(self,
                             min_lat: float,
                             max_lat: float,
                             min_lon: float,
                             max_lon: float) -> List[Dict[str, Any]]:
        """Получает информацию о самолетах в указанной области"""
        pass
