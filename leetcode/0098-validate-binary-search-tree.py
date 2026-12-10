"""LeetCode 98. Validate Binary Search Tree (Medium)
https://leetcode.com/problems/validate-binary-search-tree/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def is_valid_bst(node: TreeNode | None, low=float("-inf"), high=float("inf")) -> bool:
    """Every value lies strictly between the bounds inherited from its ancestors."""
    if node is None:
        return True
    if not low < node.val < high:
        return False
    return is_valid_bst(node.left, low, node.val) and is_valid_bst(node.right, node.val, high)


def is_valid(root: TreeNode | None) -> bool:
    return is_valid_bst(root)


class Solution:
    def isValidBST(self, root):
        return is_valid(root=root)
