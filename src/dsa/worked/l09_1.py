"""Lesson 9.1 worked problems: Kadane's algorithm and running state."""
from math import prod

from dsa.u08_prefix import max_product_subarray, max_subarray, max_subarray_brute
from dsa.worked import lc


def _gen_nums(rng):
    return {"nums": [rng.randint(-6, 6) for _ in range(rng.randint(1, 10))]}


lc(53, brute=max_subarray_brute, gen=_gen_nums)(max_subarray)


def _product_brute(nums):
    return max(prod(nums[i:j + 1]) for i in range(len(nums)) for j in range(i, len(nums)))


lc(152, brute=_product_brute,
   gen=lambda rng: {"nums": [rng.randint(-3, 3) for _ in range(rng.randint(1, 9))]})(max_product_subarray)


def _circular_brute(nums):
    n = len(nums)
    return max(sum(nums[(i + t) % n] for t in range(length)) for i in range(n) for length in range(1, n + 1))


# --8<-- [start:lc918]
def max_subarray_sum_circular(nums: list[int]) -> int:
    best_max = cur_max = nums[0]      # Kadane for the largest sum (a run that doesn't wrap)
    best_min = cur_min = nums[0]      # Kadane for the smallest sum
    for x in nums[1:]:
        cur_max = max(x, cur_max + x)
        best_max = max(best_max, cur_max)
        cur_min = min(x, cur_min + x)
        best_min = min(best_min, cur_min)
    total = sum(nums)
    if best_max < 0:
        return best_max               # every number is negative: wrapping would mean taking nothing
    return max(best_max, total - best_min)   # a wrapping run = everything except a middle run
# --8<-- [end:lc918]


lc(918, brute=_circular_brute, gen=_gen_nums)(max_subarray_sum_circular)
