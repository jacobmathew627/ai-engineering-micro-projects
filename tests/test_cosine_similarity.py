import math

import pytest

from cosine_similarity import cosine_similarity


def test_identical_vectors_have_similarity_one():
    assert cosine_similarity([1, 2, 3], [1, 2, 3]) == pytest.approx(1.0)


def test_orthogonal_vectors_have_similarity_zero():
    assert cosine_similarity([1, 0], [0, 1]) == pytest.approx(0.0)


def test_opposite_vectors_have_similarity_negative_one():
    assert cosine_similarity([1, 0], [-1, 0]) == pytest.approx(-1.0)


def test_accepts_tuple_inputs():
    assert cosine_similarity((2, 0), (4, 0)) == pytest.approx(1.0)


def test_rejects_vectors_with_different_dimensions():
    with pytest.raises(ValueError, match="same number of dimensions"):
        cosine_similarity([1, 2], [1])


@pytest.mark.parametrize("first,second", [([0, 0], [1, 2]), ([1], [0])])
def test_rejects_zero_vectors(first, second):
    with pytest.raises(ValueError, match="zero vector"):
        cosine_similarity(first, second)


def test_rejects_non_finite_values():
    with pytest.raises(ValueError, match="finite"):
        cosine_similarity([1, math.inf], [1, 2])


def test_rejects_non_numeric_values():
    with pytest.raises(TypeError, match="numeric"):
        cosine_similarity([1, "two"], [1, 2])
