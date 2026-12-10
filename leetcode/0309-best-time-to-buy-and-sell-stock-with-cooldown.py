"""LeetCode 309. Best Time to Buy and Sell Stock with Cooldown (Medium)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_profit_cooldown(prices: list[int]) -> int:
    """Unlimited trades, one share at a time, one day of rest after each sale."""
    holding, sold, resting = float("-inf"), float("-inf"), 0  # best profit ending today in each state
    for p in prices:
        holding, sold, resting = (
            max(holding, resting - p),  # keep holding, or buy today (only from resting)
            holding + p,  # sell today
            max(resting, sold),  # rest today (yesterday sold or rested)
        )
    return max(sold, resting, 0)


class Solution:
    def maxProfit(self, prices):
        return max_profit_cooldown(prices=prices)
