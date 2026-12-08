"""Lesson 6.2 worked problems: two pointers in the same direction."""
from dsa.worked import lc


def _at_most_two_brute(nums):
    kept = []
    for x in nums:
        if kept.count(x) < 2:
            kept.append(x)
    nums[:len(kept)] = kept
    return len(kept)


# --8<-- [start:lc80]
def remove_duplicates_keep_two(nums: list[int]) -> int:
    write = 0
    for read in range(len(nums)):
        # Keep it unless the two values already kept just before `write` are both equal to it.
        if write < 2 or nums[read] != nums[write - 2]:
            nums[write] = nums[read]
            write += 1
    return write
# --8<-- [end:lc80]


lc(80, result="kprefix:nums", brute=_at_most_two_brute,
   gen=lambda rng: {"nums": sorted(rng.randint(-3, 3) for _ in range(rng.randint(1, 12)))}
   )(remove_duplicates_keep_two)


def _sort_colors_brute(nums):
    nums.sort()


# --8<-- [start:lc75]
def sort_colors(nums: list[int]) -> None:
    low, mid, high = 0, 0, len(nums) - 1
    # nums[:low] are 0s, nums[low:mid] are 1s, nums[mid:high + 1] not looked at yet, nums[high + 1:] are 2s.
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1  # don't move mid: the value swapped in hasn't been looked at
# --8<-- [end:lc75]


lc(75, result="arg:nums", brute=_sort_colors_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 2) for _ in range(rng.randint(1, 15))]})(sort_colors)


def _is_subsequence_brute(s, t):
    from itertools import combinations
    return any("".join(c) == s for c in combinations(t, len(s)))


# --8<-- [start:lc392]
def is_subsequence(s: str, t: str) -> bool:
    i = 0  # how many letters of s we have matched so far
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)
# --8<-- [end:lc392]


lc(392, brute=_is_subsequence_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(0, 4))),
                    "t": "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))})(is_subsequence)
