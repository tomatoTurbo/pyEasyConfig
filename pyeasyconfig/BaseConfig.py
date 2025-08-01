import yaml
import os
from dataclasses import dataclass
from typing import Type, TypeVar, Dict
from logging import getLogger

logger = getLogger(__name__)

T = TypeVar("T", bound="BaseConfig")


@dataclass
class BaseConfig:
    """
    Base configuration class with optional singleton behavior and YAML deserialization.
    Attributes:
        __singleton__ (bool): If set to True in a subclass, enforces singleton pattern for that class.
        _singleton_instance (BaseConfig or None): Stores the singleton instance if singleton is enabled.
    Methods:
        __new__(cls, *args, **kwargs):
            Controls instance creation. If singleton is enabled, returns the same instance for the class.
        from_yaml(cls, file_path):
            Class method to instantiate a configuration object from a YAML file.
            Handles nested configuration fields by instantiating them as their respective classes if they inherit from BaseConfig.
    """
    # To enable singleton, set __singleton__ = True in your config class
    __singleton__ = True
    _singleton_instance = None

    def __new__(cls, *args, **kwargs):
        # Only enforce singleton if __singleton__ is True
        if getattr(cls, "__singleton__", False):
            if cls._singleton_instance is None:
                cls._singleton_instance = super().__new__(cls)
            return cls._singleton_instance
        return super().__new__(cls)

    @classmethod
    def from_yaml(cls: Type[T], file_path: str) -> T:
        with open(file_path, 'r') as stream:
            try:
                data = yaml.safe_load(stream)
                # Ensure nested configurations are instantiated as their respective classes
                for field_name, field_type in cls.__annotations__.items():
                    if isinstance(data.get(field_name), dict) and issubclass(field_type, BaseConfig):
                        data[field_name] = field_type(**data[field_name])
                instance = cls(**data)
                return instance
            except yaml.YAMLError as exc:
                logger.error(f"Error reading configuration file: {exc}")
                raise ValueError("Failed to read configuration")

    @classmethod
    def get_singleton(cls: Type[T]) -> T:
        if cls.__singleton__:
            if cls._singleton_instance is None:
                cls._singleton_instance = cls()
            return cls._singleton_instance
        else:
            raise RuntimeError("Class was not initialized!")

    def override_from_env(self, env_mapping: Dict[str, str] | None = None) -> None:
        # Override based on provided mapping
        if env_mapping:
            for attr, env_var in env_mapping.items():
                if env_var in os.environ:
                    setattr(self, attr, os.environ[env_var])

        # Default override based on class and field names
        for field_name, field_type in self.__dataclass_fields__.items():
            env_var = f"{self.__class__.__name__.upper()}_{field_name.upper()}"
            if env_var in os.environ:
                setattr(self, field_name, os.environ[env_var])

            # Handle nested configurations
            if isinstance(getattr(self, field_name, None), BaseConfig):
                nested_config = getattr(self, field_name)
                nested_config.override_from_env()
