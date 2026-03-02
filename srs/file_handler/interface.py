from abc import ABC, abstractmethod
from typing import Dict, Optional, List, Any


class FileInterface(ABC):

    @abstractmethod
    def add(self, aeroplanes: list) -> bool:
        """Добавление информации о самолетах в файл."""
        pass

    @abstractmethod
    def get(self, criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Получение данных из файла по указанным критериям."""
        pass

    @abstractmethod
    def delete(self, criteria: Optional[Dict[str, Any]] = None) -> int:
        """Удаление информации о самолетах из файла."""
        pass


