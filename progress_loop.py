"""Бібліотека tqdm: індикатор прогресу."""
from tqdm import tqdm


def progress_loop(count: int) -> int:
    """Рахує суму чисел від 0 до count-1 з прогрес-баром."""
    total = 0
    for number in tqdm(range(count), desc="Рахуємо"):
        total += number
    return total
