"""LeetCode 121. Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Explained in lesson 0.2: https://s-masif.github.io/dsa/start/solving-unseen-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def max_profit(prices: list[int]) -> int:
    best = 0
    lowest_so_far = float("inf")  # cheapest earlier price
    for price in prices:
        # sell today, having bought on the cheapest earlier day
        best = max(best, price - lowest_so_far)
        # today becomes a possible buy day for later days
        lowest_so_far = min(lowest_so_far, price)
    return best


class Solution:
    def maxProfit(self, prices):
        return max_profit(prices=prices)
