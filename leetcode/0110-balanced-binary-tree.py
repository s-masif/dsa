"""LeetCode 110. Balanced Binary Tree (Easy)
https://leetcode.com/problems/balanced-binary-tree/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def is_balanced(root: TreeNode | None) -> bool:
    """Every node's two subtree heights differ by at most 1."""
    def check(node: TreeNode | None) -> int:
        """Height of the subtree, or -1 if it is unbalanced somewhere."""
        if node is None:
            return 0
        left = check(node.left)
        right = check(node.right)
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(root) >= 0


class Solution:
    def isBalanced(self, root):
        return is_balanced(root=root)
