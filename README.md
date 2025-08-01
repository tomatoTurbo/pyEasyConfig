![PYTHON](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

![CI](https://github.com/tomatoTurbo/pyEasyConfig/actions/workflows/python-ci.yml/badge.svg)
![GitHub License](https://img.shields.io/github/license/tomatoTurbo/pyEasyConfig)
![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/tomatoTurbo/pyEasyConfig/python-ci.yml)
![GitHub Release](https://img.shields.io/github/v/release/tomatoTurbo/pyEasyConfig)


# PyEasyConfig

PyEasyConfig provides a flexible `BaseConfig` class for creating structured, easily manageable configurations in Python applications. This project aims to address the lack of a standard approach for configuration management, especially in containerized workloads where mixing environment variables and configuration files is common.

## Configuration Sources

- YAML configuration file
- Environment variables
- Combination: Environment variables override values from the YAML file if both are provided

## Installation 

- Install directly from Github with Poetry

- main branch: `poetry add git+https://github.com/tomatoTurbo/pyEasyConfig.git`

- tag: `poetry add git+https://github.com/tomatoTurbo/pyEasyConfig.git@v1.0.0`

## Examples

See the `examples` folder for usage demonstrations.

- It easy as:

`config.yaml:`
```yaml
host: asdadsda
port: 1334
```

```python
from pyeasyconfig.BaseConfig import BaseConfig
from dataclasses import dataclass


@dataclass
class Config(BaseConfig):
    host: str = "test"
    port: int = 1

if __name__ == "__main__":
    config = Config.from_yaml("config.yaml")
    print(config)
```