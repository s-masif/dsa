"""LeetCode 151. Reverse Words in a String (Medium)
https://leetcode.com/problems/reverse-words-in-a-string/

Explained in lesson 4.2: https://s-masif.github.io/dsa/core/strings/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def reverse_words(s: str) -> str:
    words = []
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] == " ":      # skip a run of spaces
            i += 1
        start = i
        while i < n and s[i] != " ":      # read one word
            i += 1
        if start < i:
            words.append(s[start:i])
    words.reverse()
    return " ".join(words)


class Solution:
    def reverseWords(self, s):
        return reverse_words(s=s)
