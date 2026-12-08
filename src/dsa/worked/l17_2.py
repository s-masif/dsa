"""Lesson 17.2 worked problems: breadth-first traversal."""
from collections import deque

from dsa.u17_trees import TreeNode, level_order
from dsa.worked import lc
from dsa.worked._trees import random_tree


def _levels_by_depth(root):
    """Independent check: group a preorder walk by depth."""
    levels = []

    def walk(node, depth):
        if node is None:
            return
        if depth == len(levels):
            levels.append([])
        levels[depth].append(node.val)
        walk(node.left, depth + 1)
        walk(node.right, depth + 1)
    walk(root, 0)
    return levels


def _tree_gen(rng):
    return {"root": random_tree(rng, 12)}


lc(102, args={"root": "tree"}, brute=_levels_by_depth, gen=_tree_gen)(level_order)


# --8<-- [start:lc637]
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
# --8<-- [end:lc637]


def _avg_close(answer, root):
    want = [sum(level) / len(level) for level in _levels_by_depth(root)]
    return len(answer) == len(want) and all(abs(a - b) < 1e-5 for a, b in zip(answer, want))


lc(637, args={"root": "tree"}, compare="valid", brute=_avg_close,
   gen=lambda rng: {"root": random_tree(rng, 12)[:] or [0]})(average_of_levels)


# --8<-- [start:lc199]
def right_side_view(root: TreeNode | None) -> list[int]:
    view, queue = [], deque([root] if root else [])
    while queue:
        view.append(queue[-1].val)            # the last node of the level is the one you see from the right
        for _ in range(len(queue)):
            node = queue.popleft()
            queue.extend(child for child in (node.left, node.right) if child)
    return view
# --8<-- [end:lc199]


lc(199, args={"root": "tree"}, brute=lambda root: [lv[-1] for lv in _levels_by_depth(root)],
   gen=_tree_gen)(right_side_view)


# --8<-- [start:lc103]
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
# --8<-- [end:lc103]


lc(103, args={"root": "tree"},
   brute=lambda root: [lv if d % 2 == 0 else lv[::-1] for d, lv in enumerate(_levels_by_depth(root))],
   gen=_tree_gen)(zigzag_level_order)


# --8<-- [start:lc111]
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
# --8<-- [end:lc111]


def _min_depth_brute(root):
    if root is None:
        return 0
    kids = [c for c in (root.left, root.right) if c]
    return 1 + (min(_min_depth_brute(c) for c in kids) if kids else 0)


lc(111, args={"root": "tree"}, brute=_min_depth_brute, gen=_tree_gen)(min_depth)
