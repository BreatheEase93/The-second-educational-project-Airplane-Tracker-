from requests import get

from typing import Dict, Any, Optional, List
from srs.api.interface import AbstractAPIAdapter


class APIAdapter(AbstractAPIAdapter):
    """Класс для работы с API nominatim.openstreetmap.org и opensky-network.org"""

    def __init__(self) -> None:
        self.openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.opensky_url = 'https://opensky-network.org/api/states/all'
        self.headers_nominatim = {
            'User-Agent': 'test-app',
        }
        self.aeroplanes = None

    def fetch_data(self, url: str, params: Dict[str, Any], headers: Optional[Dict[str, str]] = None)\
            -> Dict[str, Any]:
        """Базовый метод для получения данных от API"""
        response = get(url=url, params=params, headers=headers)
        response.raise_for_status()
        return response.json()

    def get_geo_coordinates(self, country: str) -> List[str]:
        """Получение географических координат страны через Nominatim API """
        params_nominatim = {
            'country': country,
            'format': 'json',
            'limit': 1,
        }

        data = self.fetch_data(
            url=self.openstreetmap_url,
            params=params_nominatim,
            headers=self.headers_nominatim
        )

        if not data:
            raise ValueError(f"Страна '{country}' не найдена")

        return data[0].get('boundingbox')

    def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]:
        """Получение информации о самолетах в воздушном пространстве страны"""
        try:
            geo_coordinates = self.get_geo_coordinates(country)

            params = {
                'lamin': geo_coordinates[0],
                'lamax': geo_coordinates[1],
                'lomin': geo_coordinates[2],
                'lomax': geo_coordinates[3],
            }

            self.aeroplanes = self.fetch_data(
                url=self.opensky_url,
                params=params
            )

            return self.aeroplanes

        except Exception as e:
            print(f"Ошибка при получении данных о самолетах: {e}")
            return None