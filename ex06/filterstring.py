"""Recode filter and print words longer than a given length."""

import sys
from ft_filter import ft_filter


def is_longer_than_length(word, length):
    """Return True if the word is longer than the given length."""
    return len(word) > length


def main() -> None:
    """Parse arguments and print words longer than the given length."""
    try:
        args = sys.argv[1:]
        if len(args) != 2:
            raise AssertionError

        text, number = args
        length = int(number)
        words = text.split(" ")
        result = [word for word in ft_filter(
            lambda word: is_longer_than_length(word, length),
            words,
        )]
        print(result)
    except Exception:
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
