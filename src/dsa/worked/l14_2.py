"""Lesson 14.2 worked problems: recursion trees and their cost."""
from functools import lru_cache
from itertools import product

from dsa.worked import lc


# --8<-- [start:lc70]
def climb_stairs(n: int) -> int:
    @lru_cache(maxsize=None)
    def ways(k: int) -> int:
        if k <= 1:
            return 1                       # 0 stairs: one way (do nothing); 1 stair: one step
        return ways(k - 1) + ways(k - 2)   # the last move was a 1-step or a 2-step
    return ways(n)
# --8<-- [end:lc70]


def _stairs_brute(n):
    return sum(sum(steps) == n for length in range(n + 1) for steps in product((1, 2), repeat=length))


lc(70, brute=_stairs_brute, gen=lambda rng: {"n": rng.randint(1, 12)})(climb_stairs)


# --8<-- [start:lc1137]
def tribonacci(n: int) -> int:
    @lru_cache(maxsize=None)
    def t(k: int) -> int:
        if k == 0:
            return 0
        if k <= 2:
            return 1
        return t(k - 1) + t(k - 2) + t(k - 3)   # three calls, but each t(k) is computed only once
    return t(n)
# --8<-- [end:lc1137]


def _trib_loop(n):
    a, b, c = 0, 1, 1
    for _ in range(n):
        a, b, c = b, c, a + b + c
    return a


lc(1137, brute=_trib_loop, gen=lambda rng: {"n": rng.randint(0, 37)})(tribonacci)
