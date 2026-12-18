"""Try the fixed-capacity buffer."""

from python_basics.ring_buffer import RingBuffer


def main() -> None:
    buffer = RingBuffer[int](3)
    for number in range(5):
        buffer.append(number)
        print(list(buffer))


if __name__ == "__main__":
    main()
