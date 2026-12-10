"""LeetCode 424. Longest Repeating Character Replacement (Medium)
https://leetcode.com/problems/longest-repeating-character-replacement/

Explained in lesson 7.2: https://s-masif.github.io/dsa/core/sliding-window-variable/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def longest_with_k_replacements(s: str, k: int) -> int:
    """Longest substring that can become one repeated letter by changing at most k characters."""
    counts = Counter()
    left = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        # letters to change = window length - count of its most common letter
        while (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


class Solution:
    def characterReplacement(self, s, k):
        return longest_with_k_replacements(s=s, k=k)
