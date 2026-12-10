"""LeetCode 235. Lowest Common Ancestor of a Binary Search Tree (Medium)
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    node = root
    while True:
        if p.val < node.val and q.val < node.val:
            node = node.left          # both are smaller: the split point is further left
        elif p.val > node.val and q.val > node.val:
            node = node.right         # both are larger: further right
        else:
            return node               # they split here (or one of them is this node)


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        return lowest_common_ancestor_bst(root=root, p=p, q=q)
