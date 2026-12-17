"""Бібліотека requests: HTTP-запит."""
from typing import Optional

import requests


def fetch_status(url: str) -> Optional[int]:
    """Повертає HTTP-статус сторінки або None, якщо запит не вдався."""
    try:
        response = requests.get(url, timeout=5)
    except requests.RequestException:
        return None
    return response.status_code
