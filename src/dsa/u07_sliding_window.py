"""Lessons 7.1 and 7.2: sliding windows."""
from collections import Counter


# --8<-- [start:fixed-brute]
def max_window_sum_brute(nums: list[int], k: int) -> int:
    return max(sum(nums[i:i + k]) for i in range(len(nums) - k + 1))
# --8<-- [end:fixed-brute]


# --8<-- [start:fixed]
def max_window_sum(nums: list[int], k: int) -> int:
    """Largest sum of k consecutive items (1 <= k <= len(nums))."""
    window = sum(nums[:k])  # first window
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]  # add the new item, drop the old
        best = max(best, window)
    return best
# --8<-- [end:fixed]


def trace_fixed(nums: list[int], k: int) -> dict:
    window = sum(nums[:k])
    best = window
    steps = [{"window": {"nums": [0, k - 1]}, "vars": {"window_sum": window, "best": best},
              "note": f"First window, indices 0..{k - 1}: sum {window}."}]
    for right in range(k, len(nums)):
        out = nums[right - k]
        window += nums[right] - out
        best = max(best, window)
        steps.append({"window": {"nums": [right - k + 1, right]}, "highlight": {"nums": [right]},
                      "dim": {"nums": [right - k]}, "vars": {"window_sum": window, "best": best},
                      "note": f"Slide: add {nums[right]}, remove {out}. Sum {window}."})
    return {"caption": f"Window of size {k}: one addition and one subtraction per step.",
            "arrays": [{"name": "nums", "values": nums}], "steps": steps}


# --8<-- [start:longest-unique]
def longest_unique_substring(s: str) -> int:
    """Length of the longest substring with no repeated character."""
    last_seen = {}  # character -> last index where it appeared
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1  # jump past the earlier copy
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
# --8<-- [end:longest-unique]


# --8<-- [start:longest-unique-shrink]
def longest_unique_substring_shrink(s: str) -> int:
    """Same answer, written with the general grow/shrink template."""
    in_window = set()
    left = best = 0
    for right, ch in enumerate(s):
        while ch in in_window:  # shrink until the window is valid again
            in_window.remove(s[left])
            left += 1
        in_window.add(ch)
        best = max(best, right - left + 1)
    return best
# --8<-- [end:longest-unique-shrink]


def trace_longest_unique(s: str) -> dict:
    chars = list(s)
    in_window, left, best, steps = set(), 0, 0, []
    for right, ch in enumerate(s):
        removed = []
        while ch in in_window:
            in_window.remove(s[left])
            removed.append(s[left])
            left += 1
        in_window.add(ch)
        best = max(best, right - left + 1)
        note = f"Add '{ch}'."
        if removed:
            note = f"'{ch}' is already inside: shrink, removing {', '.join(repr(c) for c in removed)}. Then add '{ch}'."
        steps.append({"window": {"s": [left, right]}, "pointers": {"left": ["s", left], "right": ["s", right]},
                      "vars": {"window": "".join(s[left:right + 1]), "best": best}, "note": note})
    return {"caption": "Grow on the right; shrink on the left only when the window breaks the rule.",
            "arrays": [{"name": "s", "values": chars}], "steps": steps}


# --8<-- [start:min-len]
def min_subarray_len(target: int, nums: list[int]) -> int:
    """Shortest length of a contiguous subarray with sum >= target (all nums positive); 0 if none."""
    left = total = 0
    best = float("inf")
    for right, x in enumerate(nums):
        total += x
        while total >= target:  # valid: record it, then try to shrink
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best
# --8<-- [end:min-len]


# --8<-- [start:replacement]
def longest_with_k_replacements(s: str, k: int) -> int:
    """Longest substring that can become one repeated letter by changing at most k characters."""
    counts = Counter()
    left = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        # letters to change = window length - count of its most common letter
        while (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
# --8<-- [end:replacement]


def longest_with_k_replacements_fast(s: str, k: int) -> int:
    """Longest substring that can become one repeated letter by changing at most k characters."""
    counts = Counter()
    left = top = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        top = max(top, counts[ch])  # most common letter count seen in a window so far
        while (right - left + 1) - top > k:  # too many letters to change
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# --8<-- [start:min-window]
def min_window(s: str, t: str) -> str:
    """Shortest substring of s containing every character of t (with multiplicity); "" if none."""
    need = Counter(t)
    missing = len(t)  # characters of t not yet covered by the window
    left = 0
    best = (float("inf"), 0, 0)
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1  # may go negative: surplus copies inside the window
        while missing == 0:  # window covers t: record, then shrink
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right + 1)
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[best[1]:best[2]] if best[0] != float("inf") else ""
# --8<-- [end:min-window]


TRACES = {
    "window-fixed": lambda: trace_fixed([2, 1, 5, 1, 3, 2, 7, 1], 3),
    "window-unique": lambda: trace_longest_unique("abcabcbb"),
}
