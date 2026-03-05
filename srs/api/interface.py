from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class AbstractAPIAdapter(ABC):
    """Абстрактный класс для работы с API"""

    @abstractmethod
    def get_geo_coordinates(self, country: str) -> List[str]:
        """Получение географических координат страны"""
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]:
        """Получение информации о самолетах в воздушном пространстве страны"""
        pass

    @abstractmethod
    def _fetch_data(
        self, url: str, params: Dict[str, Any], headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """Базовый метод для получения данных от API"""
        pass
