"""Бібліотека colorama: кольоровий текст у консолі."""
from colorama import Fore, Style, init


def colored_message(text: str) -> str:
    """Повертає текст, обгорнутий у зелений колір."""
    init()
    return f"{Fore.GREEN}{text}{Style.RESET_ALL}"
