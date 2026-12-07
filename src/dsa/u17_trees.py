"""Lessons 17.1-17.3 and 18.1: binary trees and binary search trees."""
from __future__ import annotations

from collections import deque


# --8<-- [start:node]
class TreeNode:
    def __init__(self, val=0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right
# --8<-- [end:node]


# --8<-- [start:build]
def build(level_order: list) -> TreeNode | None:
    """Build a tree from LeetCode's level-order list, where None marks a missing child."""
    if not level_order or level_order[0] is None:
        return None
    root = TreeNode(level_order[0])
    queue = deque([root])
    i = 1
    while queue and i < len(level_order):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(level_order) and level_order[i] is not None:
                child = TreeNode(level_order[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root
# --8<-- [end:build]


# --8<-- [start:dfs-recursive]
def preorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    out.append(node.val)  # node first
    preorder(node.left, out)
    preorder(node.right, out)


def inorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.val)  # node between its subtrees
    inorder(node.right, out)


def postorder(node: TreeNode | None, out: list) -> None:
    if node is None:
        return
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.val)  # node last
# --8<-- [end:dfs-recursive]


# --8<-- [start:dfs-iterative]
def preorder_iterative(root: TreeNode | None) -> list:
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:  # push right first so left is processed first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def inorder_iterative(root: TreeNode | None) -> list:
    out, stack, node = [], [], root
    while stack or node:
        while node:  # go as far left as possible, remembering the path
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right  # then the right subtree
    return out
# --8<-- [end:dfs-iterative]


# --8<-- [start:bfs]
def level_order(root: TreeNode | None) -> list[list]:
    levels, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):  # exactly the nodes of the current level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels
# --8<-- [end:bfs]


def trace_traversal(values: list, order: str) -> dict:
    """Show the visiting order on the level-order array of a complete-ish tree."""
    root = build(values)
    index_of, q = {}, deque([(root, 0)])
    while q:  # positions of nodes in the level-order list
        node, i = q.popleft()
        if node:
            index_of[id(node)] = i
            q.append((node.left, 2 * i + 1))
            q.append((node.right, 2 * i + 2))
    seq = []
    {"pre": preorder, "in": inorder, "post": postorder}[order](root, seq)
    nodes = []

    def collect(n):
        if n is None:
            return
        if order == "pre":
            nodes.append(n)
        collect(n.left)
        if order == "in":
            nodes.append(n)
        collect(n.right)
        if order == "post":
            nodes.append(n)

    collect(root)
    steps, visited = [], []
    for n in nodes:
        visited.append(n.val)
        i = index_of[id(n)]
        steps.append({"highlight": {"tree (level order)": [i]}, "arrays": {"visited": visited[:]},
                      "note": f"Visit {n.val}."})
    name = {"pre": "Preorder: node, left, right", "in": "Inorder: left, node, right",
            "post": "Postorder: left, right, node"}[order]
    return {"caption": f"{name}. The tree is drawn as its level-order list (index i has children 2i+1, 2i+2).",
            "arrays": [{"name": "tree (level order)", "values": values}, {"name": "visited", "values": [],
                                                                         "showIndex": False}], "steps": steps}


# --8<-- [start:height]
def height(node: TreeNode | None) -> int:
    """Number of nodes on the longest root-to-leaf path (0 for an empty tree)."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))
# --8<-- [end:height]


# --8<-- [start:diameter]
def diameter(root: TreeNode | None) -> int:
    """Number of edges on the longest path between any two nodes."""
    best = 0

    def depth(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)  # longest path that bends at this node
        return 1 + max(left, right)  # what the parent can use: one branch only

    depth(root)
    return best
# --8<-- [end:diameter]


# --8<-- [start:balanced]
def is_balanced(root: TreeNode | None) -> bool:
    """Every node's two subtree heights differ by at most 1."""
    def check(node: TreeNode | None) -> int:
        """Height of the subtree, or -1 if it is unbalanced somewhere."""
        if node is None:
            return 0
        left = check(node.left)
        right = check(node.right)
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(root) >= 0
# --8<-- [end:balanced]


# --8<-- [start:path-sum]
def has_path_sum(node: TreeNode | None, target: int) -> bool:
    """Is there a root-to-leaf path whose values add up to target?"""
    if node is None:
        return False
    remaining = target - node.val  # pass information down
    if node.left is None and node.right is None:
        return remaining == 0
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)
# --8<-- [end:path-sum]


# --8<-- [start:lca]
def lowest_common_ancestor(root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:
    """Deepest node that has both p and q in its subtree (a node is in its own subtree)."""
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:  # p and q are on different sides
        return root
    return left or right
# --8<-- [end:lca]


# --8<-- [start:bst-search]
def bst_search(node: TreeNode | None, target) -> TreeNode | None:
    while node and node.val != target:
        node = node.left if target < node.val else node.right
    return node


def bst_insert(node: TreeNode | None, value) -> TreeNode:
    if node is None:
        return TreeNode(value)
    if value < node.val:
        node.left = bst_insert(node.left, value)
    else:
        node.right = bst_insert(node.right, value)
    return node
# --8<-- [end:bst-search]


# --8<-- [start:bst-validate]
def is_valid_bst(node: TreeNode | None, low=float("-inf"), high=float("inf")) -> bool:
    """Every value lies strictly between the bounds inherited from its ancestors."""
    if node is None:
        return True
    if not low < node.val < high:
        return False
    return is_valid_bst(node.left, low, node.val) and is_valid_bst(node.right, node.val, high)
# --8<-- [end:bst-validate]


# --8<-- [start:bst-kth]
def kth_smallest_bst(root: TreeNode | None, k: int):
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:  # inorder visits values in increasing order
            return node.val
        node = node.right
    return None
# --8<-- [end:bst-kth]


TRACES = {
    "tree-preorder": lambda: trace_traversal([1, 2, 3, 4, 5, 6, 7], "pre"),
    "tree-inorder": lambda: trace_traversal([1, 2, 3, 4, 5, 6, 7], "in"),
    "tree-postorder": lambda: trace_traversal([1, 2, 3, 4, 5, 6, 7], "post"),
}
