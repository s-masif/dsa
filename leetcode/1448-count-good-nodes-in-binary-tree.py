"""LeetCode 1448. Count Good Nodes in Binary Tree (Medium)
https://leetcode.com/problems/count-good-nodes-in-binary-tree/

Explained in lesson 17.3: https://s-masif.github.io/dsa/trees/tree-recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def good_nodes(root: TreeNode) -> int:
    def count(node: TreeNode | None, highest: int) -> int:   # highest = largest value on the path above
        if node is None:
            return 0
        good = 1 if node.val >= highest else 0
        highest = max(highest, node.val)                    # pass the updated maximum down to both children
        return good + count(node.left, highest) + count(node.right, highest)
    return count(root, root.val)


class Solution:
    def goodNodes(self, root):
        return good_nodes(root=root)
