"""LeetCode 230. Kth Smallest Element in a BST (Medium)
https://leetcode.com/problems/kth-smallest-element-in-a-bst/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def inorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.val)  # node between its subtrees
    inorder(node.right, out)


def kth_smallest_bst(root: TreeNode | None, k: int):
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:  # inorder visits values in increasing order
            return node.val
        node = node.right
    return None


class Solution:
    def kthSmallest(self, root, k):
        return kth_smallest_bst(root=root, k=k)
