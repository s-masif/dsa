"""LeetCode 763. Partition Labels (Medium)
https://leetcode.com/problems/partition-labels/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def partition_labels(s: str) -> list[int]:
    last = {ch: i for i, ch in enumerate(s)}   # where each letter appears for the last time
    sizes, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])           # this part must reach at least to ch's last copy
        if i == end:                       # nothing in the part appears later: cut here
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


class Solution:
    def partitionLabels(self, s):
        return partition_labels(s=s)
