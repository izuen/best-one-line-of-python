# Best One Line of Python

[![make.fun competition](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/izuen/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/izuen/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that surprises and does something genuinely useful.

Entry (84 chars): `print([n for n in range(2, 100) if all(n % d for d in range(2, int(n ** 0.5) + 1))])` — every prime below 100, found by a single list comprehension testing each candidate against divisors up to its own square root. Verified: it runs and prints the 25 primes from 2 to 97.

`main.py` validates the entry line (1–500 characters, single line, compiles as Python) and writes it to `/output/entry.txt`.

## License

MIT. See [LICENSE](LICENSE).
