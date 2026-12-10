"""LeetCode 354. Russian Doll Envelopes (Hard)
https://leetcode.com/problems/russian-doll-envelopes/

Explained in lesson 28.3: https://s-masif.github.io/dsa/dp/lis/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from _bisect import bisect_left


def max_envelopes(envelopes: list[list[int]]) -> int:
    # Sort by width; for equal widths put the taller first, so two of them can never both be chosen.
    order = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails = []                # the LIS of the heights, with the O(n log n) method
    for _, h in order:
        k = bisect_left(tails, h)
        tails[k:k + 1] = [h]
    return len(tails)


class Solution:
    def maxEnvelopes(self, envelopes):
        return max_envelopes(envelopes=envelopes)
