"""LeetCode 662. Maximum Width of Binary Tree (Medium)
https://leetcode.com/problems/maximum-width-of-binary-tree/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def width_of_binary_tree(root: TreeNode | None) -> int:
    best = 0
    level = [(root, 0)] if root else []      # (node, its position if the level were full)
    while level:
        best = max(best, level[-1][1] - level[0][1] + 1)
        first = level[0][1]                  # renumber from 0 on each level so the numbers stay small
        nxt = []
        for node, pos in level:
            pos -= first
            if node.left:
                nxt.append((node.left, 2 * pos))
            if node.right:
                nxt.append((node.right, 2 * pos + 1))
        level = nxt
    return best


class Solution:
    def widthOfBinaryTree(self, root):
        return width_of_binary_tree(root=root)
