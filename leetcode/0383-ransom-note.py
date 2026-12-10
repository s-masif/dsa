"""LeetCode 383. Ransom Note (Easy)
https://leetcode.com/problems/ransom-note/

Explained in lesson 5.2: https://s-masif.github.io/dsa/core/counting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def can_construct(ransomNote: str, magazine: str) -> bool:  # noqa: N803
    available = Counter(magazine)
    for ch in ransomNote:
        available[ch] -= 1
        if available[ch] < 0:
            return False          # the note needs one more ch than the magazine has
    return True


class Solution:
    def canConstruct(self, ransomNote, magazine):
        return can_construct(ransomNote=ransomNote, magazine=magazine)
