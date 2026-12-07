"""Lessons 8.1-8.3 and 9.1: prefix sums, prefix sums with a hash map, difference arrays, Kadane."""
from collections import defaultdict


# --8<-- [start:prefix]
def build_prefix(nums: list[int]) -> list[int]:
    """prefix[i] = sum of nums[0:i]; prefix has len(nums) + 1 entries."""
    prefix = [0] * (len(nums) + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    return prefix


def range_sum(prefix: list[int], left: int, right: int) -> int:
    """Sum of nums[left..right], both ends included."""
    return prefix[right + 1] - prefix[left]
# --8<-- [end:prefix]


def trace_prefix(nums: list[int]) -> dict:
    prefix = [0] + [None] * len(nums)
    steps = [{"arrays": {"prefix": prefix[:]}, "highlight": {"prefix": [0]},
              "note": "prefix[0] = 0: the sum of no items."}]
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
        steps.append({"arrays": {"prefix": prefix[:]}, "highlight": {"nums": [i], "prefix": [i + 1]},
                      "window": {"nums": [0, i]},
                      "note": f"prefix[{i + 1}] = prefix[{i}] + nums[{i}] = {prefix[i]} + {x} = {prefix[i + 1]}."})
    l, r = 1, 3
    steps.append({"arrays": {"prefix": prefix[:]}, "window": {"nums": [l, r]},
                  "highlight": {"prefix": [l, r + 1]},
                  "note": f"Sum of nums[{l}..{r}] = prefix[{r + 1}] - prefix[{l}] = {prefix[r + 1]} - {prefix[l]} "
                          f"= {prefix[r + 1] - prefix[l]}."})
    return {"caption": "Build once, then any range sum is one subtraction.",
            "arrays": [{"name": "nums", "values": nums}, {"name": "prefix", "values": prefix}], "steps": steps}


# --8<-- [start:product-except-self]
def product_except_self(nums: list[int]) -> list[int]:
    """answer[i] = product of every item except nums[i], without division."""
    n = len(nums)
    answer = [1] * n
    left = 1  # product of nums[0:i]
    for i in range(n):
        answer[i] = left
        left *= nums[i]
    right = 1  # product of nums[i+1:]
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer
# --8<-- [end:product-except-self]


# --8<-- [start:subarray-sum-k]
def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    """Number of contiguous subarrays summing to k. Works with negative numbers."""
    seen = defaultdict(int)  # prefix sum value -> how many times seen so far
    seen[0] = 1  # the empty prefix
    total = count = 0
    for x in nums:
        total += x  # prefix sum ending here
        count += seen[total - k]  # earlier prefixes that leave exactly k
        seen[total] += 1
    return count
# --8<-- [end:subarray-sum-k]


def trace_subarray_sum(nums: list[int], k: int) -> dict:
    seen, total, count, steps = {0: 1}, 0, 0, []
    for i, x in enumerate(nums):
        total += x
        add = seen.get(total - k, 0)
        count += add
        steps.append({"highlight": {"nums": [i]}, "window": {"nums": [0, i]},
                      "vars": {"prefix_sum": total, "need": f"{total} - {k} = {total - k}",
                               "seen": str(dict(sorted(seen.items()))), "count": count},
                      "note": f"Prefix sum is {total}. Earlier prefixes equal to {total - k}: {add}. "
                              f"Each one starts a subarray ending here with sum {k}."})
        seen[total] = seen.get(total, 0) + 1
    return {"caption": f"Count subarrays with sum {k} using prefix sums seen so far.",
            "arrays": [{"name": "nums", "values": nums}], "steps": steps}


# --8<-- [start:difference]
def apply_range_adds(n: int, updates: list[tuple[int, int, int]]) -> list[int]:
    """Start from n zeros; each (left, right, amount) adds amount to positions left..right."""
    diff = [0] * (n + 1)
    for left, right, amount in updates:
        diff[left] += amount  # the increase starts here
        diff[right + 1] -= amount  # and stops after right
    result, running = [], 0
    for i in range(n):
        running += diff[i]
        result.append(running)
    return result
# --8<-- [end:difference]


# --8<-- [start:grid-prefix]
def build_grid_prefix(grid: list[list[int]]) -> list[list[int]]:
    """P[r][c] = sum of grid[0:r][0:c]."""
    rows, cols = len(grid), len(grid[0]) if grid else 0
    P = [[0] * (cols + 1) for _ in range(rows + 1)]
    for r in range(rows):
        for c in range(cols):
            P[r + 1][c + 1] = grid[r][c] + P[r][c + 1] + P[r + 1][c] - P[r][c]
    return P


def grid_sum(P, r1: int, c1: int, r2: int, c2: int) -> int:
    """Sum of the rectangle with corners (r1, c1) and (r2, c2), inclusive."""
    return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]
# --8<-- [end:grid-prefix]


# --8<-- [start:kadane-brute]
def max_subarray_brute(nums: list[int]) -> int:
    best = nums[0]
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            best = max(best, total)
    return best
# --8<-- [end:kadane-brute]


# --8<-- [start:kadane]
def max_subarray(nums: list[int]) -> int:
    """Largest sum of a non-empty contiguous subarray."""
    best_ending_here = best = nums[0]
    for x in nums[1:]:
        # either extend the best subarray ending at the previous item, or start fresh at x
        best_ending_here = max(x, best_ending_here + x)
        best = max(best, best_ending_here)
    return best
# --8<-- [end:kadane]


def trace_kadane(nums: list[int]) -> dict:
    cur = best = nums[0]
    start = bstart = bend = 0
    steps = [{"window": {"nums": [0, 0]}, "vars": {"best_ending_here": cur, "best": best},
              "note": f"Start: the only subarray ending at index 0 is [{nums[0]}]."}]
    for i in range(1, len(nums)):
        x = nums[i]
        if cur + x < x:
            note = f"The run ending just before sums to {cur}, which is negative and only hurts: start fresh at {x}."
            cur, start = x, i
        else:
            cur += x
            note = f"Extend the run with {x}: running sum {cur}."
        if cur > best:
            best, bstart, bend = cur, start, i
            note += f" New best {best}."
        steps.append({"window": {"nums": [start, i]}, "highlight": {"nums": list(range(bstart, bend + 1))},
                      "vars": {"best_ending_here": cur, "best": best}, "note": note})
    return {"caption": "Shaded: best run ending here. Bold: best run so far.",
            "arrays": [{"name": "nums", "values": nums}], "steps": steps}


# --8<-- [start:max-product]
def max_product_subarray(nums: list[int]) -> int:
    """Largest product of a non-empty contiguous subarray."""
    hi = lo = best = nums[0]  # largest and smallest product ending at the current item
    for x in nums[1:]:
        candidates = (x, hi * x, lo * x)  # a negative x turns the smallest into the largest
        hi, lo = max(candidates), min(candidates)
        best = max(best, hi)
    return best
# --8<-- [end:max-product]


TRACES = {
    "prefix-build": lambda: trace_prefix([3, 1, 4, 1, 5, 9]),
    "subarray-sum-k": lambda: trace_subarray_sum([1, 2, -1, 2, 1, -2, 3], 3),
    "kadane": lambda: trace_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]),
}
