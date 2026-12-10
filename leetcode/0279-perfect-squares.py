"""LeetCode 279. Perfect Squares (Medium)
https://leetcode.com/problems/perfect-squares/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def num_squares(n: int) -> int:
    squares = [k * k for k in range(1, int(n ** 0.5) + 1)]
    fewest = [0] + [n] * n                 # n ones always work, so n is a safe starting maximum
    for total in range(1, n + 1):
        for sq in squares:
            if sq > total:
                break
            fewest[total] = min(fewest[total], fewest[total - sq] + 1)   # the last square used is sq
    return fewest[n]


class Solution:
    def numSquares(self, n):
        return num_squares(n=n)
