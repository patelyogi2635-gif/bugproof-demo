import pytest
from seeded.chunks import chunk

def test_chunk_includes_final_partial():
    result = chunk([1, 2, 3, 4, 5], 2)
    assert result == [[1, 2], [3, 4], [5]], f"BUGPROOF_ACTUAL={result!r}"
