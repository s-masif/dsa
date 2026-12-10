"""LeetCode 103. Binary Tree Zigzag Level Order Traversal (Medium)
https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

Explained in lesson 17.2: https://s-masif.github.io/dsa/trees/breadth-first/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


from collections import deque


def zigzag_level_order(root: TreeNode | None) -> list[list[int]]:
    levels, queue, left_to_right = [], deque([root] if root else []), True
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level if left_to_right else level[::-1])   # visit normally, reverse every other row
        left_to_right = not left_to_right
    return levels


class Solution:
    def zigzagLevelOrder(self, root):
        return zigzag_level_order(root=root)
