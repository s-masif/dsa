"""LeetCode 700. Search in a Binary Search Tree (Easy)
https://leetcode.com/problems/search-in-a-binary-search-tree/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def bst_search(node: TreeNode | None, target) -> TreeNode | None:
    while node and node.val != target:
        node = node.left if target < node.val else node.right
    return node


def search_bst(root: TreeNode | None, val: int) -> TreeNode | None:
    return bst_search(root, val)


class Solution:
    def searchBST(self, root, val):
        return search_bst(root=root, val=val)
