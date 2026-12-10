"""LeetCode 990. Satisfiability of Equality Equations (Medium)
https://leetcode.com/problems/satisfiability-of-equality-equations/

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


def equations_possible(equations: list[str]) -> bool:
    sets = DisjointSets(26)
    for eq in equations:                     # first merge everything that must be equal
        if eq[1] == "=":
            sets.union(ord(eq[0]) - 97, ord(eq[3]) - 97)
    for eq in equations:                     # then every "!=" must be between different groups
        if eq[1] == "!" and sets.find(ord(eq[0]) - 97) == sets.find(ord(eq[3]) - 97):
            return False
    return True


class Solution:
    def equationsPossible(self, equations):
        return equations_possible(equations=equations)
