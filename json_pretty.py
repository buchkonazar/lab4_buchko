"""Вбудована бібліотека json: форматований JSON."""
import json


def json_pretty(data: dict) -> str:
    """Повертає словник як гарно відформатований JSON."""
    return json.dumps(data, indent=2, ensure_ascii=False)
