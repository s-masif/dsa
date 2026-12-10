"""LeetCode 450. Delete Node in a BST (Medium)
https://leetcode.com/problems/delete-node-in-a-bst/

Explained in lesson 18.1: https://s-masif.github.io/dsa/trees/binary-search-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def delete_node(root: TreeNode | None, key: int) -> TreeNode | None:
    if root is None:
        return None                               # key isn't in the tree
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:                                         # this is the node to delete
        if root.left is None:
            return root.right                     # zero or one child: let the child take its place
        if root.right is None:
            return root.left
        successor = root.right                    # two children: the next larger value is the
        while successor.left:                     # leftmost node of the right subtree
            successor = successor.left
        root.val = successor.val                  # copy it here...
        root.right = delete_node(root.right, successor.val)   # ...and delete it from the right subtree
    return root


class Solution:
    def deleteNode(self, root, key):
        return delete_node(root=root, key=key)
