"""Lesson 27.1 worked problems: from recursion to memoization."""
import itertools
from functools import lru_cache

from dsa.u26_greedy_dp import rob_brute, rob_memo
from dsa.worked import lc


def house_robber(nums: list[int]) -> int:
    return rob_memo(nums)


lc(198, brute=lambda nums: rob_brute(nums),
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]})(house_robber)


# --8<-- [start:lc746]
def min_cost_climbing_stairs(cost: list[int]) -> int:
    n = len(cost)

    @lru_cache(maxsize=None)
    def fewest(i: int) -> int:
        """Least cost to get from step i to the top (just past the last step)."""
        if i >= n:
            return 0                                    # already at the top
        return cost[i] + min(fewest(i + 1), fewest(i + 2))   # pay for this step, then climb one or two

    return min(fewest(0), fewest(1))                    # you may start on step 0 or step 1
# --8<-- [end:lc746]


def _stairs_brute(cost):
    n, best = len(cost), float("inf")
    for start in (0, 1):
        for moves in itertools.product((1, 2), repeat=n):
            i, total = start, 0
            for m in moves:
                if i >= n:
                    break
                total += cost[i]
                i += m
            if i >= n:
                best = min(best, total)
    return best


lc(746, brute=_stairs_brute,
   gen=lambda rng: {"cost": [rng.randint(0, 9) for _ in range(rng.randint(2, 9))]})(min_cost_climbing_stairs)
