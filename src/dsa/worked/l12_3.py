"""Lesson 12.3 worked problems: binary search on the answer."""
from functools import lru_cache
from itertools import accumulate

from dsa.u12_binary_search import find_min_rotated, first_true, min_eating_speed, search_rotated
from dsa.worked import lc


def koko(piles: list[int], h: int) -> int:
    return min_eating_speed(piles, h)


def _koko_brute(piles, h):
    return next(k for k in range(1, max(piles) + 1) if sum(-(-p // k) for p in piles) <= h)


def _gen_koko(rng):
    piles = [rng.randint(1, 20) for _ in range(rng.randint(1, 6))]
    return {"piles": piles, "h": rng.randint(len(piles), 3 * len(piles) + 5)}


lc(875, brute=_koko_brute, gen=_gen_koko)(koko)


# --8<-- [start:parts-needed]
def parts_needed(items: list[int], limit: int) -> int:
    """Fewest consecutive groups with every group's sum <= limit (limit >= max(items)). Greedy: fill each group."""
    groups, current = 1, 0
    for x in items:
        if current + x > limit:
            groups += 1           # x doesn't fit: start a new group with it
            current = 0
        current += x
    return groups
# --8<-- [end:parts-needed]


# --8<-- [start:lc1011]
def ship_within_days(weights: list[int], days: int) -> int:
    # Capacity max(weights) is the least that can carry every package; sum(weights) ships all in one day.
    return first_true(max(weights), sum(weights), lambda cap: parts_needed(weights, cap) <= days)
# --8<-- [end:lc1011]


def _ship_brute(weights, days):
    for cap in range(max(weights), sum(weights) + 1):
        day, load = 1, 0
        for w in weights:
            if load + w > cap:
                day, load = day + 1, 0
            load += w
        if day <= days:
            return cap


def _gen_weights(rng):
    weights = [rng.randint(1, 9) for _ in range(rng.randint(1, 8))]
    return {"weights": weights, "days": rng.randint(1, len(weights))}


lc(1011, brute=_ship_brute, gen=_gen_weights)(ship_within_days)


# --8<-- [start:lc410]
def split_array(nums: list[int], k: int) -> int:
    # The answer is at least the largest item (it must sit in some part) and at most the total (one part).
    return first_true(max(nums), sum(nums), lambda limit: parts_needed(nums, limit) <= k)
# --8<-- [end:lc410]


def _split_brute(nums, k):
    prefix = [0, *accumulate(nums)]

    @lru_cache(maxsize=None)
    def best(start, parts):  # smallest possible largest sum for nums[start:] in exactly `parts` parts
        if parts == 1:
            return prefix[-1] - prefix[start]
        return min(max(prefix[end] - prefix[start], best(end, parts - 1))
                   for end in range(start + 1, len(nums) - parts + 2))
    return best(0, k)


def _gen_split(rng):
    nums = [rng.randint(0, 9) for _ in range(rng.randint(1, 8))]
    return {"nums": nums, "k": rng.randint(1, len(nums))}


lc(410, brute=_split_brute, gen=_gen_split)(split_array)


def _gen_rotated(rng):
    nums = sorted(rng.sample(range(-20, 21), rng.randint(1, 10)))
    r = rng.randrange(len(nums))
    return {"nums": nums[r:] + nums[:r]}


lc(153, brute=lambda nums: min(nums), gen=_gen_rotated)(find_min_rotated)


def _gen_rotated_target(rng):
    kw = _gen_rotated(rng)
    kw["target"] = rng.randint(-21, 21)
    return kw


lc(33, brute=lambda nums, target: nums.index(target) if target in nums else -1,
   gen=_gen_rotated_target)(search_rotated)
