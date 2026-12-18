import pytest

from python_basics.ring_buffer import RingBuffer


def test_keeps_most_recent_items() -> None:
    buffer = RingBuffer[int](3)
    for number in range(5):
        buffer.append(number)
    assert list(buffer) == [2, 3, 4]
    assert len(buffer) == 3


def test_empty_buffer() -> None:
    buffer = RingBuffer[str](2)
    assert list(buffer) == []
    assert len(buffer) == 0


@pytest.mark.parametrize("capacity", [0, -1])
def test_rejects_invalid_capacity(capacity: int) -> None:
    with pytest.raises(ValueError, match="capacity must be positive"):
        RingBuffer[int](capacity)
