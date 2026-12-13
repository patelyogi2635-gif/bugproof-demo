import pytest
from seeded.chunks import chunk

def test_chunk_includes_last_partial():
    actual = chunk([1, 2, 3, 4, 5], 2)
    assert actual == [[1, 2], [3, 4], [5]], f"BUGPROOF_ACTUAL={actual!r}"
