"""Бібліотека numpy: статистика випадкової матриці."""
import numpy as np


def matrix_stats(size: int = 3) -> dict:
    """Генерує матрицю size x size та повертає детермінант і середнє."""
    rng = np.random.default_rng(42)
    matrix = rng.integers(1, 10, size=(size, size))
    return {
        "matrix": matrix.tolist(),
        "determinant": round(float(np.linalg.det(matrix)), 2),
        "mean": round(float(matrix.mean()), 2),
    }
