"""Fastest run-length decoder.

Reads the single test file in /input and writes the decoded line to the
matching file in /output. Input pairs are a lowercase letter followed by a
positive decimal count, e.g. a3b2c1 decodes to aaabbc.

Method: two C-level bytes.translate passes split the line into the letters
(digits deleted) and the counts (letters turned into spaces, then split).
Each distinct (letter, count) run is built once and cached in a per-letter
dict, so the common small counts are dict lookups instead of int parsing
and multiplication. No regular expressions: importing re costs more CPU
than the whole decode on large tests.
"""

import os


def main():
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read()
    letters = data.translate(None, b"0123456789\n")
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
    ).split()
    # Indexed directly by the letter's byte value (97..122).
    caches = [0] * 97 + [{} for _ in range(26)]
    single = [0] * 97 + [
        b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j",
        b"k", b"l", b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t",
        b"u", b"v", b"w", b"x", b"y", b"z",
    ]
    parts = [
        caches[l].get(c) or caches[l].setdefault(c, single[l] * int(c))
        for l, c in zip(letters, counts)
    ]
    parts.append(b"\n")
    open("/output/" + name[:-2] + "out", "wb").write(b"".join(parts))


main()
