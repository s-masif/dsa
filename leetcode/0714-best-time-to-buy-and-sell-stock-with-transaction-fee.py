"""LeetCode 714. Best Time to Buy and Sell Stock with Transaction Fee (Medium)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_profit_fee(prices: list[int], fee: int) -> int:
    holding, free = float("-inf"), 0          # best profit so far, ending with / without a share
    for p in prices:
        holding, free = max(holding, free - p), max(free, holding + p - fee)   # pay the fee when selling
    return free


class Solution:
    def maxProfit(self, prices, fee):
        return max_profit_fee(prices=prices, fee=fee)
