import unittest
from unittest.mock import patch, MagicMock

from srs.api.adapter import APIAdapter


class TestAPIAdapter(unittest.TestCase):
    """Тесты для APIAdapter"""

    def setUp(self):
        """Этот метод выполняется перед каждым тестом"""
        self.adapter = APIAdapter()
        self.test_country = "Canada"

        self.mock_nominatim_response = [
            {
                "place_id": 123456,
                "boundingbox": ["45.0", "50.0", "-75.0", "-70.0"],
                "display_name": "Canada"
            }
        ]

        self.mock_opensky_response = {
            "time": 1641234567,
            "states": [
                ["abc123", "C123", "Canada", 1641234567, 45.5, -73.5, 10000],
                ["def456", "D456", "Canada", 1641234567, 46.5, -74.5, 11000]
            ]
        }

    @patch('srs.api.adapter.get')
    def test_get_geo_coordinates_success(self, mock_get):
        """Тест успешного получения координат страны"""
        mock_response = MagicMock()
        mock_response.json.return_value = self.mock_nominatim_response
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        result = self.adapter.get_geo_coordinates(self.test_country)

        expected_coordinates = ["45.0", "50.0", "-75.0", "-70.0"]

        self.assertEqual(result, expected_coordinates)
        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        self.assertEqual(kwargs['url'], 'https://nominatim.openstreetmap.org/search')
        self.assertEqual(kwargs['params']['country'], 'Canada')
        self.assertEqual(kwargs['params']['format'], 'json')
        self.assertEqual(kwargs['headers']['User-Agent'], 'test-app')

    @patch('srs.api.adapter.get')
    def test_get_geo_coordinates_country_not_found(self, mock_get):
        """Тест, когда страна не найдена"""
        mock_response = MagicMock()
        mock_response.json.return_value = []  # Пустой ответ
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        with self.assertRaises(ValueError) as context:
            self.adapter.get_geo_coordinates("NonExistentCountry")

        self.assertIn("Страна 'NonExistentCountry' не найдена", str(context.exception))

    @patch('srs.api.adapter.get')
    def test_get_aeroplanes_success(self, mock_get):
        """Тест успешного получения самолетов"""
        mock_response1 = MagicMock()
        mock_response1.json.return_value = self.mock_nominatim_response
        mock_response1.raise_for_status.return_value = None

        mock_response2 = MagicMock()
        mock_response2.json.return_value = self.mock_opensky_response
        mock_response2.raise_for_status.return_value = None

        mock_get.side_effect = [mock_response1, mock_response2]

        result = self.adapter.get_aeroplanes(self.test_country)

        self.assertEqual(result, self.mock_opensky_response)
        self.assertEqual(self.adapter.aeroplanes, self.mock_opensky_response)

        self.assertEqual(mock_get.call_count, 2)

    @patch('srs.api.adapter.get')
    def test_get_aeroplanes_opensky_api_error(self, mock_get):
        """Тест ошибки OpenSky API"""
        mock_response1 = MagicMock()
        mock_response1.json.return_value = self.mock_nominatim_response
        mock_response1.raise_for_status.return_value = None

        # Второй запрос вызывает ошибку
        mock_get.side_effect = [mock_response1, Exception("Connection error")]
        result = self.adapter.get_aeroplanes(self.test_country)

        self.assertIsNone(result)  # Должен вернуть None при ошибке

    @patch('srs.api.adapter.get')
    def test_fetch_data_without_headers(self, mock_get):
        """Тест fetch_data без заголовков"""
        mock_response = MagicMock()
        mock_response.json.return_value = {"test": "data"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = self.adapter.fetch_data(
            url="https://test.com/api",
            params={"key": "value"}
        )

        self.assertEqual(result, {"test": "data"})
        mock_get.assert_called_with(
            url="https://test.com/api",
            params={"key": "value"},
            headers=None
        )
