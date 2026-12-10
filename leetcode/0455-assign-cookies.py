"""LeetCode 455. Assign Cookies (Easy)
https://leetcode.com/problems/assign-cookies/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_content_children(g: list[int], s: list[int]) -> int:
    g, s = sorted(g), sorted(s)
    child = 0
    for cookie in s:                       # smallest cookies first
        if child < len(g) and cookie >= g[child]:
            child += 1                     # it satisfies the least greedy child still waiting
    return child


class Solution:
    def findContentChildren(self, g, s):
        return find_content_children(g=g, s=s)
