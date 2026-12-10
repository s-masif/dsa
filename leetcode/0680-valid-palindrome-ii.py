"""LeetCode 680. Valid Palindrome II (Easy)
https://leetcode.com/problems/valid-palindrome-ii/

Explained in lesson 6.1: https://s-masif.github.io/dsa/core/two-pointers-ends/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def valid_palindrome(s: str) -> bool:
    def is_palindrome(i: int, j: int) -> bool:
        while i < j:
            if s[i] != s[j]:
                return False
            i, j = i + 1, j - 1
        return True

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            # The one deletion we're allowed must remove s[left] or s[right]; try both.
            return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
        left, right = left + 1, right - 1
    return True


class Solution:
    def validPalindrome(self, s):
        return valid_palindrome(s=s)
