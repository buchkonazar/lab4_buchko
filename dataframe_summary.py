"""Бібліотека pandas: зведена статистика таблиці."""
import pandas as pd


def dataframe_summary(data: dict) -> pd.DataFrame:
    """Створює DataFrame зі словника та повертає describe()."""
    frame = pd.DataFrame(data)
    return frame.describe()
