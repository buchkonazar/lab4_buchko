"""Вбудована бібліотека math: площа круга."""
import math


def circle_area(radius: float) -> float:
    """Повертає площу круга із заданим радіусом."""
    return round(math.pi * radius ** 2, 2)
