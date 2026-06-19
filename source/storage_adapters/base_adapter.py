from abc import ABC , abstractmethod
from typing import Dict, Any, Union


class BaseAdapter(ABC):
    @abstractmethod
    def connect_storage(self) -> dict:
        pass

    @abstractmethod
    def create_file(self, file_path: str, file_name:str, content: Union[Dict[str, Any], str], content_type: str) -> dict:
        pass

    @abstractmethod
    def read_file(self, file_path: str, file_name: str) -> dict:
        pass

    @abstractmethod
    def delete_file(self, file_path: str, file_name: str) -> dict:
        pass