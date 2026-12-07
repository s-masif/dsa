"""Lessons 12.1-12.3: binary search."""


# --8<-- [start:search]
def binary_search(nums: list[int], target: int) -> int:
    """Index of target in sorted nums, or -1."""
    lo, hi = 0, len(nums) - 1  # target, if present, is within nums[lo..hi]
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1  # everything up to mid is too small
        else:
            hi = mid - 1  # everything from mid on is too large
    return -1
# --8<-- [end:search]


def trace_binary_search(nums: list[int], target: int) -> dict:
    lo, hi, steps = 0, len(nums) - 1, []
    while lo <= hi:
        mid = (lo + hi) // 2
        st = {"pointers": {"lo": ["nums", lo], "hi": ["nums", hi], "mid": ["nums", mid]}, "window": {"nums": [lo, hi]},
              "highlight": {"nums": [mid]}, "vars": {"target": target}}
        if nums[mid] == target:
            st["note"] = f"nums[{mid}] = {target}. Found at index {mid}."
            steps.append(st)
            break
        if nums[mid] < target:
            st["note"] = f"nums[{mid}] = {nums[mid]} < {target}: the target can only be to the right. lo = {mid + 1}."
            lo = mid + 1
        else:
            st["note"] = f"nums[{mid}] = {nums[mid]} > {target}: the target can only be to the left. hi = {mid - 1}."
            hi = mid - 1
        steps.append(st)
    else:
        steps.append({"note": f"lo = {lo} > hi = {hi}: the range is empty, so {target} is not present."})
    return {"caption": "Shaded: where the target can still be. Each step halves it.",
            "arrays": [{"name": "nums", "values": nums}], "steps": steps}


# --8<-- [start:lower-bound]
def lower_bound(nums: list[int], target: int) -> int:
    """First index i with nums[i] >= target (len(nums) if none). Same as bisect_left."""
    lo, hi = 0, len(nums)  # answer is in [lo, hi]; hi = len(nums) means "none"
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1  # mid is too small, so the answer is after it
        else:
            hi = mid  # mid could be the answer; keep it
    return lo


def upper_bound(nums: list[int], target: int) -> int:
    """First index i with nums[i] > target. Same as bisect_right."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo
# --8<-- [end:lower-bound]


# --8<-- [start:first-true]
def first_true(lo: int, hi: int, ok) -> int:
    """Smallest x in [lo, hi] with ok(x) True, assuming ok is False...False True...True.

    Returns hi + 1 if ok is False everywhere.
    """
    hi += 1  # hi now means "none found"
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
# --8<-- [end:first-true]


# --8<-- [start:koko]
def min_eating_speed(piles: list[int], hours: int) -> int:
    """Smallest speed k so that eating piles (ceil(p / k) hours each) takes at most `hours`."""
    def can_finish(k: int) -> bool:
        return sum((p + k - 1) // k for p in piles) <= hours  # integer ceil(p / k)

    return first_true(1, max(piles), can_finish)  # speed max(piles) always works if hours >= len(piles)
# --8<-- [end:koko]


# --8<-- [start:rotated-min]
def find_min_rotated(nums: list[int]) -> int:
    """Minimum of a sorted array of distinct values that has been rotated."""
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1  # the drop (and the minimum) is right of mid
        else:
            hi = mid  # mid..hi is sorted; the minimum is at mid or left of it
    return nums[lo]
# --8<-- [end:rotated-min]


# --8<-- [start:rotated-search]
def search_rotated(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # left half lo..mid is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # right half mid..hi is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
# --8<-- [end:rotated-search]


TRACES = {
    "binary-search": lambda: trace_binary_search([1, 3, 4, 7, 9, 11, 15, 18, 21, 26], 18),
    "binary-search-miss": lambda: trace_binary_search([1, 3, 4, 7, 9, 11, 15, 18, 21, 26], 10),
}
