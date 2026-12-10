"""LeetCode 14. Longest Common Prefix (Easy)
https://leetcode.com/problems/longest-common-prefix/

Explained in lesson 4.2: https://s-masif.github.io/dsa/core/strings/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_common_prefix(strs: list[str]) -> str:
    first = strs[0]
    for i, ch in enumerate(first):        # column by column, using the first word as the guide
        for word in strs[1:]:
            if i == len(word) or word[i] != ch:
                return first[:i]          # column i is the first one that doesn't agree
    return first                          # every column of the first word agreed


class Solution:
    def longestCommonPrefix(self, strs):
        return longest_common_prefix(strs=strs)
