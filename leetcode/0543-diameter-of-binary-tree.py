"""LeetCode 543. Diameter of Binary Tree (Easy)
https://leetcode.com/problems/diameter-of-binary-tree/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def diameter(root: TreeNode | None) -> int:
    """Number of edges on the longest path between any two nodes."""
    best = 0

    def depth(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)  # longest path that bends at this node
        return 1 + max(left, right)  # what the parent can use: one branch only

    depth(root)
    return best


class Solution:
    def diameterOfBinaryTree(self, root):
        return diameter(root=root)
