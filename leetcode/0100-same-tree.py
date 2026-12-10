"""LeetCode 100. Same Tree (Easy)
https://leetcode.com/problems/same-tree/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None or q is None:
        return p is q                      # both missing: same; only one missing: different
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


class Solution:
    def isSameTree(self, p, q):
        return is_same_tree(p=p, q=q)
