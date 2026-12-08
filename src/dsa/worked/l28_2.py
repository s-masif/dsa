"""Lesson 28.2 worked problems: knapsack."""
import itertools

from dsa.u26_greedy_dp import can_partition
from dsa.worked import lc


def _partition_brute(nums):
    total = sum(nums)
    return any(2 * sum(c) == total for r in range(len(nums) + 1) for c in itertools.combinations(nums, r))


lc(416, brute=_partition_brute,
   gen=lambda rng: {"nums": [rng.randint(1, 9) for _ in range(rng.randint(1, 9))]})(can_partition)


# --8<-- [start:lc494]
def find_target_sum_ways(nums: list[int], target: int) -> int:
    # Let P be the numbers given "+". Then sum(P) - (total - sum(P)) = target, so sum(P) = (total + target) / 2.
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    goal = (total + target) // 2
    ways = [1] + [0] * goal                 # ways[s]: subsets (of the numbers seen so far) with sum s
    for x in nums:
        for s in range(goal, x - 1, -1):    # downwards: each number used at most once
            ways[s] += ways[s - x]
    return ways[goal]
# --8<-- [end:lc494]


def _signs_brute(nums, target):
    return sum(sum(sign * x for sign, x in zip(signs, nums)) == target
               for signs in itertools.product((1, -1), repeat=len(nums)))


lc(494, brute=_signs_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 4) for _ in range(rng.randint(1, 8))], "target": rng.randint(-6, 6)}
   )(find_target_sum_ways)


# --8<-- [start:lc1049]
def last_stone_weight_ii(stones: list[int]) -> int:
    # Smashing always leaves (one group's total) - (the other group's total), for some split into two groups.
    # So find the subset sum closest to half the total.
    total = sum(stones)
    reachable = [True] + [False] * (total // 2)
    for x in stones:
        for s in range(total // 2, x - 1, -1):
            reachable[s] = reachable[s] or reachable[s - x]
    best = max(s for s in range(total // 2 + 1) if reachable[s])
    return total - 2 * best
# --8<-- [end:lc1049]


def _stones_brute(stones):
    if len(stones) <= 1:
        return stones[0] if stones else 0
    results = set()
    for i, j in itertools.combinations(range(len(stones)), 2):    # every possible smash order
        rest = [s for k, s in enumerate(stones) if k not in (i, j)]
        diff = abs(stones[i] - stones[j])
        results.add(_stones_brute(rest + ([diff] if diff else [])))
    return min(results)


lc(1049, brute=_stones_brute,
   gen=lambda rng: {"stones": [rng.randint(1, 9) for _ in range(rng.randint(1, 6))]})(last_stone_weight_ii)


# --8<-- [start:lc474]
def find_max_form(strs: list[str], m: int, n: int) -> int:
    # Two capacities (zeros, ones), each string an item of weight (its zeros, its ones) and value 1.
    best = [[0] * (n + 1) for _ in range(m + 1)]    # best[i][j]: most strings using at most i zeros and j ones
    for s in strs:
        zeros, ones = s.count("0"), s.count("1")
        for i in range(m, zeros - 1, -1):           # both capacities downwards: each string used at most once
            for j in range(n, ones - 1, -1):
                best[i][j] = max(best[i][j], best[i - zeros][j - ones] + 1)
    return best[m][n]
# --8<-- [end:lc474]


def _form_brute(strs, m, n):
    for k in range(len(strs), 0, -1):
        for c in itertools.combinations(strs, k):
            if sum(s.count("0") for s in c) <= m and sum(s.count("1") for s in c) <= n:
                return k
    return 0


lc(474, brute=_form_brute,
   gen=lambda rng: {"strs": ["".join(rng.choice("01") for _ in range(rng.randint(1, 4)))
                             for _ in range(rng.randint(1, 7))], "m": rng.randint(0, 5), "n": rng.randint(0, 5)}
   )(find_max_form)
