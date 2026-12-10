"""LeetCode 1899. Merge Triplets to Form Target Triplet (Medium)
https://leetcode.com/problems/merge-triplets-to-form-target-triplet/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    reached = [False, False, False]
    for t in triplets:
        if all(t[i] <= target[i] for i in range(3)):   # safe to use: it can't push any value past the target
            for i in range(3):
                if t[i] == target[i]:
                    reached[i] = True
    return all(reached)


class Solution:
    def mergeTriplets(self, triplets, target):
        return merge_triplets(triplets=triplets, target=target)
