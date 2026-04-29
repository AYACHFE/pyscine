"""Count character types in a text string."""

import sys


def is_punctuation(char: str) -> bool:
    """Check if a character is a punctuation mark."""
    return char in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"


def count_characters(text: str) -> dict[str, int]:
    """Return the number of upper, lower, punctuation, spaces, and digits."""
    return {
        "upper": sum(char.isupper() for char in text),
        "lower": sum(char.islower() for char in text),
        "punctuation": sum(is_punctuation(char) for char in text),
        "spaces": sum(char.isspace() for char in text),
        "digits": sum(char.isdigit() for char in text),
    }


def print_statistics(text: str) -> None:
    """Print the statistics for the provided text."""
    counts = count_characters(text)
    print(f"The text contains {len(text)} characters:")
    print(f"{counts['upper']} upper letters")
    print(f"{counts['lower']} lower letters")
    print(f"{counts['punctuation']} punctuation marks")
    print(f"{counts['spaces']} spaces")
    print(f"{counts['digits']} digits")


def main() -> None:
    """Run the text counting program and handle argument errors."""
    args = sys.argv[1:]

    try:
        if len(args) > 1:
            print("AssertionError: more than one argument is provided")
            return
        if len(args) == 1:
            print_statistics(args[0])
            return

        text = input("What is the text to count?\n")
        text += "\n"
        print_statistics(text)
    except Exception:
        print("AssertionError")


if __name__ == "__main__":
    main()
