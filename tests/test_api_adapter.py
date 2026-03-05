from unittest.mock import Mock, patch

import pytest

from srs.api.adapter import APIAdapter


class TestAPIAdapter:
    """Простой набор тестов для APIAdapter"""

    @pytest.fixture
    def adapter(self):
        """Создаем экземпляр класса для тестов"""
        return APIAdapter()

    @patch('srs.api.adapter.get')
    def test_fetch_data_success(self, mock_get, adapter):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': 'test'}
        mock_get.return_value = mock_response

        result = adapter._fetch_data('http://test.com', {'key': 'value'})

        assert result == {'data': 'test'}
        mock_get.assert_called_once_with(url='http://test.com', params={'key': 'value'}, headers=None)

    @patch('srs.api.adapter.get')
    def test_fetch_data_error_status(self, mock_get, adapter):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        with pytest.raises(Exception, match="API вернул ошибку: HTTP 404"):
            adapter._fetch_data('http://test.com', {})

    @patch.object(APIAdapter, '_fetch_data')
    def test_get_geo_coordinates_success(self, mock_fetch, adapter):
        mock_fetch.return_value = [{'boundingbox': ['55', '56', '37', '38']}]

        result = adapter.get_geo_coordinates('Russia')

        assert result == ['55', '56', '37', '38']
        mock_fetch.assert_called_once()

    @patch.object(APIAdapter, '_fetch_data')
    def test_get_geo_coordinates_not_found(self, mock_fetch, adapter):
        mock_fetch.return_value = []

        with pytest.raises(ValueError, match="Страна 'Mars' не найдена"):
            adapter.get_geo_coordinates('Mars')

    @patch.object(APIAdapter, '_fetch_data')
    def test_get_geo_coordinates_no_boundingbox(self, mock_fetch, adapter):
        mock_fetch.return_value = [{'name': 'Russia'}]

        result = adapter.get_geo_coordinates('Russia')
        assert result is None

    @patch.object(APIAdapter, 'get_geo_coordinates')
    @patch.object(APIAdapter, '_fetch_data')
    def test_get_aeroplanes_success(self, mock_fetch, mock_coords, adapter):
        mock_coords.return_value = ['10', '20', '30', '40']
        mock_fetch.return_value = {'states': [['123', 'flight1'], ['456', 'flight2']]}

        result = adapter.get_aeroplanes('Russia')

        assert result == {'states': [['123', 'flight1'], ['456', 'flight2']]}
        assert adapter._APIAdapter__aeroplanes == result

    @patch.object(APIAdapter, 'get_geo_coordinates')
    @patch.object(APIAdapter, '_fetch_data')
    def test_get_aeroplanes_no_coordinates(self, mock_fetch, mock_coords, adapter):
        mock_coords.return_value = None

        result = adapter.get_aeroplanes('Russia')

        assert result is None
        mock_fetch.assert_not_called()

    @patch.object(APIAdapter, 'get_geo_coordinates')
    @patch.object(APIAdapter, '_fetch_data')
    def test_get_aeroplanes_api_error(self, mock_fetch, mock_coords, adapter):
        mock_coords.return_value = ['10', '20', '30', '40']
        mock_fetch.side_effect = Exception("OpenSky не отвечает")

        result = adapter.get_aeroplanes('Russia')

        assert result is None


def test_api_adapter_initialization():
    adapter = APIAdapter()
    assert adapter._APIAdapter__openstreetmap_url == 'https://nominatim.openstreetmap.org/search'
    assert adapter._APIAdapter__opensky_url == 'https://opensky-network.org/api/states/all'
    assert adapter._APIAdapter__aeroplanes is None


@patch('srs.api.adapter.get')
def test_fetch_data_with_headers(mock_get):
    adapter = APIAdapter()

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {'ok': True}
    mock_get.return_value = mock_response

    headers = {'User-Agent': 'test'}
    result = adapter._fetch_data('http://test.com', {}, headers)

    assert result == {'ok': True}
    mock_get.assert_called_once_with(url='http://test.com', params={}, headers=headers)
