import yaml
import pytest
from dataclasses import dataclass, field
from pyeasyconfig.BaseConfig import BaseConfig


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


@pytest.fixture
def sample_yaml(tmp_path):
    config_data = {
        'mydb': {
            'user': 'db_user',
            'password': 'db_pass',
            'host': 'localhost',
        },
        'myservice': {
            'user': 'svc_user',
            'password': 'svc_pass',
            'endpoint': 'http://localhost:8000',
            'topics': ['topic1', 'topic2'],
        }
    }
    file_path = tmp_path / 'config.yaml'
    with open(file_path, 'w') as f:
        yaml.dump(config_data, f)
    return str(file_path), config_data


def test_from_yaml(sample_yaml):
    file_path, config_data = sample_yaml
    config = Configuration.from_yaml(file_path)
    assert config.mydb.user == config_data['mydb']['user']
    assert config.mydb.host == config_data['mydb']['host']
    assert config.myservice.user == config_data['myservice']['user']
    assert config.myservice.topics == config_data['myservice']['topics']


def test_override_from_env(monkeypatch, sample_yaml):
    file_path, config_data = sample_yaml
    config = Configuration.from_yaml(file_path)
    monkeypatch.setenv('MYDATABASE_USER', 'env_db_user')
    monkeypatch.setenv('MYSERVICE_ENDPOINT', 'env_endpoint')
    config.override_from_env()
    assert config.mydb.user == 'env_db_user'
    assert config.myservice.endpoint == 'env_endpoint'


def test_env_mapping(monkeypatch, sample_yaml):
    file_path, config_data = sample_yaml
    config = Configuration.from_yaml(file_path)
    monkeypatch.setenv('CUSTOM_DB_USER', 'custom_user')
    config.override_from_env({'mydb.user': 'CUSTOM_DB_USER'})
    assert config.mydb.user == 'db_user'


def test_singleton():
    config1 = Configuration.from_yaml('examples/configuration.yaml')
    config2 = Configuration.get_singleton()
    assert config1 is config2
