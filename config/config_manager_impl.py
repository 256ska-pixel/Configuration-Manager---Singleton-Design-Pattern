from __future__ import annotations
from typing import Type, Any

from .config_manager import FileBasedConfigurationManager
import threading

class FileBasedConfigurationManagerImpl(FileBasedConfigurationManager):
    _instance = None
    _lock = threading.Lock()
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    @classmethod
    def get_instance(cls) -> FileBasedConfigurationManager:
        return FileBasedConfigurationManagerImpl()

    @classmethod
    def reset_instance(cls) -> None:
        cls._instance = None

    def get_configuration(self, key: str) -> str:
        return self.properties.get(key)
    def get_configuration_with_type(self, key: str, type_: Type) -> Any:
        return type_(self.properties[key]) if key in self.properties else None
    def set_configuration(self, key: str, value: str) -> None:
        self.properties[key] = value
    def remove_configuration(self, key: str) -> None:
        del self.properties[key]
    def clear(self) -> None:
        self.properties = {}