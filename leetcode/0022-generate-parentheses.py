"""LeetCode 22. Generate Parentheses (Medium)
https://leetcode.com/problems/generate-parentheses/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def generate_parenthesis(n: int) -> list[str]:
    out, path = [], []

    def choose(opened: int, closed: int) -> None:
        if len(path) == 2 * n:
            out.append("".join(path))
            return
        if opened < n:                # we may still open a bracket
            path.append("(")
            choose(opened + 1, closed)
            path.pop()
        if closed < opened:           # we may close only a bracket that is open
            path.append(")")
            choose(opened, closed + 1)
            path.pop()

    choose(0, 0)
    return out


class Solution:
    def generateParenthesis(self, n):
        return generate_parenthesis(n=n)
