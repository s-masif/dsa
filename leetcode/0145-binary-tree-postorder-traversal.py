"""LeetCode 145. Binary Tree Postorder Traversal (Easy)
https://leetcode.com/problems/binary-tree-postorder-traversal/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def _recursive(order):
    def run(root):
        out = []
        order(root, out)
        return out
    return run


def postorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.val)  # node last


def postorder_traversal(root: TreeNode | None) -> list[int]:
    return _recursive(postorder)(root)


class Solution:
    def postorderTraversal(self, root):
        return postorder_traversal(root=root)
