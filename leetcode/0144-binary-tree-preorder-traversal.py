"""LeetCode 144. Binary Tree Preorder Traversal (Easy)
https://leetcode.com/problems/binary-tree-preorder-traversal/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def preorder_iterative(root: TreeNode | None) -> list:
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:  # push right first so left is processed first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def preorder_traversal(root: TreeNode | None) -> list[int]:
    return preorder_iterative(root)


class Solution:
    def preorderTraversal(self, root):
        return preorder_traversal(root=root)
