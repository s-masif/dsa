"""LeetCode 39. Combination Sum (Medium)
https://leetcode.com/problems/combination-sum/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Lists of candidates (each reusable) summing to target; candidates are distinct positives."""
    candidates = sorted(candidates)
    result, path = [], []

    def choose(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # sorted: every later candidate is too big as well
            path.append(candidates[i])
            choose(i, remaining - candidates[i])  # i, not i + 1: may reuse it
            path.pop()

    choose(0, target)
    return result


class Solution:
    def combinationSum(self, candidates, target):
        return combination_sum(candidates=candidates, target=target)
