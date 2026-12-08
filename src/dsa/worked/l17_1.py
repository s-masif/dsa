"""Lesson 17.1 worked problems: binary trees and depth-first traversal."""
from dsa.u17_trees import TreeNode, build, inorder, inorder_iterative, postorder, preorder, preorder_iterative
from dsa.worked import lc
from dsa.worked._trees import random_tree, to_level_list


def _tree_gen(rng):
    return {"root": random_tree(rng)}


def _recursive(order):
    def run(root):
        out = []
        order(root, out)
        return out
    return run


def preorder_traversal(root: TreeNode | None) -> list[int]:
    return preorder_iterative(root)


def inorder_traversal(root: TreeNode | None) -> list[int]:
    return inorder_iterative(root)


def postorder_traversal(root: TreeNode | None) -> list[int]:
    return _recursive(postorder)(root)


lc(144, args={"root": "tree"}, brute=_recursive(preorder), gen=_tree_gen)(preorder_traversal)
lc(94, args={"root": "tree"}, brute=_recursive(inorder), gen=_tree_gen)(inorder_traversal)


def _postorder_by_reversal(root):
    # independent check: postorder is the reverse of a "node, right, left" preorder
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        stack += [c for c in (node.left, node.right) if c]
    return out[::-1]


lc(145, args={"root": "tree"}, brute=_postorder_by_reversal, gen=_tree_gen)(postorder_traversal)


# --8<-- [start:lc226]
def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None
    # swap the children, after inverting each of them
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
# --8<-- [end:lc226]


def _mirror_brute(root):
    levels = to_level_list(root)
    # independent check: mirror by rebuilding level by level with reversed children
    from collections import deque
    if not levels:
        return None
    copy = build(levels)
    q = deque([copy])
    while q:
        node = q.popleft()
        node.left, node.right = node.right, node.left
        q += [c for c in (node.left, node.right) if c]
    return copy


lc(226, args={"root": "tree"}, result="tree", brute=_mirror_brute, gen=_tree_gen)(invert_tree)


# --8<-- [start:lc100]
def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None or q is None:
        return p is q                      # both missing: same; only one missing: different
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
# --8<-- [end:lc100]


def _gen_two_trees(rng):
    p = random_tree(rng, 5, range(0, 2))
    return {"p": p, "q": p[:] if rng.random() < 0.5 else random_tree(rng, 5, range(0, 2))}


lc(100, args={"p": "tree", "q": "tree"}, brute=lambda p, q: to_level_list(p) == to_level_list(q),
   gen=_gen_two_trees)(is_same_tree)


# --8<-- [start:lc297]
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
# --8<-- [end:lc297]


def codec_round_trip(root: TreeNode | None) -> TreeNode | None:
    codec = Codec()
    text = codec.serialize(root)
    assert isinstance(text, str)
    return Codec().deserialize(text)       # a fresh object: nothing may be kept between the two calls


lc(297, args={"root": "tree"}, result="tree", brute=lambda root: root,
   gen=lambda rng: {"root": random_tree(rng, 12, range(-1000, 1001))})(codec_round_trip)
