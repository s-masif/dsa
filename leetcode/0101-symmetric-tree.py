"""LeetCode 101. Symmetric Tree (Easy)
https://leetcode.com/problems/symmetric-tree/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def is_symmetric(root: TreeNode | None) -> bool:
    def mirror(a: TreeNode | None, b: TreeNode | None) -> bool:
        if a is None or b is None:
            return a is b
        # outer pair and inner pair must both mirror each other
        return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)
    return mirror(root.left, root.right) if root else True


class Solution:
    def isSymmetric(self, root):
        return is_symmetric(root=root)
