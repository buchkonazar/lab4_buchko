"""Вбудована бібліотека datetime: поточна дата."""
from datetime import datetime


def current_date() -> str:
    """Повертає поточну дату й час у форматі рядка."""
    return datetime.now().strftime("%d.%m.%Y %H:%M")
