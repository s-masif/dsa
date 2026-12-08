"""Lesson 12.2 worked problems: lower and upper bounds."""
from dsa.u12_binary_search import lower_bound, upper_bound
from dsa.worked import lc


# --8<-- [start:lc34]
def search_range(nums: list[int], target: int) -> list[int]:
    first = lower_bound(nums, target)        # first position with value >= target
    if first == len(nums) or nums[first] != target:
        return [-1, -1]                      # target is absent
    last = upper_bound(nums, target) - 1     # first position with value > target, minus one
    return [first, last]
# --8<-- [end:lc34]


def _range_brute(nums, target):
    where = [i for i, v in enumerate(nums) if v == target]
    return [where[0], where[-1]] if where else [-1, -1]


lc(34, brute=_range_brute,
   gen=lambda rng: {"nums": sorted(rng.randint(0, 5) for _ in range(rng.randint(0, 10))),
                    "target": rng.randint(-1, 6)})(search_range)


# --8<-- [start:lc278]
def first_bad_version(n: int, is_bad) -> int:
    """is_bad(v) is LeetCode's isBadVersion API: False for every version before the first bad one, True after."""
    lo, hi = 1, n                 # the answer is in [lo, hi]; version n is known to be bad
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid              # mid is bad: the first bad one is mid or earlier
        else:
            lo = mid + 1          # mid is good: the first bad one is later
    return lo
# --8<-- [end:lc278]


def first_bad_with(n: int, bad: int) -> int:
    """Test adapter: LeetCode's example gives n and the first bad version."""
    calls = []

    def is_bad(v):
        calls.append(v)
        return v >= bad
    found = first_bad_version(n, is_bad)
    assert len(calls) <= n.bit_length()
    return found


def _gen_versions(rng):
    n = rng.randint(1, 300)
    return {"n": n, "bad": rng.randint(1, n)}


lc(278, brute=lambda n, bad: bad, gen=_gen_versions)(first_bad_with)


# --8<-- [start:lc162]
def find_peak_element(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1          # going uphill to the right: a peak lies to the right of mid
        else:
            hi = mid              # going downhill: mid itself or something to its left is a peak
    return lo
# --8<-- [end:lc162]


def _is_peak(answer, nums):
    left = nums[answer - 1] if answer > 0 else float("-inf")
    right = nums[answer + 1] if answer < len(nums) - 1 else float("-inf")
    return 0 <= answer < len(nums) and nums[answer] > left and nums[answer] > right


def _gen_no_equal_neighbours(rng):
    nums = [rng.randint(0, 6)]
    for _ in range(rng.randint(0, 10)):
        nums.append(rng.choice([v for v in range(7) if v != nums[-1]]))
    return {"nums": nums}


lc(162, compare="valid", brute=_is_peak, gen=_gen_no_equal_neighbours)(find_peak_element)
