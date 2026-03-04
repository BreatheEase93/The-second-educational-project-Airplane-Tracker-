from srs.utils import compare_aircrafts


class TestCompareAircraft:
    """Тесты для функции сравнения самолетов"""

    def test_speed_comparison_faster(self, fast_plane, slow_plane):
        """Тест сравнения скоростей: первый быстрее второго"""
        result = compare_aircrafts(fast_plane, slow_plane)
        assert result == "FAST быстрее чем SLOW на 50.0 м/с, а высота одинаковая: 1000.0 м"

    def test_speed_comparison_slower(self, slow_plane, fast_plane):
        """Тест сравнения скоростей: первый медленнее второго"""
        result = compare_aircrafts(slow_plane, fast_plane)
        assert result == "FAST быстрее чем SLOW на 50.0 м/с, а высота одинаковая: 1000.0 м"

    def test_altitude_comparison_higher(self, high_plane, low_plane):
        """Тест сравнения высот: первый выше второго"""
        result = compare_aircrafts(high_plane, low_plane)
        assert result == "Скорости равны: 200.0 м/с, а у HIGH высота больше на 2000.0 м"

    def test_altitude_comparison_lower(self, low_plane, high_plane):
        """Тест сравнения высот: первый ниже второго"""
        result = compare_aircrafts(low_plane, high_plane)
        assert result == "Скорости равны: 200.0 м/с, а у LOW высота меньше на 2000.0 м"

    def test_equal_speed_and_altitude(self, fast_plane):
        """Тест сравнения одинаковых самолетов"""
        result = compare_aircrafts(fast_plane, fast_plane)
        assert result == "Скорости равны: 200.0 м/с, а высота одинаковая: 1000.0 м"
