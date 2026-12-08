"""Lesson 16.1 worked problems: backtracking over subsets and combinations."""
import itertools

from dsa.u16_backtracking import combination_sum, combinations, subsets
from dsa.worked import lc

lc(78, compare="sets",
   brute=lambda nums: [list(c) for r in range(len(nums) + 1) for c in itertools.combinations(nums, r)],
   gen=lambda rng: {"nums": rng.sample(range(-5, 6), rng.randint(1, 6))})(subsets)

lc(77, compare="sets", brute=lambda n, k: [list(c) for c in itertools.combinations(range(1, n + 1), k)],
   gen=lambda rng: (lambda n: {"n": n, "k": rng.randint(1, n)})(rng.randint(1, 7)))(combinations)


def _comb_sum_brute(candidates, target):
    out = set()
    for size in range(1, target // min(candidates) + 1):
        for combo in itertools.combinations_with_replacement(sorted(candidates), size):
            if sum(combo) == target:
                out.add(combo)
    return [list(c) for c in out]


lc(39, compare="sets", brute=_comb_sum_brute,
   gen=lambda rng: {"candidates": rng.sample(range(2, 9), rng.randint(1, 4)), "target": rng.randint(1, 15)}
   )(combination_sum)


# --8<-- [start:lc17]
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []                     # no digits: no combinations (not one empty string)
    out, path = [], []

    def choose(i: int) -> None:
        if i == len(digits):
            out.append("".join(path))
            return
        for letter in KEYS[digits[i]]:   # one level per digit, one branch per letter on that key
            path.append(letter)
            choose(i + 1)
            path.pop()

    choose(0)
    return out
# --8<-- [end:lc17]


lc(17, compare="sorted",
   brute=lambda digits: ["".join(p) for p in itertools.product(*(KEYS[d] for d in digits))] if digits else [],
   gen=lambda rng: {"digits": "".join(rng.choice("23456789") for _ in range(rng.randint(0, 4)))})(letter_combinations)


# --8<-- [start:lc216]
def combination_sum3(k: int, n: int) -> list[list[int]]:
    out, path = [], []

    def choose(start: int, remaining: int) -> None:
        if len(path) == k:
            if remaining == 0:
                out.append(path[:])
            return
        for d in range(start, 10):
            if d > remaining:
                break                 # digits only grow from here, so every later one is too big as well
            path.append(d)
            choose(d + 1, remaining - d)   # d + 1: each digit is used at most once
            path.pop()

    choose(1, n)
    return out
# --8<-- [end:lc216]


lc(216, compare="sets",
   brute=lambda k, n: [list(c) for c in itertools.combinations(range(1, 10), k) if sum(c) == n],
   gen=lambda rng: {"k": rng.randint(2, 9), "n": rng.randint(1, 60)})(combination_sum3)


# --8<-- [start:lc22]
def generate_parenthesis(n: int) -> list[str]:
    out, path = [], []

    def choose(opened: int, closed: int) -> None:
        if len(path) == 2 * n:
            out.append("".join(path))
            return
        if opened < n:                # we may still open a bracket
            path.append("(")
            choose(opened + 1, closed)
            path.pop()
        if closed < opened:           # we may close only a bracket that is open
            path.append(")")
            choose(opened, closed + 1)
            path.pop()

    choose(0, 0)
    return out
# --8<-- [end:lc22]


def _parens_brute(n):
    def ok(s):
        depth = 0
        for ch in s:
            depth += 1 if ch == "(" else -1
            if depth < 0:
                return False
        return depth == 0
    return ["".join(p) for p in itertools.product("()", repeat=2 * n) if ok(p)]


lc(22, compare="sorted", brute=_parens_brute, gen=lambda rng: {"n": rng.randint(1, 6)})(generate_parenthesis)
