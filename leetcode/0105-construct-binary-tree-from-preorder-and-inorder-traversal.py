"""LeetCode 105. Construct Binary Tree from Preorder and Inorder Traversal (Medium)
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def inorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.val)  # node between its subtrees
    inorder(node.right, out)


def preorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    out.append(node.val)  # node first
    preorder(node.left, out)
    preorder(node.right, out)


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    where = {v: i for i, v in enumerate(inorder)}   # values are distinct, so each has one inorder position
    next_root = iter(preorder)                      # preorder lists every subtree's root before the subtree

    def make(lo: int, hi: int) -> TreeNode | None:  # build the subtree whose inorder slice is inorder[lo:hi]
        if lo == hi:
            return None
        value = next(next_root)
        node = TreeNode(value)
        node.left = make(lo, where[value])          # inorder: left subtree, then the root, then the right
        node.right = make(where[value] + 1, hi)
        return node

    return make(0, len(inorder))


class Solution:
    def buildTree(self, preorder, inorder):
        return build_tree(preorder=preorder, inorder=inorder)
