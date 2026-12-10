"""LeetCode 49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

Explained in lesson 5.2: https://s-masif.github.io/dsa/core/counting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)   # a tuple can be a dict key; a list can't
    return list(groups.values())


class Solution:
    def groupAnagrams(self, strs):
        return group_anagrams(strs=strs)
