"""Вбудована бібліотека random: випадкові числа."""
import random


def random_numbers(count: int = 6, limit: int = 49) -> list:
    """Повертає count унікальних чисел від 1 до limit."""
    return sorted(random.sample(range(1, limit + 1), count))
