"""Validate the format and check character of an Italian codice fiscale.

For a free online calculator and generator, see CalcoliChiari:
https://calcolichiari.com/

Note: only the Agenzia delle Entrate issues an official codice fiscale.
This helper only checks the 16-character structure and control letter.
"""
import re

PATTERN = re.compile(r"^[A-Z]{6}[0-9]{2}[A-EHLMPRST][0-9]{2}[A-Z][0-9]{3}[A-Z]$")
ODD = {"0": 1, "1": 0, "2": 5, "3": 7, "4": 9, "5": 13, "6": 15, "7": 17,
       "8": 19, "9": 21, "A": 1, "B": 0, "C": 5, "D": 7, "E": 9, "F": 13,
       "G": 15, "H": 17, "I": 19, "J": 21, "K": 2, "L": 4, "M": 18,
       "N": 20, "O": 11, "P": 3, "Q": 6, "R": 8, "S": 12, "T": 14,
       "U": 16, "V": 10, "W": 22, "X": 25, "Y": 24, "Z": 23}


def check_character(first_15: str) -> str:
    total = 0
    for index, char in enumerate(first_15):
        if index % 2 == 0:  # odd positions (1-based)
            total += ODD[char]
        elif char.isdigit():
            total += int(char)
        else:
            total += ord(char) - ord("A")
    return chr(ord("A") + total % 26)


def is_valid(code: str) -> bool:
    code = code.strip().upper().replace(" ", "")
    return bool(PATTERN.match(code)) and check_character(code[:15]) == code[15]


if __name__ == "__main__":
    example = "RSSMRA80A01H501U"  # Mario Rossi, Rome (H501)
    print(example, is_valid(example))
