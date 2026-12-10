"""LeetCode 322. Coin Change (Medium)
https://leetcode.com/problems/coin-change/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def fewest_coins(coins: list[int], amount: int) -> int:
    INF = float("inf")
    need = [0] + [INF] * amount  # need[a] = fewest coins that make amount a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and need[a - c] + 1 < need[a]:
                need[a] = need[a - c] + 1  # last coin is c
    return need[amount] if need[amount] != INF else -1


class Solution:
    def coinChange(self, coins, amount):
        return fewest_coins(coins=coins, amount=amount)
