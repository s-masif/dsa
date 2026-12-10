"""LeetCode 199. Binary Tree Right Side View (Medium)
https://leetcode.com/problems/binary-tree-right-side-view/

Explained in lesson 17.2: https://s-masif.github.io/dsa/trees/breadth-first/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


from collections import deque


def right_side_view(root: TreeNode | None) -> list[int]:
    view, queue = [], deque([root] if root else [])
    while queue:
        view.append(queue[-1].val)            # the last node of the level is the one you see from the right
        for _ in range(len(queue)):
            node = queue.popleft()
            queue.extend(child for child in (node.left, node.right) if child)
    return view


class Solution:
    def rightSideView(self, root):
        return right_side_view(root=root)
