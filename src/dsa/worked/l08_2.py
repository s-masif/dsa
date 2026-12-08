"""Lesson 8.2 worked problems: prefix sums with a hash map."""
from dsa.u08_prefix import count_subarrays_with_sum
from dsa.worked import lc


def _all_sums(nums):
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            yield i, j, sum(nums[i:j + 1])


lc(560, brute=lambda nums, k: sum(s == k for _, _, s in _all_sums(nums)),
   gen=lambda rng: {"nums": [rng.randint(-3, 3) for _ in range(rng.randint(1, 10))],
                    "k": rng.randint(-4, 4)})(count_subarrays_with_sum)


def _balanced_brute(nums):
    return max([j - i + 1 for i in range(len(nums)) for j in range(i, len(nums))
                if 2 * sum(nums[i:j + 1]) == j - i + 1] or [0])


# --8<-- [start:lc525]
def find_max_length(nums: list[int]) -> int:
    first_seen = {0: -1}          # running sum -> earliest index where it appeared (-1: before the start)
    total = best = 0
    for i, x in enumerate(nums):
        total += 1 if x == 1 else -1   # recode 0 as -1: equal counts <=> the range sums to 0
        if total in first_seen:
            best = max(best, i - first_seen[total])
        else:
            first_seen[total] = i      # keep the earliest index only; it gives the longest range
    return best
# --8<-- [end:lc525]


lc(525, brute=_balanced_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 1) for _ in range(rng.randint(1, 12))]})(find_max_length)


# --8<-- [start:lc974]
def subarrays_div_by_k(nums: list[int], k: int) -> int:
    seen = {0: 1}                 # remainder of a prefix sum -> how many prefixes had it
    total = count = 0
    for x in nums:
        total = (total + x) % k   # Python's % is never negative for positive k
        count += seen.get(total, 0)
        seen[total] = seen.get(total, 0) + 1
    return count
# --8<-- [end:lc974]


lc(974, brute=lambda nums, k: sum(s % k == 0 for _, _, s in _all_sums(nums)),
   gen=lambda rng: {"nums": [rng.randint(-6, 6) for _ in range(rng.randint(1, 10))],
                    "k": rng.randint(2, 5)})(subarrays_div_by_k)
