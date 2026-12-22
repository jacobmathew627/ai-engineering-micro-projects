import pytest

from text_chunker import chunk_text


def test_splits_text_into_fixed_size_chunks():
    assert chunk_text("one two three four five six", 3) == [
        "one two three",
        "four five six",
    ]


def test_preserves_context_with_word_overlap():
    assert chunk_text("one two three four five", 3, overlap=1) == [
        "one two three",
        "three four five",
    ]


def test_normalizes_whitespace():
    assert chunk_text("  one  two\nthree\tfour  ", 2) == [
        "one two",
        "three four",
    ]


def test_returns_empty_list_for_blank_text():
    assert chunk_text("   \n ", 3) == []


@pytest.mark.parametrize("chunk_size", [0, -1])
def test_rejects_non_positive_chunk_size(chunk_size):
    with pytest.raises(ValueError, match="chunk_size must be greater than zero"):
        chunk_text("some words", chunk_size)


def test_overlap_must_be_smaller_than_chunk_size():
    with pytest.raises(ValueError, match="overlap must be smaller"):
        chunk_text("some words", 2, overlap=2)


def test_rejects_non_string_input():
    with pytest.raises(TypeError, match="text must be a string"):
        chunk_text(123, 2)
