"""LeetCode 486. Predict the Winner (Medium)
https://leetcode.com/problems/predict-the-winner/

Explained in lesson 29.2: https://s-masif.github.io/dsa/dp/game-theory/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from functools import cache


def best_margin(values: list[int]) -> int:
    """Players alternately take a value from either end. Return (first player's total) - (second player's total)
    when both play as well as possible."""
    @cache
    def margin(i: int, j: int) -> int:     # the best margin for whoever moves with values[i..j] left
        if i > j:
            return 0
        # after I take one end, the opponent faces the rest and gets *their* best margin against me
        return max(values[i] - margin(i + 1, j), values[j] - margin(i, j - 1))
    return margin(0, len(values) - 1)


def predict_the_winner(nums: list[int]) -> bool:
    return best_margin(nums) >= 0          # a tie counts as a win for player 1


class Solution:
    def predictTheWinner(self, nums):
        return predict_the_winner(nums=nums)
