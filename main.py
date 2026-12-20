"""First-to-Pass Even-Square Sum.

Reads the single test file the grader places in /input (<id>.in) and writes
the sum of the squares of the even integers to /output/<id>.out as one
decimal line. Odd integers are ignored; zero contributes nothing.

Parity is decided from the final decimal digit before any parsing, so an
odd integer of up to 1,000 digits is skipped without ever converting it.
Even integers are parsed with Python's exact big integers, so squares and
the running sum stay exact at any size the brief allows (the answer has
at most 2,006 digits, inside the default int-to-text limit).
"""

import os
import sys

# Final bytes '0', '2', '4', '6', '8' mark an even integer.
_EVEN_LAST = frozenset((48, 50, 52, 54, 56))


def solve(data: bytes) -> int:
    total = 0
    even_last = _EVEN_LAST
    for token in data.split():
        if token[-1] in even_last:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    names = []
    if os.path.isdir("/input"):
        names = [n for n in sorted(os.listdir("/input")) if n.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        answer = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join("/output", out_name), "w") as fh:
            fh.write(str(answer) + "\n")
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
