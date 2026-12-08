"""Lesson 32.1 worked problems: range queries."""
from dsa.u30_extended import Fenwick
from dsa.worked import lc


# --8<-- [start:lc307]
class NumArray:
    def __init__(self, nums: list[int]) -> None:
        self.values = nums[:]
        self.tree = Fenwick(len(nums))
        for i, x in enumerate(nums):
            self.tree.add(i, x)

    def update(self, index: int, val: int) -> None:
        self.tree.add(index, val - self.values[index])   # a Fenwick tree stores changes, so add the difference
        self.values[index] = val

    def sum_range(self, left: int, right: int) -> int:
        return self.tree.range_sum(left, right)
# --8<-- [end:lc307]


class _ArrayBrute:
    def __init__(self, nums):
        self.v = nums[:]

    def update(self, index, val):
        self.v[index] = val

    def sum_range(self, left, right):
        return sum(self.v[left:right + 1])


def _gen_array_ops(rng):
    n = rng.randint(1, 8)
    ops, args = ["NumArray"], [[[rng.randint(-9, 9) for _ in range(n)]]]
    for _ in range(rng.randint(1, 12)):
        if rng.random() < 0.5:
            ops.append("update")
            args.append([rng.randrange(n), rng.randint(-9, 9)])
        else:
            a, b = sorted((rng.randrange(n), rng.randrange(n)))
            ops.append("sumRange")
            args.append([a, b])
    return ops, args


lc(307, compare="design", brute=_ArrayBrute, gen=_gen_array_ops)(NumArray)


# --8<-- [start:lc315]
def count_smaller_fenwick(nums: list[int]) -> list[int]:
    ranks = {v: i for i, v in enumerate(sorted(set(nums)))}   # compress values to 0..k-1
    seen = Fenwick(len(ranks))                                # seen[r] = how many values of rank r are to the right
    out = []
    for x in reversed(nums):                                  # walk from the right
        out.append(seen.prefix_sum(ranks[x]))                 # values of smaller rank already seen
        seen.add(ranks[x], 1)
    return out[::-1]
# --8<-- [end:lc315]


lc(315, brute=lambda nums: [sum(nums[j] < x for j in range(i + 1, len(nums))) for i, x in enumerate(nums)],
   gen=lambda rng: {"nums": [rng.randint(-5, 5) for _ in range(rng.randint(1, 12))]})(count_smaller_fenwick)


# --8<-- [start:lc1649]
def create_sorted_array(instructions: list[int]) -> int:
    counts = Fenwick(max(instructions) + 1)       # counts of each value inserted so far
    cost = 0
    for inserted, x in enumerate(instructions):
        smaller = counts.prefix_sum(x)            # values 0..x-1
        larger = inserted - counts.prefix_sum(x + 1)   # everything inserted minus values 0..x
        cost += min(smaller, larger)
        counts.add(x, 1)
    return cost % (10**9 + 7)
# --8<-- [end:lc1649]


def _create_brute(instructions):
    arr, cost = [], 0
    for x in instructions:
        cost += min(sum(v < x for v in arr), sum(v > x for v in arr))
        arr.append(x)
    return cost % (10**9 + 7)


lc(1649, brute=_create_brute,
   gen=lambda rng: {"instructions": [rng.randint(1, 9) for _ in range(rng.randint(1, 12))]})(create_sorted_array)
