"""Encode a string into Morse code."""

import sys

MORSE_CODE = {
    " ": "/ ",
    "A": ".- ",
    "B": "-... ",
    "C": "-.-. ",
    "D": "-.. ",
    "E": ". ",
    "F": "..-. ",
    "G": "--. ",
    "H": ".... ",
    "I": ".. ",
    "J": ".--- ",
    "K": "-.- ",
    "L": ".-.. ",
    "M": "-- ",
    "N": "-. ",
    "O": "--- ",
    "P": ".--. ",
    "Q": "--.- ",
    "R": ".-. ",
    "S": "... ",
    "T": "- ",
    "U": "..- ",
    "V": "...- ",
    "W": ".-- ",
    "X": "-..- ",
    "Y": "-.-- ",
    "Z": "--.. ",
    "0": "----- ",
    "1": ".---- ",
    "2": "..--- ",
    "3": "...-- ",
    "4": "....- ",
    "5": "..... ",
    "6": "-.... ",
    "7": "--... ",
    "8": "---.. ",
    "9": "----. ",
}


def main() -> None:
    """Read one argument and print its Morse code translation."""
    try:
        args = sys.argv[1:]
        if len(args) != 1:
            raise AssertionError

        text = args[0].upper()
        if any(char not in MORSE_CODE for char in text):
            raise AssertionError

        encoded = "".join(MORSE_CODE[char] for char in text).rstrip()
        print(encoded)
    except Exception:
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
