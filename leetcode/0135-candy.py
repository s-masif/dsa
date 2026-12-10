"""LeetCode 135. Candy (Hard)
https://leetcode.com/problems/candy/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def candy(ratings: list[int]) -> int:
    n = len(ratings)
    give = [1] * n
    for i in range(1, n):                    # left to right: beat the left neighbour if rated higher
        if ratings[i] > ratings[i - 1]:
            give[i] = give[i - 1] + 1
    for i in range(n - 2, -1, -1):           # right to left: beat the right neighbour too, keeping the first rule
        if ratings[i] > ratings[i + 1]:
            give[i] = max(give[i], give[i + 1] + 1)
    return sum(give)


class Solution:
    def candy(self, ratings):
        return candy(ratings=ratings)
