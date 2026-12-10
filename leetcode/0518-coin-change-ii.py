"""LeetCode 518. Coin Change II (Medium)
https://leetcode.com/problems/coin-change-ii/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def coin_combinations(coins: list[int], amount: int) -> int:
    """Number of ways to make amount; order of coins does not matter."""
    ways = [1] + [0] * amount
    for c in coins:  # coins in the OUTER loop: each combination counted once
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


class Solution:
    def change(self, amount, coins):
        return coin_combinations(amount=amount, coins=coins)
