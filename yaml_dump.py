"""Бібліотека PyYAML: перетворення словника у YAML."""
import yaml


def yaml_dump(data: dict) -> str:
    """Повертає YAML-рядок для переданого словника."""
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False)
