"""LeetCode 226. Invert Binary Tree (Easy)
https://leetcode.com/problems/invert-binary-tree/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None
    # swap the children, after inverting each of them
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


class Solution:
    def invertTree(self, root):
        return invert_tree(root=root)
