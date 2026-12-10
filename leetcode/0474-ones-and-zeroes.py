"""LeetCode 474. Ones and Zeroes (Medium)
https://leetcode.com/problems/ones-and-zeroes/

Explained in lesson 28.2: https://s-masif.github.io/dsa/dp/knapsack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_max_form(strs: list[str], m: int, n: int) -> int:
    # Two capacities (zeros, ones), each string an item of weight (its zeros, its ones) and value 1.
    best = [[0] * (n + 1) for _ in range(m + 1)]    # best[i][j]: most strings using at most i zeros and j ones
    for s in strs:
        zeros, ones = s.count("0"), s.count("1")
        for i in range(m, zeros - 1, -1):           # both capacities downwards: each string used at most once
            for j in range(n, ones - 1, -1):
                best[i][j] = max(best[i][j], best[i - zeros][j - ones] + 1)
    return best[m][n]


class Solution:
    def findMaxForm(self, strs, m, n):
        return find_max_form(strs=strs, m=m, n=n)
