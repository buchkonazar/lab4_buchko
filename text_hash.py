"""Вбудована бібліотека hashlib: SHA-256 хеш тексту."""
import hashlib


def text_hash(text: str) -> str:
    """Повертає SHA-256 хеш рядка."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
