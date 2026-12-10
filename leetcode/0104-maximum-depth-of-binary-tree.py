"""LeetCode 104. Maximum Depth of Binary Tree (Easy)
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def height(node: TreeNode | None) -> int:
    """Number of nodes on the longest root-to-leaf path (0 for an empty tree)."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def max_depth(root: TreeNode | None) -> int:
    return height(root)


class Solution:
    def maxDepth(self, root):
        return max_depth(root=root)
