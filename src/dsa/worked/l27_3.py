"""Lesson 27.3 worked problems: one-dimensional DP."""
import itertools
from functools import lru_cache

from dsa.u26_greedy_dp import coin_combinations, decode_ways, fewest_coins, word_break
from dsa.worked import lc


def _fewest_brute(coins, amount):
    @lru_cache(maxsize=None)
    def go(a):
        if a == 0:
            return 0
        options = [go(a - c) for c in coins if c <= a]
        options = [o for o in options if o >= 0]
        return 1 + min(options) if options else -1
    return go(amount)


lc(322, brute=_fewest_brute,
   gen=lambda rng: {"coins": rng.sample(range(1, 9), rng.randint(1, 3)), "amount": rng.randint(0, 25)})(fewest_coins)


def _ways_brute(amount, coins):
    count = 0
    for counts in itertools.product(*(range(amount // c + 1) for c in coins)):
        count += sum(k * c for k, c in zip(counts, coins)) == amount
    return count


lc(518, brute=_ways_brute,
   gen=lambda rng: {"amount": rng.randint(0, 15), "coins": rng.sample(range(1, 7), rng.randint(1, 3))}
   )(coin_combinations)


def word_break_lc(s: str, wordDict: list[str]) -> bool:  # noqa: N803
    return word_break(s, wordDict)


def _break_brute(s, wordDict):  # noqa: N803
    if not s:
        return True
    return any(s.startswith(w) and _break_brute(s[len(w):], wordDict) for w in wordDict)


lc(139, brute=_break_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(1, 8))),
                    "wordDict": list({"".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
                                      for _ in range(rng.randint(1, 4))})})(word_break_lc)


def _decode_brute(s):
    if not s:
        return 1
    total = 0
    if s[0] != "0":
        total += _decode_brute(s[1:])
        if len(s) >= 2 and 10 <= int(s[:2]) <= 26:
            total += _decode_brute(s[2:])
    return total


lc(91, brute=_decode_brute,
   gen=lambda rng: {"s": "".join(rng.choice("0123456") for _ in range(rng.randint(1, 8)))})(decode_ways)


# --8<-- [start:lc377]
def combination_sum4(nums: list[int], target: int) -> int:
    ways = [1] + [0] * target              # ways[t] = ordered sequences adding up to t; ways[0] = 1 (the empty one)
    for t in range(1, target + 1):         # totals on the outside: order matters, so 1+2 and 2+1 both count
        for x in nums:
            if x <= t:
                ways[t] += ways[t - x]     # sequences whose LAST number is x
    return ways[target]
# --8<-- [end:lc377]


def _ordered_brute(nums, target):
    if target == 0:
        return 1
    return sum(_ordered_brute(nums, target - x) for x in nums if x <= target)


lc(377, brute=_ordered_brute,
   gen=lambda rng: {"nums": rng.sample(range(1, 6), rng.randint(1, 3)), "target": rng.randint(1, 10)}
   )(combination_sum4)


# --8<-- [start:lc279]
def num_squares(n: int) -> int:
    squares = [k * k for k in range(1, int(n ** 0.5) + 1)]
    fewest = [0] + [n] * n                 # n ones always work, so n is a safe starting maximum
    for total in range(1, n + 1):
        for sq in squares:
            if sq > total:
                break
            fewest[total] = min(fewest[total], fewest[total - sq] + 1)   # the last square used is sq
    return fewest[n]
# --8<-- [end:lc279]


def _squares_brute(n):
    squares = [k * k for k in range(1, n + 1) if k * k <= n]
    for count in range(1, n + 1):
        if any(sum(c) == n for c in itertools.combinations_with_replacement(squares, count)):
            return count


lc(279, brute=_squares_brute, gen=lambda rng: {"n": rng.randint(1, 40)}, trials=80)(num_squares)
