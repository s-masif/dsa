"""LeetCode 274. H-Index (Medium)
https://leetcode.com/problems/h-index/

Explained in lesson 15.4: https://s-masif.github.io/dsa/recursion/counting-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def h_index(citations: list[int]) -> int:
    n = len(citations)
    counts = [0] * (n + 1)               # counts[c] = papers with exactly c citations; counts[n] = n or more
    for c in citations:
        counts[min(c, n)] += 1           # an h-index can't exceed n, so bigger counts all go in the last slot
    at_least = 0                         # papers with at least h citations, as h goes down
    for h in range(n, -1, -1):
        at_least += counts[h]
        if at_least >= h:
            return h                     # the first h (from the top) that has enough papers
    return 0


class Solution:
    def hIndex(self, citations):
        return h_index(citations=citations)
