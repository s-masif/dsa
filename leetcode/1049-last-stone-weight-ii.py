"""LeetCode 1049. Last Stone Weight II (Medium)
https://leetcode.com/problems/last-stone-weight-ii/

Explained in lesson 28.2: https://s-masif.github.io/dsa/dp/knapsack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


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


class Solution:
    def lastStoneWeightII(self, stones):
        return last_stone_weight_ii(stones=stones)
