#!/usr/bin/env python3
"""One line of Python that surprises and does something genuinely useful:
every prime number below 100, found by a single list comprehension that
tests each candidate against divisors up to its own square root.

Gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters, one line.
The entry line itself is valid Python and runs as written.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "print([n for n in range(2, 100) if all(n % d for d in "
    "range(2, int(n ** 0.5) + 1))])"
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 500, f"entry is {len(line)} chars, cap is 500"
    compile(line, "<entry>", "exec")  # the entry must run as written
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
