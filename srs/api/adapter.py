from typing import Any, Dict, List, Optional

from requests import get

from srs.api.interface import AbstractAPIAdapter


class APIAdapter(AbstractAPIAdapter):
    """Класс для работы с API nominatim.openstreetmap.org и opensky-network.org"""

    def __init__(self) -> None:
        self.__openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.__opensky_url = 'https://opensky-network.org/api/states/all'
        self.__headers_nominatim = {
            'User-Agent': 'test-app',
        }
        self.__aeroplanes = None

    def _fetch_data(
        self, url: str, params: Dict[str, Any], headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """Базовый метод для получения данных от API"""
        response = get(url=url, params=params, headers=headers)

        # Простейшая проверка статус-кода ответа
        if response.status_code != 200:
            raise Exception(f"API вернул ошибку: HTTP {response.status_code}")

        response.raise_for_status()
        return response.json()

    def get_geo_coordinates(self, country: str) -> List[str]:
        """Получение географических координат страны через Nominatim API"""
        params_nominatim = {
            'country': country,
            'format': 'json',
            'limit': 1,
        }

        data = self._fetch_data(
            url=self.__openstreetmap_url, params=params_nominatim, headers=self.__headers_nominatim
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

            self.__aeroplanes = self._fetch_data(url=self.__opensky_url, params=params)

            return self.__aeroplanes

        except Exception as e:
            print(f"Ошибка при получении данных о самолетах: {e}")
            return None
