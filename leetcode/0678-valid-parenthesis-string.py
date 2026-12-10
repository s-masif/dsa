"""LeetCode 678. Valid Parenthesis String (Medium)
https://leetcode.com/problems/valid-parenthesis-string/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def check_valid_string(s: str) -> bool:
    low = high = 0                         # the fewest and the most "(" that could be open right now
    for ch in s:
        if ch == "(":
            low, high = low + 1, high + 1
        elif ch == ")":
            low, high = low - 1, high - 1
        else:                              # "*": a ")" (lowers), a "(" (raises), or nothing
            low, high = low - 1, high + 1
        if high < 0:
            return False                   # even with every "*" as "(", too many ")"
        low = max(low, 0)                  # we never need to assume a negative number open
    return low == 0                        # some choice closes everything


class Solution:
    def checkValidString(self, s):
        return check_valid_string(s=s)
