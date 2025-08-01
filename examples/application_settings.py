from pyeasyconfig.BaseConfig import BaseConfig
from dataclasses import dataclass, field

@dataclass
class MyDatabase(BaseConfig):
    user: str
    password: str
    host: str


@dataclass
class MyService(BaseConfig):
    user: str
    password: str
    endpoint: str
    topics: list[str] = field(default_factory=list)


@dataclass
class Configuration(BaseConfig):
    mydb: MyDatabase
    myservice: MyService


if __name__ == "__main__":
    # Load configuration from YAML
    config = Configuration.from_yaml("examples/configuration.yaml")
    config = Configuration.get_singleton()
    # Override specific fields from environment variables
    config.override_from_env()

    # Access fields dynamically
    print(config.mydb.host)
    print(config.myservice.topics)
