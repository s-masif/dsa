"""LeetCode 139. Word Break (Medium)
https://leetcode.com/problems/word-break/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def word_break(s: str, words: list[str]) -> bool:
    vocab = set(words)
    ok = [True] + [False] * len(s)  # ok[i]: s[:i] can be split into words
    for i in range(1, len(s) + 1):
        for j in range(i):
            if ok[j] and s[j:i] in vocab:
                ok[i] = True
                break
    return ok[len(s)]


def word_break_lc(s: str, wordDict: list[str]) -> bool:  # noqa: N803
    return word_break(s, wordDict)


class Solution:
    def wordBreak(self, s, wordDict):
        return word_break_lc(s=s, wordDict=wordDict)
