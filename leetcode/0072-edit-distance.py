"""LeetCode 72. Edit Distance (Medium)
https://leetcode.com/problems/edit-distance/

Explained in lesson 28.1: https://s-masif.github.io/dsa/dp/dp-2d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def edit_distance(a: str, b: str) -> int:
    """Fewest inserts, deletes and replacements turning a into b."""
    D = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        D[i][0] = i  # delete everything
    for j in range(len(b) + 1):
        D[0][j] = j  # insert everything
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                D[i][j] = D[i - 1][j - 1]
            else:
                D[i][j] = 1 + min(D[i - 1][j],  # delete a[i-1]
                                  D[i][j - 1],  # insert b[j-1]
                                  D[i - 1][j - 1])  # replace
    return D[len(a)][len(b)]


def edit_distance_lc(word1: str, word2: str) -> int:
    return edit_distance(word1, word2)


class Solution:
    def minDistance(self, word1, word2):
        return edit_distance_lc(word1=word1, word2=word2)
