"""LeetCode 112. Path Sum (Easy)
https://leetcode.com/problems/path-sum/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def has_path_sum(node: TreeNode | None, target: int) -> bool:
    """Is there a root-to-leaf path whose values add up to target?"""
    if node is None:
        return False
    remaining = target - node.val  # pass information down
    if node.left is None and node.right is None:
        return remaining == 0
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)


def path_sum_exists(root: TreeNode | None, targetSum: int) -> bool:  # noqa: N803
    return has_path_sum(root, targetSum)


class Solution:
    def hasPathSum(self, root, targetSum):
        return path_sum_exists(root=root, targetSum=targetSum)
