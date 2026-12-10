"""LeetCode 701. Insert into a Binary Search Tree (Medium)
https://leetcode.com/problems/insert-into-a-binary-search-tree/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def bst_insert(node: TreeNode | None, value) -> TreeNode:
    if node is None:
        return TreeNode(value)
    if value < node.val:
        node.left = bst_insert(node.left, value)
    else:
        node.right = bst_insert(node.right, value)
    return node


def insert_into_bst(root: TreeNode | None, val: int) -> TreeNode:
    return bst_insert(root, val)


class Solution:
    def insertIntoBST(self, root, val):
        return insert_into_bst(root=root, val=val)
