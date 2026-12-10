"""LeetCode 394. Decode String (Medium)
https://leetcode.com/problems/decode-string/

Explained in lesson 10.1: https://s-masif.github.io/dsa/core/stacks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def decode_string(s: str) -> str:
    stack = []                        # (text built before this "[", repeat count) for each open bracket
    current, number = "", 0
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)        # counts can have several digits, like "12[a]"
        elif ch == "[":
            stack.append((current, number))       # put the outer work aside
            current, number = "", 0
        elif ch == "]":
            before, times = stack.pop()
            current = before + current * times    # finish this bracket and return to the outer text
        else:
            current += ch
    return current


class Solution:
    def decodeString(self, s):
        return decode_string(s=s)
