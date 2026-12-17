"""Бібліотека emoji: заміна кодів на емодзі."""
import emoji


def emoji_text(text: str) -> str:
    """Перетворює коди типу :thumbs_up: на емодзі."""
    return emoji.emojize(text, language="alias")
