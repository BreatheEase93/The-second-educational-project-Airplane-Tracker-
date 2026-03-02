
def test_add_plane(handler, sample_plane):
    """Тест добавления самолета"""
    result = handler.add([sample_plane])
    assert result is True

    data = handler._load_data()
    assert len(data) == 1
    assert data[0]["icao24"] == "4b1812"


def test_get_all(handler, sample_plane):
    """Тест получения всех данных"""
    handler.add([sample_plane])

    result = handler.get()
    assert len(result) == 1


def test_get_with_criteria(handler, sample_plane):
    """Тест получения по критериям"""
    handler.add([sample_plane])

    result = handler.get({"icao24": "4b1812"})
    assert len(result) == 1

    result = handler.get({"icao24": "wrong"})
    assert len(result) == 0


def test_delete_all(handler, sample_plane):
    """Тест удаления всех данных"""
    handler.add([sample_plane])
    assert len(handler.get()) == 1

    deleted = handler.delete()
    assert deleted == 1
    assert len(handler.get()) == 0


def test_delete_with_criteria(handler, sample_plane):
    """Тест удаления по критериям"""
    handler.add([sample_plane])

    deleted = handler.delete({"icao24": "4b1812"})
    assert deleted == 1
    assert len(handler.get()) == 0

    # Добавляем снова
    handler.add([sample_plane])
    deleted = handler.delete({"icao24": "wrong"})
    assert deleted == 0
    assert len(handler.get()) == 1


def test_load_data_file_not_exists(handler):
    """Тест загрузки из несуществующего файла"""
    data = handler._load_data()
    assert data == []