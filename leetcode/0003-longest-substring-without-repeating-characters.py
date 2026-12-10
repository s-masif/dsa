"""LeetCode 3. Longest Substring Without Repeating Characters (Medium)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def length_of_longest_substring(s: str) -> int:
    last_seen = {}                     # character -> the last index where it appeared
    best = left = 0
    for right, ch in enumerate(s):
        if last_seen.get(ch, -1) >= left:
            left = last_seen[ch] + 1   # jump past the earlier copy, so the window has no repeats again
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


class Solution:
    def lengthOfLongestSubstring(self, s):
        return length_of_longest_substring(s=s)
