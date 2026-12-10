"""Lesson 6.3 worked problems: index as a hash (cyclic sort)."""
from collections import Counter

from dsa.worked import lc


# --8<-- [start:cyclic-sort]
def cyclic_sort(nums: list[int]) -> None:
    """Put every value v in 1..n at index v - 1, in place. Values outside 1..n and extra copies stay wherever they land."""
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            home = nums[i] - 1                        # compute the target index first (see "Mistakes")
            nums[i], nums[home] = nums[home], nums[i]
# --8<-- [end:cyclic-sort]


def _gen_1_to_n(rng):
    n = rng.randint(1, 12)
    return {"nums": [rng.randint(1, n) for _ in range(n)]}


# --8<-- [start:lc448]
def find_disappeared_numbers(nums: list[int]) -> list[int]:
    cyclic_sort(nums)
    return [i + 1 for i in range(len(nums)) if nums[i] != i + 1]   # an empty seat means its number is missing
# --8<-- [end:lc448]


lc(448, brute=lambda nums: [x for x in range(1, len(nums) + 1) if x not in set(nums)],
   gen=_gen_1_to_n)(find_disappeared_numbers)


# --8<-- [start:lc645]
def find_error_nums(nums: list[int]) -> list[int]:
    cyclic_sort(nums)
    for i, v in enumerate(nums):
        if v != i + 1:            # seat i belongs to i + 1, who is missing; the extra copy v is sitting in it
            return [v, i + 1]
    return []                     # can't happen: the problem promises one mismatch
# --8<-- [end:lc645]


def _mismatch_brute(nums):
    c = Counter(nums)
    return [next(x for x in c if c[x] == 2), next(x for x in range(1, len(nums) + 1) if c[x] == 0)]


def _gen_mismatch(rng):
    n = rng.randint(2, 12)
    nums = list(range(1, n + 1))
    lost, copy = rng.sample(range(1, n + 1), 2)
    nums[nums.index(lost)] = copy
    rng.shuffle(nums)
    return {"nums": nums}


lc(645, brute=_mismatch_brute, gen=_gen_mismatch)(find_error_nums)


# --8<-- [start:lc442]
def find_duplicates(nums: list[int]) -> list[int]:
    twice = []
    for x in nums:
        seat = abs(x) - 1          # the value may already carry a minus sign from an earlier mark
        if nums[seat] < 0:
            twice.append(abs(x))   # someone already flipped this seat: x has been seen before
        else:
            nums[seat] = -nums[seat]
    return twice
# --8<-- [end:lc442]


def _gen_at_most_twice(rng):
    n = rng.randint(1, 12)
    pool = [v for v in range(1, n + 1) for _ in range(rng.randint(0, 2))]
    rng.shuffle(pool)
    while len(pool) < n:               # top up with values not yet used twice
        v = rng.randint(1, n)
        if pool.count(v) < 2:
            pool.append(v)
    return {"nums": pool[:n]}


lc(442, compare="sorted", brute=lambda nums: [x for x, k in Counter(nums).items() if k == 2],
   gen=_gen_at_most_twice)(find_duplicates)


# --8<-- [start:lc41]
def first_missing_positive(nums: list[int]) -> int:
    cyclic_sort(nums)              # 1..n go to their seats; zeros, negatives and big values are ignored
    for i, v in enumerate(nums):
        if v != i + 1:
            return i + 1
    return len(nums) + 1           # every seat filled: 1..n are all present
# --8<-- [end:lc41]


def _first_missing_brute(nums):
    s, k = set(nums), 1
    while k in s:
        k += 1
    return k


lc(41, brute=_first_missing_brute,
   gen=lambda rng: {"nums": [rng.randint(-3, 10) for _ in range(rng.randint(1, 10))]})(first_missing_positive)
