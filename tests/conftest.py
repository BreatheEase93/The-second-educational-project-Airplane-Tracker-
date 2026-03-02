import pytest

from srs.file_handler.file_json import JSONFileHandler
from srs.models.aeroplane import Aeroplanes


@pytest.fixture
def sample_plane_data():
    """Фикстура с базовыми данными самолета"""
    return {
        "icao24": "4b1812",
        "callsign": "SWR438A",
        "country": "Switzerland",
        "time_position": 1766166618,
        "last_contact": 1766166618,
        "longitude": -0.0168,
        "latitude": 51.0888,
        "baro_altitude": 4267.2,
        "on_ground": False,
        "velocity": 189.7,
        "true_track": 129.39,
        "vertical_rate": 14.63,
        "sensors": None,
        "geo_altitude": 4282.44,
        "squawk": "2061",
        "spi": False,
        "position_source": 0
    }

@pytest.fixture
def fast_plane():
    """Фикстура быстрого самолета"""
    return Aeroplanes(
        icao24="4b1812",
        callsign="FAST",
        country_of_registration="Test",
        time_position=1766166618,
        last_contact=1766166618,
        longitude=0,
        latitude=0,
        baro_altitude=1000,
        on_ground=False,
        velocity=200,
        true_track=0,
        vertical_rate=0,
        sensors=None,
        geo_altitude=0,
        squawk=None,
        spi=False,
        position_source=0
    )

@pytest.fixture
def slow_plane():
    """Фикстура медленного самолета"""
    return Aeroplanes(
        icao24="4c2b13",
        callsign="SLOW",
        country_of_registration="Test",
        time_position=1766166618,
        last_contact=1766166618,
        longitude=0,
        latitude=0,
        baro_altitude=1000,
        on_ground=False,
        velocity=150,
        true_track=0,
        vertical_rate=0,
        sensors=None,
        geo_altitude=0,
        squawk=None,
        spi=False,
        position_source=0
    )

@pytest.fixture
def high_plane():
    """Фикстура высокого самолета"""
    return Aeroplanes(
        icao24="4b1812",
        callsign="HIGH",
        country_of_registration="Test",
        time_position=1766166618,
        last_contact=1766166618,
        longitude=0,
        latitude=0,
        baro_altitude=5000,
        on_ground=False,
        velocity=200,
        true_track=0,
        vertical_rate=0,
        sensors=None,
        geo_altitude=0,
        squawk=None,
        spi=False,
        position_source=0
    )

@pytest.fixture
def low_plane():
    """Фикстура низкого самолета"""
    return Aeroplanes(
        icao24="4c2b13",
        callsign="LOW",
        country_of_registration="Test",
        time_position=1766166618,
        last_contact=1766166618,
        longitude=0,
        latitude=0,
        baro_altitude=3000,
        on_ground=False,
        velocity=200,
        true_track=0,
        vertical_rate=0,
        sensors=None,
        geo_altitude=0,
        squawk=None,
        spi=False,
        position_source=0
    )

@pytest.fixture
def null_plane():
    """Фикстура самолета с null значениями"""
    return Aeroplanes(
        icao24="4d3c14",
        callsign=None,
        country_of_registration="Test",
        time_position=1766166618,
        last_contact=1766166618,
        longitude=None,
        latitude=None,
        baro_altitude=None,
        on_ground=False,
        velocity=None,
        true_track=None,
        vertical_rate=None,
        sensors=None,
        geo_altitude=None,
        squawk=None,
        spi=False,
        position_source=0
    )

@pytest.fixture
def handler(tmp_path):
    """Фикстура обработчика с временным файлом"""
    filename = tmp_path / "test_aeroplanes.json"
    return JSONFileHandler(str(filename))


@pytest.fixture
def sample_plane():
    """Фикстура тестового самолета"""

    class MockPlane:
        def __init__(self):
            self.icao24 = "4b1812"
            self.callsign = "SWR438A"
            self.country = "Switzerland"

        def to_json(self):
            return {
                "icao24": self.icao24,
                "callsign": self.callsign,
                "country": self.country
            }

    return MockPlane()