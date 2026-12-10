"""LeetCode 1048. Longest String Chain (Medium)
https://leetcode.com/problems/longest-string-chain/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_str_chain(words: list[str]) -> int:
    chain = {}                               # word -> longest chain ending with that word
    for w in sorted(words, key=len):         # shorter words first, so predecessors are already done
        chain[w] = 1 + max((chain.get(w[:i] + w[i + 1:], 0) for i in range(len(w))), default=0)
    return max(chain.values())


class Solution:
    def longestStrChain(self, words):
        return longest_str_chain(words=words)
