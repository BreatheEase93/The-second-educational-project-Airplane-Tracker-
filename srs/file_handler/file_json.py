import json
import os
from typing import Any, Dict, List, Optional

from srs.file_handler.interface import FileInterface


class JSONFileHandler(FileInterface):
    """Реализация FileInterface для работы с JSON файлами"""

    def __init__(self, filename: str = "aeroplanes.json"):
        self.__filename = filename

    def _load_data(self) -> List[Dict]:
        """Загрузка данных из файла"""
        if not os.path.exists(self.__filename):
            return []
        try:
            with open(self.__filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []

    def _save_data(self, data: List[Dict]) -> bool:
        """Сохранение данных в файл"""
        try:
            with open(self.__filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except:
            return False

    def add(self, aeroplanes: list) -> bool:
        """Добавление самолетов в файл"""
        data = self._load_data()

        for plane in aeroplanes:
            if not any(p.get('icao24') == plane.icao24 for p in data):
                if hasattr(plane, 'to_json'):
                    data.append(plane.to_json())
                else:
                    data.append(vars(plane))

        return self._save_data(data)

    def get(self, criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Получение данных с фильтрацией по критериям"""
        data = self._load_data()

        if not criteria:
            return data

        result = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if key not in item or item[key] != value:
                    match = False
                    break
            if match:
                result.append(item)

        return result

    def delete(self, criteria: Optional[Dict[str, Any]] = None) -> int:
        """Удаление данных по критериям"""
        data = self._load_data()

        if not criteria:
            count = len(data)
            self._save_data([])
            return count

        new_data = []
        deleted_count = 0

        for item in data:
            match = True
            for key, value in criteria.items():
                if key in item and item[key] == value:
                    match = match and True
                else:
                    match = False
                    break

            if match:
                deleted_count += 1
            else:
                new_data.append(item)

        self._save_data(new_data)
        return deleted_count
