"""LeetCode 438. Find All Anagrams in a String (Medium)
https://leetcode.com/problems/find-all-anagrams-in-a-string/

Explained in lesson 7.1: https://s-masif.github.io/dsa/core/sliding-window-fixed/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def find_anagrams(s: str, p: str) -> list[int]:
    k = len(p)
    if k > len(s):
        return []
    missing = Counter(p)          # how many more of each letter the window still needs (negative = too many)
    wrong = len(missing)          # letters whose count is not exactly right
    starts = []
    for right, ch in enumerate(s):
        missing[ch] -= 1          # ch enters the window
        if missing[ch] == 0:
            wrong -= 1
        elif missing[ch] == -1:
            wrong += 1            # it was right before, now there's one too many
        if right >= k:
            out = s[right - k]    # this letter leaves the window
            missing[out] += 1
            if missing[out] == 0:
                wrong -= 1
            elif missing[out] == 1:
                wrong += 1
        if right >= k - 1 and wrong == 0:
            starts.append(right - k + 1)
    return starts


class Solution:
    def findAnagrams(self, s, p):
        return find_anagrams(s=s, p=p)
