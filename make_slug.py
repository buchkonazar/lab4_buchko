"""Бібліотека python-slugify: створення slug з тексту."""
from slugify import slugify


def make_slug(text: str) -> str:
    """Перетворює заголовок на slug для URL."""
    return slugify(text)
