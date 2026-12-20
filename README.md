# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Reads the single test file in `/input/<id>.in` — one line of space-separated
integers — and writes the sum of the squares of the even integers to
`/output/<id>.out` as a single decimal line. Odd integers are ignored.

Parity is decided from the final decimal digit before parsing, so odd
integers of up to 1,000 digits are skipped without conversion; even
integers use Python's exact big integers, keeping every square and the
total exact. Worst case (500,000 integers / 5 MB) runs in about 0.1 s
locally against the 5 s limit.

Run: `python3 main.py`
