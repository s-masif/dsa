"""Lesson 6.1 worked problems: two pointers from both ends."""
from dsa.worked import lc


def _unique_pair_case(rng):
    while True:
        nums = sorted(rng.sample(range(-30, 31), rng.randint(2, 12)))
        i, j = sorted(rng.sample(range(len(nums)), 2))
        target = nums[i] + nums[j]
        pairs = [(a, b) for a in range(len(nums)) for b in range(a + 1, len(nums)) if nums[a] + nums[b] == target]
        if len(pairs) == 1:  # LeetCode promises exactly one answer
            return {"numbers": nums, "target": target}


def _two_sum_sorted_brute(numbers, target):
    for a in range(len(numbers)):
        for b in range(a + 1, len(numbers)):
            if numbers[a] + numbers[b] == target:
                return [a + 1, b + 1]


# --8<-- [start:lc167]
def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]  # the problem counts positions from 1
        if total < target:
            left += 1   # numbers[left] is too small even with the largest partner
        else:
            right -= 1  # numbers[right] is too large even with the smallest partner
    return []  # not reached: the problem promises an answer
# --8<-- [end:lc167]


lc(167, brute=_two_sum_sorted_brute, gen=_unique_pair_case)(two_sum_sorted)


def _is_pal(s):
    return s == s[::-1]


def _valid_palindrome_brute(s):
    return _is_pal(s) or any(_is_pal(s[:i] + s[i + 1:]) for i in range(len(s)))


# --8<-- [start:lc680]
def valid_palindrome(s: str) -> bool:
    def is_palindrome(i: int, j: int) -> bool:
        while i < j:
            if s[i] != s[j]:
                return False
            i, j = i + 1, j - 1
        return True

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            # The one deletion we're allowed must remove s[left] or s[right]; try both.
            return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
        left, right = left + 1, right - 1
    return True
# --8<-- [end:lc680]


lc(680, brute=_valid_palindrome_brute,
   gen=lambda rng: {"s": "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))})(valid_palindrome)


def _trap_brute(height):
    return sum(max(0, min(max(height[:i + 1]), max(height[i:])) - h) for i, h in enumerate(height))


# --8<-- [start:lc42]
def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0  # tallest bar seen so far from each side
    water = 0
    while left < right:
        if height[left] < height[right]:
            # The right side has a bar at least this tall, so the left wall decides the level here.
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
# --8<-- [end:lc42]


lc(42, brute=_trap_brute,
   gen=lambda rng: {"height": [rng.randint(0, 6) for _ in range(rng.randint(1, 14))]})(trap)
