class Aeroplanes:
    __slots__ = (
        'icao24',
        'callsign',
        'country_of_registration',
        'time_position',
        'last_contact',
        'longitude',
        'latitude',
        'baro_altitude',
        'on_ground',
        'velocity',
        'true_track',
        'vertical_rate',
        'sensors',
        'geo_altitude',
        'squawk',
        'spi',
        'position_source',
    )

    def __init__(
        self,
        icao24,
        callsign,
        country_of_registration,
        time_position,
        last_contact,
        longitude,
        latitude,
        baro_altitude,
        on_ground,
        velocity,
        true_track,
        vertical_rate,
        sensors,
        geo_altitude,
        squawk,
        spi,
        position_source,
    ):
        self.icao24 = self._validate_icao24(icao24)
        self.callsign = callsign
        self.country_of_registration = country_of_registration
        self.time_position = time_position
        self.last_contact = last_contact
        self.longitude = longitude
        self.latitude = latitude
        self.baro_altitude = self._validate_float(baro_altitude)
        self.on_ground = on_ground
        self.velocity = self._validate_float(velocity)
        self.true_track = true_track
        self.vertical_rate = vertical_rate
        self.sensors = sensors
        self.geo_altitude = geo_altitude
        self.squawk = squawk
        self.spi = spi
        self.position_source = position_source

    def _validate_icao24(self, icao24: str) -> str:
        if not icao24 or not isinstance(icao24, str):
            raise ValueError("Некорректный ICAO24")
        return icao24.strip()

    def _validate_float(self, value: float) -> float:
        return float(value) if value is not None else 0

    def compare(self, other):
        name1 = self.callsign or self.icao24
        name2 = other.callsign or other.icao24

        speed_diff = self.velocity - other.velocity
        if speed_diff > 0:
            speed_result = f"{name1} быстрее чем {name2} на {speed_diff:.1f} м/с"
        elif speed_diff < 0:
            speed_result = f"{name2} быстрее чем {name1} на {abs(speed_diff):.1f} м/с"
        else:
            speed_result = f"Скорости равны: {self.velocity:.1f} м/с"

        alt_diff = self.baro_altitude - other.baro_altitude
        if alt_diff > 0:
            alt_result = f"у {name1} высота больше на {alt_diff:.1f} м"
        elif alt_diff < 0:
            alt_result = f"у {name1} высота меньше на {abs(alt_diff):.1f} м"
        else:
            alt_result = f"высота одинаковая: {self.baro_altitude:.1f} м"

        return f"{speed_result}, а {alt_result}"
