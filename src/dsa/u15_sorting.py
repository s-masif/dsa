"""Lessons 15.1-15.4: merge sort, recurrences, quicksort/quickselect, counting sort."""
import random


# --8<-- [start:merge]
def merge(left: list, right: list) -> list:
    """Merge two sorted lists into one sorted list."""
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps equal items in order: stable
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])  # at most one of these is non-empty
    out.extend(right[j:])
    return out
# --8<-- [end:merge]


# --8<-- [start:merge-sort]
def merge_sort(items: list) -> list:
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))
# --8<-- [end:merge-sort]


def count_inversions(items: list) -> int:
    """Pairs i < j with items[i] > items[j], counted during merge sort in O(n log n)."""
    def go(a):
        if len(a) <= 1:
            return a, 0
        mid = len(a) // 2
        left, x = go(a[:mid])
        right, y = go(a[mid:])
        out, i, j, inv = [], 0, 0, x + y
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i])
                i += 1
            else:
                out.append(right[j])
                inv += len(left) - i  # right[j] is smaller than every remaining left item
                j += 1
        return out + left[i:] + right[j:], inv
    return go(items)[1]


def trace_merge(left: list, right: list) -> dict:
    out, i, j, steps = [], 0, 0, []
    while i < len(left) and j < len(right):
        ptrs = {"i": ["left", i], "j": ["right", j]}
        if left[i] <= right[j]:
            note = f"{left[i]} <= {right[j]}: take {left[i]} from left."
            out.append(left[i])
            i += 1
        else:
            note = f"{right[j]} < {left[i]}: take {right[j]} from right."
            out.append(right[j])
            j += 1
        steps.append({"pointers": ptrs, "arrays": {"out": out[:]}, "note": note})
    rest = left[i:] + right[j:]
    out += rest
    steps.append({"arrays": {"out": out[:]}, "note": f"One side is used up: append the rest {rest}."})
    return {"caption": "Merging: compare the two fronts and take the smaller.",
            "arrays": [{"name": "left", "values": left}, {"name": "right", "values": right},
                       {"name": "out", "values": [], "showIndex": False}], "steps": steps}


# --8<-- [start:partition]
def partition(a: list, lo: int, hi: int) -> int:
    """Lomuto partition of a[lo..hi] around a[hi]. Returns the pivot's final index.

    Afterwards every item left of p is < pivot and every item right of p is >= pivot.
    """
    pivot = a[hi]
    boundary = lo  # a[lo:boundary] holds items smaller than pivot
    for k in range(lo, hi):
        if a[k] < pivot:
            a[boundary], a[k] = a[k], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]  # pivot goes between the two parts
    return boundary
# --8<-- [end:partition]


def trace_partition(values: list) -> dict:
    a = values[:]
    lo, hi = 0, len(a) - 1
    pivot, boundary, steps = a[hi], lo, []
    for k in range(lo, hi):
        moved = a[k] < pivot
        if moved:
            a[boundary], a[k] = a[k], a[boundary]
            boundary += 1
        steps.append({"arrays": {"a": a[:]}, "pointers": {"k": ["a", k], "boundary": ["a", boundary]},
                      "window": {"a": [lo, boundary - 1]} if boundary > lo else {}, "highlight": {"a": [hi]},
                      "note": (f"{a[boundary - 1]} < pivot {pivot}: swap it into the small part; boundary moves."
                               if moved else f"{a[k]} >= pivot {pivot}: leave it.")})
    a[boundary], a[hi] = a[hi], a[boundary]
    steps.append({"arrays": {"a": a[:]}, "highlight": {"a": [boundary]}, "window": {"a": [lo, boundary - 1]},
                  "note": f"Swap the pivot to index {boundary}. Left of it: smaller. Right: not smaller."})
    return {"caption": f"Partition around the last item (pivot {pivot}). Shaded: the 'smaller' part.",
            "arrays": [{"name": "a", "values": values}], "steps": steps}


# --8<-- [start:quicksort]
def quicksort(a: list, lo: int = 0, hi: int | None = None, rng=random) -> None:
    """Sort a in place. A random pivot makes the bad case very unlikely."""
    if hi is None:
        hi = len(a) - 1
    if lo >= hi:
        return
    r = rng.randint(lo, hi)
    a[r], a[hi] = a[hi], a[r]  # move a random pivot to the end
    p = partition(a, lo, hi)
    quicksort(a, lo, p - 1, rng)
    quicksort(a, p + 1, hi, rng)
# --8<-- [end:quicksort]


# --8<-- [start:quickselect]
def kth_smallest(nums: list, k: int, rng=random) -> int:
    """k-th smallest value (k = 1 is the minimum). Expected O(n)."""
    a = nums[:]
    lo, hi, target = 0, len(a) - 1, k - 1
    while True:
        r = rng.randint(lo, hi)
        a[r], a[hi] = a[hi], a[r]
        p = partition(a, lo, hi)
        if p == target:
            return a[p]
        if p < target:
            lo = p + 1  # the answer is in the right part only
        else:
            hi = p - 1
# --8<-- [end:quickselect]


# --8<-- [start:counting-sort]
def counting_sort(nums: list[int], max_value: int) -> list[int]:
    """Sort integers in 0..max_value in O(n + max_value)."""
    counts = [0] * (max_value + 1)
    for x in nums:
        counts[x] += 1
    out = []
    for value, c in enumerate(counts):
        out.extend([value] * c)
    return out
# --8<-- [end:counting-sort]


TRACES = {
    "merge-step": lambda: trace_merge([2, 5, 8, 9], [1, 5, 6, 10]),
    "partition": lambda: trace_partition([7, 2, 9, 4, 1, 8, 5]),
}
