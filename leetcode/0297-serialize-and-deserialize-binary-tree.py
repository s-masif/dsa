"""LeetCode 297. Serialize and Deserialize Binary Tree (Hard)
https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Explained in lesson 17.1: https://s-masif.github.io/dsa/trees/binary-trees/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines TreeNode itself, so the file doesn't.
"""


def preorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    out.append(node.val)  # node first
    preorder(node.left, out)
    preorder(node.right, out)


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        parts = []

        def write(node):
            if node is None:
                parts.append("#")          # mark missing children, so the shape can be rebuilt
                return
            parts.append(str(node.val))    # preorder: node, then left subtree, then right subtree
            write(node.left)
            write(node.right)

        write(root)
        return ",".join(parts)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))

        def read():
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = read()             # the same order as writing: left subtree first
            node.right = read()
            return node

        return read()
