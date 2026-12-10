"""LeetCode 1483. Kth Ancestor of a Tree Node (Hard)
https://leetcode.com/problems/kth-ancestor-of-a-tree-node/

Explained in lesson 33.2: https://s-masif.github.io/dsa/extended/binary-lifting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class TreeAncestor:
    def __init__(self, n: int, parent: list[int]) -> None:
        # up[j][v] = the ancestor 2^j steps above v, or -1 if the tree isn't that tall
        self.up = [parent[:]]
        for _ in range(max(1, n.bit_length())):
            prev = self.up[-1]
            self.up.append([prev[prev[v]] if prev[v] != -1 else -1 for v in range(n)])  # two half-jumps

    def get_kth_ancestor(self, node: int, k: int) -> int:
        j = 0
        while k and node != -1:
            if k & 1:                      # write k in binary, and take one jump per 1 bit
                if j >= len(self.up):
                    return -1              # k is larger than any depth in the tree
                node = self.up[j][node]
            k >>= 1
            j += 1
        return node


TreeAncestor.getKthAncestor = TreeAncestor.get_kth_ancestor
