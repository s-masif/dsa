"""Lesson 7.1 worked problems: fixed-size sliding window."""
from collections import Counter

from dsa.worked import lc


def _max_average_brute(nums, k):
    return max(sum(nums[i:i + k]) for i in range(len(nums) - k + 1)) / k


def _gen_nums_k(rng):
    n = rng.randint(1, 12)
    return {"nums": [rng.randint(-10, 10) for _ in range(n)], "k": rng.randint(1, n)}


# --8<-- [start:lc643]
def find_max_average(nums: list[int], k: int) -> float:
    window = sum(nums[:k])
    best = window  # start from the first window, not 0: every sum may be negative
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best / k  # divide once at the end; the largest sum gives the largest average
# --8<-- [end:lc643]


lc(643, compare="float", brute=_max_average_brute, gen=_gen_nums_k)(find_max_average)


def _threshold_brute(arr, k, threshold):
    return sum(sum(arr[i:i + k]) / k >= threshold for i in range(len(arr) - k + 1))


def _gen_threshold(rng):
    n = rng.randint(1, 12)
    return {"arr": [rng.randint(1, 10) for _ in range(n)], "k": rng.randint(1, n), "threshold": rng.randint(0, 10)}


# --8<-- [start:lc1343]
def num_of_subarrays(arr: list[int], k: int, threshold: int) -> int:
    need = threshold * k  # average >= threshold  <=>  sum >= threshold * k, with no division
    window = sum(arr[:k])
    count = 1 if window >= need else 0
    for right in range(k, len(arr)):
        window += arr[right] - arr[right - k]
        if window >= need:
            count += 1
    return count
# --8<-- [end:lc1343]


lc(1343, brute=_threshold_brute, gen=_gen_threshold)(num_of_subarrays)


def _anagrams_brute(s, p):
    return [i for i in range(len(s) - len(p) + 1) if Counter(s[i:i + len(p)]) == Counter(p)]


# --8<-- [start:lc438]
def find_anagrams(s: str, p: str) -> list[int]:
    k = len(p)
    if k > len(s):
        return []
    missing = Counter(p)          # how many more of each letter the window still needs (negative = too many)
    wrong = len(missing)          # letters whose count is not exactly right
    starts = []
    for right, ch in enumerate(s):
        missing[ch] -= 1          # ch enters the window
        if missing[ch] == 0:
            wrong -= 1
        elif missing[ch] == -1:
            wrong += 1            # it was right before, now there's one too many
        if right >= k:
            out = s[right - k]    # this letter leaves the window
            missing[out] += 1
            if missing[out] == 0:
                wrong -= 1
            elif missing[out] == 1:
                wrong += 1
        if right >= k - 1 and wrong == 0:
            starts.append(right - k + 1)
    return starts
# --8<-- [end:lc438]


lc(438, brute=_anagrams_brute,
   gen=lambda rng: {"s": "".join(rng.choice("abc") for _ in range(rng.randint(1, 12))),
                    "p": "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))})(find_anagrams)
