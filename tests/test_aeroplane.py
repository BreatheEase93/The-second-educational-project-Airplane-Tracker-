import pytest

from srs.models.aeroplane import Aeroplanes


def test_valid_plane_creation(sample_plane_data):
    """Тест создания самолета с корректными данными"""
    plane = Aeroplanes(
        icao24=sample_plane_data["icao24"],
        callsign=sample_plane_data["callsign"],
        country_of_registration=sample_plane_data["country"],
        time_position=sample_plane_data["time_position"],
        last_contact=sample_plane_data["last_contact"],
        longitude=sample_plane_data["longitude"],
        latitude=sample_plane_data["latitude"],
        baro_altitude=sample_plane_data["baro_altitude"],
        on_ground=sample_plane_data["on_ground"],
        velocity=sample_plane_data["velocity"],
        true_track=sample_plane_data["true_track"],
        vertical_rate=sample_plane_data["vertical_rate"],
        sensors=sample_plane_data["sensors"],
        geo_altitude=sample_plane_data["geo_altitude"],
        squawk=sample_plane_data["squawk"],
        spi=sample_plane_data["spi"],
        position_source=sample_plane_data["position_source"],
    )

    assert plane.icao24 == "4b1812"
    assert plane.velocity == 189.7
    assert plane.baro_altitude == 4267.2


def test_icao24_empty_string(sample_plane_data):
    """Тест валидации - пустой ICAO24"""
    with pytest.raises(ValueError, match="Некорректный ICAO24"):
        sample_plane_data["icao24"] = ""
        Aeroplanes(
            icao24=sample_plane_data["icao24"],
            callsign=sample_plane_data["callsign"],
            country_of_registration=sample_plane_data["country"],
            time_position=sample_plane_data["time_position"],
            last_contact=sample_plane_data["last_contact"],
            longitude=sample_plane_data["longitude"],
            latitude=sample_plane_data["latitude"],
            baro_altitude=sample_plane_data["baro_altitude"],
            on_ground=sample_plane_data["on_ground"],
            velocity=sample_plane_data["velocity"],
            true_track=sample_plane_data["true_track"],
            vertical_rate=sample_plane_data["vertical_rate"],
            sensors=sample_plane_data["sensors"],
            geo_altitude=sample_plane_data["geo_altitude"],
            squawk=sample_plane_data["squawk"],
            spi=sample_plane_data["spi"],
            position_source=sample_plane_data["position_source"],
        )


def test_float_validation_none_to_zero(null_plane):
    """Тест валидации float - None превращается в 0"""
    assert null_plane.baro_altitude == 0
    assert null_plane.velocity == 0


def test_compare_speed(fast_plane, slow_plane):
    """Тест сравнения по скорости"""
    result = fast_plane.compare(slow_plane)
    assert "FAST быстрее чем SLOW на 50.0 м/с" in result


def test_compare_altitude(high_plane, low_plane):
    """Тест сравнения по высоте"""
    result = high_plane.compare(low_plane)
    assert "у HIGH высота больше на 2000.0 м" in result
