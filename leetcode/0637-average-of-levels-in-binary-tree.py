"""LeetCode 637. Average of Levels in Binary Tree (Easy)
https://leetcode.com/problems/average-of-levels-in-binary-tree/

Explained in lesson 17.2: https://s-masif.github.io/dsa/trees/breadth-first/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


from collections import deque


def average_of_levels(root: TreeNode | None) -> list[float]:
    averages, queue = [], deque([root])
    while queue:
        size, total = len(queue), 0
        for _ in range(size):                 # exactly the nodes of this level
            node = queue.popleft()
            total += node.val
            queue.extend(child for child in (node.left, node.right) if child)
        averages.append(total / size)
    return averages


class Solution:
    def averageOfLevels(self, root):
        return average_of_levels(root=root)
