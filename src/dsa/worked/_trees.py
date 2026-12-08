"""Helpers for testing tree problems: random trees in LeetCode's level-order list format."""
from collections import deque

from dsa.u17_trees import TreeNode


def to_level_list(root):
    """LeetCode's level-order list, with None for missing children and no trailing Nones."""
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q.append(node.left)
        q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def random_tree(rng, n_max=9, values=range(-5, 6), distinct=False):
    """A random binary tree as a level-order list (possibly empty)."""
    n = rng.randint(0, n_max)
    if n == 0:
        return []
    pool = rng.sample(list(values), n) if distinct else [rng.choice(list(values)) for _ in range(n)]
    root = TreeNode(pool[0])
    nodes = [root]
    for v in pool[1:]:
        while True:
            parent = rng.choice(nodes)
            side = rng.choice(("left", "right"))
            if getattr(parent, side) is None:
                child = TreeNode(v)
                setattr(parent, side, child)
                nodes.append(child)
                break
    return to_level_list(root)


def random_bst(rng, n_max=9, values=range(0, 30)):
    """A random binary search tree (distinct values) as a level-order list."""
    n = rng.randint(0, n_max)
    root = None
    for v in rng.sample(list(values), n):
        node, parent = root, None
        while node:
            parent, node = node, (node.left if v < node.val else node.right)
        if parent is None:
            root = TreeNode(v)
        elif v < parent.val:
            parent.left = TreeNode(v)
        else:
            parent.right = TreeNode(v)
    return to_level_list(root)
