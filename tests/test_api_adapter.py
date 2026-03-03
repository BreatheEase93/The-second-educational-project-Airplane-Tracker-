import pytest
from unittest.mock import Mock, patch

from srs.api.adapter import APIAdapter


class TestAPIAdapter:

    @pytest.fixture
    def adapter(self):
        return APIAdapter()

    def test_init(self, adapter):
        assert adapter.openstreetmap_url == 'https://nominatim.openstreetmap.org/search'
        assert adapter.opensky_url == 'https://opensky-network.org/api/states/all'
        assert adapter.headers_nominatim == {'User-Agent': 'test-app'}

    @patch('srs.api.adapter.get')
    def test_fetch_data(self, mock_get, adapter):
        mock_response = Mock()
        mock_response.json.return_value = {'test': 'data'}
        mock_get.return_value = mock_response

        result = adapter._fetch_data('url', {'p': 1}, {'h': 'v'})

        mock_get.assert_called_once_with(url='url', params={'p': 1}, headers={'h': 'v'})
        assert result == {'test': 'data'}

    @patch('srs.api.adapter.get')
    def test_get_geo_coordinates(self, mock_get, adapter):
        mock_response = Mock()
        mock_response.json.return_value = [{'boundingbox': ['10', '20', '30', '40']}]
        mock_get.return_value = mock_response

        result = adapter.get_geo_coordinates('Russia')

        mock_get.assert_called_once_with(
            url=adapter.openstreetmap_url,
            params={'country': 'Russia', 'format': 'json', 'limit': 1},
            headers={'User-Agent': 'test-app'}
        )
        assert result == ['10', '20', '30', '40']

    @patch('srs.api.adapter.get')
    def test_get_geo_coordinates_not_found(self, mock_get, adapter):
        mock_response = Mock()
        mock_response.json.return_value = []
        mock_get.return_value = mock_response

        with pytest.raises(ValueError, match="Страна 'NonExistent' не найдена"):
            adapter.get_geo_coordinates('NonExistent')

    @patch('srs.api.adapter.get')
    def test_get_aeroplanes_success(self, mock_get, adapter):
        mock_response = Mock()

        def side_effect(url, params, headers=None):
            if 'nominatim' in url:
                mock_response.json.return_value = [{'boundingbox': ['10', '20', '30', '40']}]
            else:
                mock_response.json.return_value = {'states': [['flight1']]}
            return mock_response

        mock_get.side_effect = side_effect

        result = adapter.get_aeroplanes('Russia')

        assert result == {'states': [['flight1']]}
        assert adapter.aeroplanes == {'states': [['flight1']]}

    @patch('srs.api.adapter.get')
    def test_get_aeroplanes_error(self, mock_get, adapter):
        mock_get.side_effect = Exception("API Error")

        with patch('builtins.print') as mock_print:
            result = adapter.get_aeroplanes('Russia')

        assert result is None
        mock_print.assert_called_once_with("Ошибка при получении данных о самолетах: API Error")