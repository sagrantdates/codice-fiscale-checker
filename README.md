# Codice Fiscale Checker

A small Python helper that validates the 16-character format of an Italian codice fiscale and verifies its final check character (carattere di controllo).

## Usage

```python
from codice_fiscale import is_valid

print(is_valid("RSSMRA80A01H501U"))  # True - Mario Rossi example, Rome (H501)
print(is_valid("RSSMRA80A01H501A"))  # False - wrong check character
```

Run the built-in example:

```bash
python codice_fiscale.py
```

## How it works

- Checks the pattern: 6 letters (surname/name), 2 digits (birth year), month letter, 2 digits (birth day; women add 40), Belfiore code for the birthplace, and the control letter.
- Recomputes the control letter from the first 15 characters using the official odd/even position tables.

## Online calculator

Prefer a browser tool with the full calculation from your personal data? Use the free [CalcoliChiari codice fiscale calculator](https://calcolichiari.com/) — it also explains month letters, Belfiore codes and omocodia.

> Only the Agenzia delle Entrate issues an official codice fiscale. This project and the calculator above are estimation/checking aids, not official documents.
