"""LeetCode 451. Sort Characters By Frequency (Medium)
https://leetcode.com/problems/sort-characters-by-frequency/

Explained in lesson 13.1: https://s-masif.github.io/dsa/core/sorting-as-a-tool/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def frequency_sort_chars(s: str) -> str:
    count = Counter(s)
    order = sorted(count, key=lambda ch: -count[ch])     # distinct characters, most common first
    return "".join(ch * count[ch] for ch in order)       # each character's copies stay together


class Solution:
    def frequencySort(self, s):
        return frequency_sort_chars(s=s)
