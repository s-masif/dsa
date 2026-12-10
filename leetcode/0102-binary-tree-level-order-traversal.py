"""LeetCode 102. Binary Tree Level Order Traversal (Medium)
https://leetcode.com/problems/binary-tree-level-order-traversal/

Explained in lesson 17.2: https://s-masif.github.io/dsa/trees/breadth-first/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


from collections import deque


def level_order(root: TreeNode | None) -> list[list]:
    levels, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):  # exactly the nodes of the current level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels


class Solution:
    def levelOrder(self, root):
        return level_order(root=root)
