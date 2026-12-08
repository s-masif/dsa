"""Lesson 34.1 worked problems: number theory and randomness."""
import math
import random
from collections import Counter

from dsa.u11_linked_lists import ListNode, from_list
from dsa.u30_extended import WeightedPicker, gcd, primes_up_to
from dsa.worked import lc

RANDOM_NOTE = "the answers are random, so the statement's examples can't be compared; the random tests check the distribution"


# --8<-- [start:lc1979]
def find_gcd(nums: list[int]) -> int:
    return gcd(min(nums), max(nums))      # Euclid on the smallest and largest values
# --8<-- [end:lc1979]


lc(1979, brute=lambda nums: math.gcd(min(nums), max(nums)),
   gen=lambda rng: {"nums": [rng.randint(1, 60) for _ in range(rng.randint(2, 6))]})(find_gcd)


# --8<-- [start:lc204]
def count_primes(n: int) -> int:
    return len(primes_up_to(n - 1)) if n > 2 else 0    # primes strictly less than n
# --8<-- [end:lc204]


def _is_prime(k):
    return k > 1 and all(k % d for d in range(2, int(k ** 0.5) + 1))


lc(204, brute=lambda n: sum(_is_prime(k) for k in range(n)), gen=lambda rng: {"n": rng.randint(0, 300)})(count_primes)


# --8<-- [start:lc372]
def super_pow(a: int, b: list[int]) -> int:
    result = 1
    for digit in b:                       # a^(10x + d) = (a^x)^10 * a^d, reading b's digits left to right
        result = pow(result, 10, 1337) * pow(a, digit, 1337) % 1337
    return result
# --8<-- [end:lc372]


lc(372, brute=lambda a, b: pow(a, int("".join(map(str, b))), 1337),
   gen=lambda rng: {"a": rng.randint(1, 3000), "b": [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(rng.randint(0, 6))]}
   )(super_pow)


def _close(freqs, expected, tol=0.02):
    return all(abs(freqs.get(k, 0) - p) < tol for k, p in expected.items()) and set(freqs) <= set(expected)


# --8<-- [start:lc528]
class Solution528:
    def __init__(self, w: list[int], rng=random) -> None:
        self.picker = WeightedPicker(w, rng)   # prefix sums + binary search, from the lesson

    def pick_index(self) -> int:
        return self.picker.pick()
# --8<-- [end:lc528]


def weighted_frequencies(w: list[int]) -> dict:
    s = Solution528(w, random.Random(528))
    counts = Counter(s.pick_index() for _ in range(20000))
    return {i: c / 20000 for i, c in counts.items()}


lc(528, compare="valid", examples=False, note=RANDOM_NOTE,
   brute=lambda answer, w: _close(answer, {i: x / sum(w) for i, x in enumerate(w)}),
   gen=lambda rng: {"w": [rng.randint(1, 6) for _ in range(rng.randint(1, 5))]}, trials=20)(weighted_frequencies)


# --8<-- [start:lc382]
class Solution382:
    def __init__(self, head: ListNode, rng=random) -> None:
        self.head, self.rng = head, rng

    def get_random(self) -> int:
        chosen, count, node = None, 0, self.head
        while node:                       # reservoir sampling: keep the k-th node with probability 1/k
            count += 1
            if self.rng.randrange(count) == 0:
                chosen = node.val
            node = node.next
        return chosen
# --8<-- [end:lc382]


def linked_list_frequencies(head: list[int]) -> dict:
    s = Solution382(from_list(head), random.Random(382))
    counts = Counter(s.get_random() for _ in range(20000))
    return {v: c / 20000 for v, c in counts.items()}


lc(382, compare="valid", examples=False, note=RANDOM_NOTE,
   brute=lambda answer, head: _close(answer, {v: c / len(head) for v, c in Counter(head).items()}),
   gen=lambda rng: {"head": [rng.randint(1, 5) for _ in range(rng.randint(1, 6))]}, trials=20)(linked_list_frequencies)


# --8<-- [start:lc398]
class Solution398:
    def __init__(self, nums: list[int], rng=random) -> None:
        self.nums, self.rng = nums, rng

    def pick(self, target: int) -> int:
        chosen, seen = -1, 0
        for i, x in enumerate(self.nums):
            if x == target:               # reservoir sampling over the positions holding target
                seen += 1
                if self.rng.randrange(seen) == 0:
                    chosen = i
        return chosen
# --8<-- [end:lc398]


def pick_frequencies(nums: list[int], target: int) -> dict:
    s = Solution398(nums, random.Random(398))
    counts = Counter(s.pick(target) for _ in range(20000))
    return {i: c / 20000 for i, c in counts.items()}


def _gen_pick(rng):
    nums = [rng.randint(1, 3) for _ in range(rng.randint(1, 7))]
    return {"nums": nums, "target": rng.choice(nums)}


lc(398, compare="valid", examples=False, note=RANDOM_NOTE,
   brute=lambda answer, nums, target: _close(answer, {i: 1 / nums.count(target) for i, x in enumerate(nums) if x == target}),
   gen=_gen_pick, trials=20)(pick_frequencies)
