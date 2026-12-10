"""LeetCode 20. Valid Parentheses (Easy)
https://leetcode.com/problems/valid-parentheses/

Explained in lesson 10.1: https://s-masif.github.io/dsa/core/stacks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)  # remember the opener
        elif not stack or stack.pop() != pairs[ch]:
            return False  # closer with no matching opener
    return not stack  # every opener must be closed


class Solution:
    def isValid(self, s):
        return valid_brackets(s=s)
