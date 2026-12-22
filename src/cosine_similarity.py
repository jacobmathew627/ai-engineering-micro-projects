from collections.abc import Sequence
from math import isfinite, sqrt


def _as_vector(values: Sequence[float], name: str) -> list[float]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence):
        raise TypeError(f"{name} must be a sequence of numbers")

    vector = []
    for value in values:
        if isinstance(value, bool):
            raise TypeError(f"{name} must contain only numeric values")

        try:
            number = float(value)
        except (TypeError, ValueError):
            raise TypeError(f"{name} must contain only numeric values") from None

        if not isfinite(number):
            raise ValueError(f"{name} values must be finite")

        vector.append(number)

    return vector


def cosine_similarity(first: Sequence[float], second: Sequence[float]) -> float:
    """Return cosine similarity for two non-empty numeric vectors."""
    a = _as_vector(first, "first")
    b = _as_vector(second, "second")

    if not a or not b:
        raise ValueError("vectors must not be empty")
    if len(a) != len(b):
        raise ValueError("vectors must have the same number of dimensions")

    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = sqrt(sum(x * x for x in a))
    norm_b = sqrt(sum(y * y for y in b))

    if norm_a == 0 or norm_b == 0:
        raise ValueError("cosine similarity is undefined for a zero vector")

    return dot_product / (norm_a * norm_b)
