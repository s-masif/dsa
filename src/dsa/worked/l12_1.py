"""Lesson 12.1 worked problems: binary search on a sorted array."""
from bisect import bisect_left

from dsa.u12_binary_search import binary_search, lower_bound
from dsa.worked import lc


def _gen_sorted_target(rng):
    nums = sorted(rng.sample(range(-20, 21), rng.randint(1, 10)))
    return {"nums": nums, "target": rng.randint(-21, 21)}


lc(704, brute=lambda nums, target: nums.index(target) if target in nums else -1,
   gen=_gen_sorted_target)(binary_search)


def search_insert(nums: list[int], target: int) -> int:
    return lower_bound(nums, target)  # the first position whose value is >= target


lc(35, brute=lambda nums, target: bisect_left(nums, target), gen=_gen_sorted_target)(search_insert)


# --8<-- [start:lc74]
def search_matrix(matrix: list[list[int]], target: int) -> bool:
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1        # read the matrix row by row as one sorted list of rows * cols items
    while lo <= hi:
        mid = (lo + hi) // 2
        value = matrix[mid // cols][mid % cols]   # position mid -> (row, column)
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
# --8<-- [end:lc74]


def _gen_matrix(rng):
    rows, cols = rng.randint(1, 4), rng.randint(1, 4)
    values = sorted(rng.sample(range(-30, 31), rows * cols))
    return {"matrix": [values[r * cols:(r + 1) * cols] for r in range(rows)], "target": rng.randint(-31, 31)}


lc(74, brute=lambda matrix, target: any(target in row for row in matrix), gen=_gen_matrix)(search_matrix)


# --8<-- [start:lc374]
def guess_number(n: int, guess) -> int:
    """guess(x) is LeetCode's API: -1 if x is too high, 1 if x is too low, 0 if x is the number."""
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        answer = guess(mid)
        if answer == 0:
            return mid
        if answer < 0:
            hi = mid - 1      # mid is too high
        else:
            lo = mid + 1      # mid is too low
    return -1                 # not reached: the number is always in 1..n
# --8<-- [end:lc374]


def guess_with_pick(n: int, pick: int) -> int:
    """Test adapter: build LeetCode's guess API for a known pick and count the calls."""
    calls = []

    def guess(x):
        calls.append(x)
        return 0 if x == pick else (-1 if x > pick else 1)
    found = guess_number(n, guess)
    assert len(calls) <= n.bit_length(), "binary search needs at most floor(log2 n) + 1 guesses"
    return found


def _gen_pick(rng):
    n = rng.randint(1, 200)
    return {"n": n, "pick": rng.randint(1, n)}


lc(374, brute=lambda n, pick: pick, gen=_gen_pick)(guess_with_pick)
