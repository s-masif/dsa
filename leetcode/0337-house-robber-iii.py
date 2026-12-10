"""LeetCode 337. House Robber III (Medium)
https://leetcode.com/problems/house-robber-iii/

Explained in lesson 29.1: https://s-masif.github.io/dsa/dp/advanced-dp/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def rob_tree(root) -> int:
    """No two directly linked houses (parent and child) may both be robbed."""
    def best(node) -> tuple[int, int]:
        """(best if node is robbed, best if node is not robbed) for node's subtree."""
        if node is None:
            return 0, 0
        l_rob, l_skip = best(node.left)
        r_rob, r_skip = best(node.right)
        rob_it = node.val + l_skip + r_skip
        skip_it = max(l_rob, l_skip) + max(r_rob, r_skip)
        return rob_it, skip_it
    return max(best(root))


class Solution:
    def rob(self, root):
        return rob_tree(root=root)
