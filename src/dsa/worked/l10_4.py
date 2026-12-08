"""Lesson 10.4 worked problems: monotonic deque."""
from collections import deque

from dsa.u10_stacks import window_maximums
from dsa.worked import lc


def _gen_window(rng):
    n = rng.randint(1, 12)
    return {"nums": [rng.randint(-5, 5) for _ in range(n)], "k": rng.randint(1, n)}


lc(239, brute=lambda nums, k: [max(nums[i:i + k]) for i in range(len(nums) - k + 1)],
   gen=_gen_window)(window_maximums)


def _limit_brute(nums, limit):
    return max(j - i + 1 for i in range(len(nums)) for j in range(i, len(nums))
               if max(nums[i:j + 1]) - min(nums[i:j + 1]) <= limit)


# --8<-- [start:lc1438]
def longest_subarray(nums: list[int], limit: int) -> int:
    highs = deque()   # indices in the window whose values decrease from front to back: front = window maximum
    lows = deque()    # indices whose values increase from front to back: front = window minimum
    left = best = 0
    for right, x in enumerate(nums):
        while highs and nums[highs[-1]] <= x:
            highs.pop()
        highs.append(right)
        while lows and nums[lows[-1]] >= x:
            lows.pop()
        lows.append(right)
        while nums[highs[0]] - nums[lows[0]] > limit:   # window breaks the rule: shrink from the left
            left += 1
            if highs[0] < left:
                highs.popleft()       # the maximum slid out of the window
            if lows[0] < left:
                lows.popleft()        # the minimum slid out of the window
        best = max(best, right - left + 1)
    return best
# --8<-- [end:lc1438]


lc(1438, brute=_limit_brute,
   gen=lambda rng: {"nums": [rng.randint(1, 9) for _ in range(rng.randint(1, 12))],
                    "limit": rng.randint(0, 5)})(longest_subarray)
