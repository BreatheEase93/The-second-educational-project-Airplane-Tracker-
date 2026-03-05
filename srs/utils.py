from srs.models.aeroplane import Aeroplanes


def compare_aircrafts(aircraft1: Aeroplanes, aircraft2: Aeroplanes) -> str:
    """Сравнивает два самолета по скорости и высоте."""
    name1 = aircraft1.callsign or aircraft1.icao24
    name2 = aircraft2.callsign or aircraft2.icao24

    speed_diff = aircraft1.velocity - aircraft2.velocity
    if speed_diff > 0:
        speed_result = f"{name1} быстрее чем {name2} на {speed_diff:.1f} м/с"
    elif speed_diff < 0:
        speed_result = f"{name2} быстрее чем {name1} на {abs(speed_diff):.1f} м/с"
    else:
        speed_result = f"Скорости равны: {aircraft1.velocity:.1f} м/с"

    alt_diff = aircraft1.baro_altitude - aircraft2.baro_altitude
    if alt_diff > 0:
        alt_result = f"у {name1} высота больше на {alt_diff:.1f} м"
    elif alt_diff < 0:
        alt_result = f"у {name1} высота меньше на {abs(alt_diff):.1f} м"
    else:
        alt_result = f"высота одинаковая: {aircraft1.baro_altitude:.1f} м"

    return f"{speed_result}, а {alt_result}"
