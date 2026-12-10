"""Lesson 29.3 worked problems: digit DP."""
from functools import cache

from dsa.worked import lc


# --8<-- [start:lc233]
def count_digit_one(n: int) -> int:
    digits = str(n)

    @cache
    def count(pos: int, ones: int, tight: bool) -> int:
        """Total number of 1s over all ways to fill digits[pos:], given `ones` 1s already placed.
        tight: every digit so far equals n's digit, so this one can't go above n's digit."""
        if pos == len(digits):
            return ones                                  # one finished number, carrying `ones` 1s
        top = int(digits[pos]) if tight else 9
        return sum(count(pos + 1, ones + (d == 1), tight and d == top) for d in range(top + 1))
    return count(0, 0, True)
# --8<-- [end:lc233]


lc(233, brute=lambda n: sum(str(x).count("1") for x in range(n + 1)),
   gen=lambda rng: {"n": rng.randint(0, 5000)})(count_digit_one)


# --8<-- [start:lc902]
def at_most_n_given_digit_set(digits: list[str], n: int) -> int:
    allowed = sorted(int(d) for d in digits)
    s = str(n)

    @cache
    def count(pos: int, tight: bool, started: bool) -> int:
        """Ways to fill s[pos:]. started: a real (non-zero) digit has been placed; before that,
        a skipped position stands for a shorter number, i.e. a leading zero."""
        if pos == len(s):
            return 1 if started else 0                   # the all-skipped "number" isn't positive
        top = int(s[pos]) if tight else 9
        ways = 0 if started else count(pos + 1, False, False)   # skip: the number will be shorter than n
        for d in allowed:
            if d > top:
                break
            ways += count(pos + 1, tight and d == top, True)
        return ways
    return count(0, True, False)
# --8<-- [end:lc902]


def _digit_set_brute(digits, n):
    ok = set(digits)
    return sum(1 for x in range(1, n + 1) if set(str(x)) <= ok)


lc(902, brute=_digit_set_brute,
   gen=lambda rng: {"digits": sorted(rng.sample("123456789", rng.randint(1, 9))),
                    "n": rng.randint(1, 20000)})(at_most_n_given_digit_set)


# --8<-- [start:lc357]
def count_numbers_with_unique_digits(n: int) -> int:
    @cache
    def count(pos: int, used: int, started: bool) -> int:
        """Ways to fill the remaining n - pos positions. used: bit d set when digit d is taken.
        Leading zeros don't count as used, so 0..9 stay free until the number starts."""
        if pos == n:
            return 1                                     # includes 0 itself (all positions skipped)
        ways = 0
        for d in range(10):
            if not started and d == 0:
                ways += count(pos + 1, used, False)      # still a leading zero
            elif not used >> d & 1:
                ways += count(pos + 1, used | 1 << d, True)
        return ways
    return count(0, 0, False)
# --8<-- [end:lc357]


lc(357, brute=lambda n: sum(1 for x in range(10 ** n) if len(set(str(x))) == len(str(x))),
   gen=lambda rng: {"n": rng.randint(0, 5)}, trials=12)(count_numbers_with_unique_digits)


# --8<-- [start:lc600]
def find_integers(n: int) -> int:
    bits = bin(n)[2:]

    @cache
    def count(pos: int, prev_one: bool, tight: bool) -> int:
        if pos == len(bits):
            return 1
        top = int(bits[pos]) if tight else 1
        ways = 0
        for b in range(top + 1):
            if b == 1 and prev_one:
                continue                                 # would make two 1s in a row
            ways += count(pos + 1, b == 1, tight and b == top)
        return ways
    return count(0, False, True)
# --8<-- [end:lc600]


lc(600, brute=lambda n: sum(1 for x in range(n + 1) if "11" not in bin(x)),
   gen=lambda rng: {"n": rng.randint(1, 5000)})(find_integers)
