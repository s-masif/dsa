"""LeetCode 111. Minimum Depth of Binary Tree (Easy)
https://leetcode.com/problems/minimum-depth-of-binary-tree/

Explained in lesson 17.2: https://s-masif.github.io/dsa/trees/breadth-first/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


from collections import deque


def min_depth(root: TreeNode | None) -> int:
    if root is None:
        return 0
    queue, depth = deque([root]), 1
    while queue:
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left is None and node.right is None:
                return depth                  # the first leaf found is on the shallowest level: stop here
            queue.extend(child for child in (node.left, node.right) if child)
        depth += 1
    return depth


class Solution:
    def minDepth(self, root):
        return min_depth(root=root)
