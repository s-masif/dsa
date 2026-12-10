"""LeetCode 127. Word Ladder (Hard)
https://leetcode.com/problems/word-ladder/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def ladder_length(beginWord: str, endWord: str, wordList: list[str]) -> int:  # noqa: N803
    words = set(wordList)
    if endWord not in words:
        return 0
    queue, seen = deque([(beginWord, 1)]), {beginWord}
    while queue:
        word, length = queue.popleft()
        if word == endWord:
            return length                            # BFS: the first time we reach it is the shortest
        for i in range(len(word)):
            for ch in "abcdefghijklmnopqrstuvwxyz":  # generate the neighbours instead of storing the graph
                nxt = word[:i] + ch + word[i + 1:]
                if nxt in words and nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, length + 1))
    return 0


class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        return ladder_length(beginWord=beginWord, endWord=endWord, wordList=wordList)
