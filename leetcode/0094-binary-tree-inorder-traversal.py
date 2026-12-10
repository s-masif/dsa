"""LeetCode 94. Binary Tree Inorder Traversal (Easy)
https://leetcode.com/problems/binary-tree-inorder-traversal/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def inorder_iterative(root: TreeNode | None) -> list:
    out, stack, node = [], [], root
    while stack or node:
        while node:  # go as far left as possible, remembering the path
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right  # then the right subtree
    return out


def inorder_traversal(root: TreeNode | None) -> list[int]:
    return inorder_iterative(root)


class Solution:
    def inorderTraversal(self, root):
        return inorder_traversal(root=root)
