"""Lesson 17.3 worked problems: tree recursion patterns."""
import itertools

from dsa.u17_trees import TreeNode, diameter, has_path_sum, height, inorder, is_balanced, lowest_common_ancestor, preorder
from dsa.worked import lc
from dsa.worked._trees import random_tree, to_level_list


def _gen(rng, n=10, values=range(-5, 6)):
    return {"root": random_tree(rng, n, values)}


def _paths(root):
    """Every root-to-leaf path, as lists of nodes (independent helper for brute forces)."""
    if root is None:
        return []
    if root.left is None and root.right is None:
        return [[root]]
    return [[root] + p for child in (root.left, root.right) for p in _paths(child)]


def _all_nodes(root):
    return [] if root is None else [root] + _all_nodes(root.left) + _all_nodes(root.right)


def max_depth(root: TreeNode | None) -> int:
    return height(root)


lc(104, args={"root": "tree"}, brute=lambda root: max((len(p) for p in _paths(root)), default=0),
   gen=_gen)(max_depth)


def path_sum_exists(root: TreeNode | None, targetSum: int) -> bool:  # noqa: N803
    return has_path_sum(root, targetSum)


lc(112, args={"root": "tree"},
   brute=lambda root, targetSum: any(sum(n.val for n in p) == targetSum for p in _paths(root)),  # noqa: N803
   gen=lambda rng: {**_gen(rng), "targetSum": rng.randint(-8, 8)})(path_sum_exists)


def _depth(node):
    return 0 if node is None else 1 + max(_depth(node.left), _depth(node.right))


def _diameter_brute(root):
    return max((_depth(n.left) + _depth(n.right) for n in _all_nodes(root)), default=0)


lc(543, args={"root": "tree"}, brute=_diameter_brute, gen=_gen)(diameter)

lc(110, args={"root": "tree"},
   brute=lambda root: all(abs(_depth(n.left) - _depth(n.right)) <= 1 for n in _all_nodes(root)),
   gen=_gen)(is_balanced)


def lca_by_values(root: TreeNode | None, p: int, q: int) -> int:
    """Test adapter: LeetCode's examples give p and q as values; the function works on nodes."""
    nodes = {n.val: n for n in _all_nodes(root)}
    return lowest_common_ancestor(root, nodes[p], nodes[q]).val


def _lca_brute(root, p, q):
    def path_to(target, node, acc):
        if node is None:
            return None
        if node.val == target:
            return acc + [node.val]
        return path_to(target, node.left, acc + [node.val]) or path_to(target, node.right, acc + [node.val])
    a, b = path_to(p, root, []), path_to(q, root, [])
    return [x for x, y in zip(a, b) if x == y][-1]


def _gen_lca(rng):
    while True:
        tree = random_tree(rng, 10, range(0, 30), distinct=True)
        values = [v for v in tree if v is not None]
        if len(values) >= 2:
            p, q = rng.sample(values, 2)
            return {"root": tree, "p": p, "q": q}


lc(236, args={"root": "tree"}, brute=_lca_brute, gen=_gen_lca)(lca_by_values)


# --8<-- [start:lc101]
def is_symmetric(root: TreeNode | None) -> bool:
    def mirror(a: TreeNode | None, b: TreeNode | None) -> bool:
        if a is None or b is None:
            return a is b
        # outer pair and inner pair must both mirror each other
        return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)
    return mirror(root.left, root.right) if root else True
# --8<-- [end:lc101]


def _symmetric_brute(root):
    levels, layer = [], [root]
    while any(layer):
        values = [n.val if n else None for n in layer]
        if values != values[::-1]:
            return False
        layer = [c for n in layer for c in ((n.left, n.right) if n else (None, None))]
    return True


lc(101, args={"root": "tree"}, brute=_symmetric_brute,
   gen=lambda rng: (lambda t: {"root": t or [1]})(random_tree(rng, 7, range(1, 3))))(is_symmetric)


# --8<-- [start:lc1448]
def good_nodes(root: TreeNode) -> int:
    def count(node: TreeNode | None, highest: int) -> int:   # highest = largest value on the path above
        if node is None:
            return 0
        good = 1 if node.val >= highest else 0
        highest = max(highest, node.val)                    # pass the updated maximum down to both children
        return good + count(node.left, highest) + count(node.right, highest)
    return count(root, root.val)
# --8<-- [end:lc1448]


def _good_brute(root):
    good = set()
    for path in _paths(root):
        best = float("-inf")
        for n in path:
            if n.val >= best:
                good.add(id(n))
            best = max(best, n.val)
    return len(good)


lc(1448, args={"root": "tree"}, brute=_good_brute,
   gen=lambda rng: (lambda t: {"root": t or [0]})(random_tree(rng, 10)))(good_nodes)


# --8<-- [start:lc124]
def max_path_sum(root: TreeNode) -> int:
    best = root.val

    def gain(node: TreeNode | None) -> int:
        """Largest sum of a path that starts at `node` and goes down one side: what the parent may extend."""
        nonlocal best
        if node is None:
            return 0
        left = max(gain(node.left), 0)            # a branch with a negative sum is better left out
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)  # record: the best path that bends at this node
        return node.val + max(left, right)        # return: only one branch can continue upwards

    gain(root)
    return best
# --8<-- [end:lc124]


def _max_path_brute(root):
    nodes = _all_nodes(root)
    parent = {}
    for n in nodes:
        for c in (n.left, n.right):
            if c:
                parent[id(c)] = n

    def ancestors(n):
        out = [n]
        while id(out[-1]) in parent:
            out.append(parent[id(out[-1])])
        return out

    best = float("-inf")
    for a, b in itertools.combinations_with_replacement(nodes, 2):  # every path is determined by its two ends
        up_a, up_b = ancestors(a), ancestors(b)
        ids_b = {id(x) for x in up_b}
        meet = next(x for x in up_a if id(x) in ids_b)
        path = up_a[:up_a.index(meet) + 1] + up_b[:[id(x) for x in up_b].index(id(meet))]
        best = max(best, sum(x.val for x in path))
    return best


lc(124, args={"root": "tree"}, brute=_max_path_brute,
   gen=lambda rng: (lambda t: {"root": t or [-3]})(random_tree(rng, 9)))(max_path_sum)


# --8<-- [start:lc105]
def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    where = {v: i for i, v in enumerate(inorder)}   # values are distinct, so each has one inorder position
    next_root = iter(preorder)                      # preorder lists every subtree's root before the subtree

    def make(lo: int, hi: int) -> TreeNode | None:  # build the subtree whose inorder slice is inorder[lo:hi]
        if lo == hi:
            return None
        value = next(next_root)
        node = TreeNode(value)
        node.left = make(lo, where[value])          # inorder: left subtree, then the root, then the right
        node.right = make(where[value] + 1, hi)
        return node

    return make(0, len(inorder))
# --8<-- [end:lc105]


def _orders(level_list):
    from dsa.u17_trees import build
    root = build(level_list)
    pre, ino = [], []
    preorder(root, pre)
    inorder(root, ino)
    return {"preorder": pre, "inorder": ino}


def _build_by_slicing(preorder, inorder):
    """Independent check: the textbook version that slices the lists."""
    if not preorder:
        return None
    k = inorder.index(preorder[0])
    return TreeNode(preorder[0], _build_by_slicing(preorder[1:k + 1], inorder[:k]),
                    _build_by_slicing(preorder[k + 1:], inorder[k + 1:]))


lc(105, result="tree", brute=_build_by_slicing,
   gen=lambda rng: _orders(random_tree(rng, 10, range(-20, 21), distinct=True) or [7]))(build_tree)


assert to_level_list(build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
