"""LeetCode 1123. Lowest Common Ancestor of Deepest Leaves (Medium)
https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves/

Explained in lesson 33.2: https://s-masif.github.io/dsa/extended/binary-lifting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def lca_deepest_leaves(root: TreeNode | None) -> TreeNode | None:
    def walk(node):
        """Return (height of this subtree, LCA of its deepest leaves)."""
        if node is None:
            return 0, None
        lh, lnode = walk(node.left)
        rh, rnode = walk(node.right)
        if lh > rh:
            return lh + 1, lnode           # all the deepest leaves are on the left
        if rh > lh:
            return rh + 1, rnode
        return lh + 1, node                # equally deep on both sides: this node joins them
    return walk(root)[1]


class Solution:
    def lcaDeepestLeaves(self, root):
        return lca_deepest_leaves(root=root)
