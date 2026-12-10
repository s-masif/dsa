"""LeetCode 76. Minimum Window Substring (Hard)
https://leetcode.com/problems/minimum-window-substring/

Explained in lesson 7.2: https://s-masif.github.io/dsa/core/sliding-window-variable/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def min_window(s: str, t: str) -> str:
    """Shortest substring of s containing every character of t (with multiplicity); "" if none."""
    need = Counter(t)
    missing = len(t)  # characters of t not yet covered by the window
    left = 0
    best = (float("inf"), 0, 0)
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1  # may go negative: surplus copies inside the window
        while missing == 0:  # window covers t: record, then shrink
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right + 1)
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[best[1]:best[2]] if best[0] != float("inf") else ""


class Solution:
    def minWindow(self, s, t):
        return min_window(s=s, t=t)
