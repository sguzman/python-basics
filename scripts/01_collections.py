"""Explore counting, sorting, and comprehensions."""

from collections import Counter


def main() -> None:
    words = "python makes small experiments easy and python is fun".split()
    counts = Counter(words)
    print("Word counts:", counts.most_common())
    print("Long words:", sorted(word for word in counts if len(word) > 4))


if __name__ == "__main__":
    main()
