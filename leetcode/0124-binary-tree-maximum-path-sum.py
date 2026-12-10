"""LeetCode 124. Binary Tree Maximum Path Sum (Hard)
https://leetcode.com/problems/binary-tree-maximum-path-sum/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def max_path_sum(root: TreeNode) -> int:
    best = root.val

    def gain(node: TreeNode | None) -> int:
        """Largest sum of a path that starts at `node` and goes down one side: what the parent may extend."""
        nonlocal best
        if node is None:
            return 0
        left = max(gain(node.left), 0)            # a branch with a negative sum is better left out
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)  # record: the best path that bends at this node
        return node.val + max(left, right)        # return: only one branch can continue upwards

    gain(root)
    return best


class Solution:
    def maxPathSum(self, root):
        return max_path_sum(root=root)
