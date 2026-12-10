"""LeetCode 684. Redundant Connection (Medium)
https://leetcode.com/problems/redundant-connection/

Explained in lesson 23.1: https://s-masif.github.io/dsa/graphs/union-find/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class DisjointSets:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))  # each node starts as its own set
        self.size = [1] * n

    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # path compression: point everything at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets of a and b. False if they were already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:  # union by size: small tree under big tree
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    sets = DisjointSets(len(edges) + 1)      # nodes are numbered 1..n, and a tree plus one edge has n edges
    answer = []
    for a, b in edges:
        if not sets.union(a, b):
            answer = [a, b]                  # a and b were already connected: this edge closes a cycle
    return answer                            # the last such edge in the input, as the problem asks


class Solution:
    def findRedundantConnection(self, edges):
        return find_redundant_connection(edges=edges)
