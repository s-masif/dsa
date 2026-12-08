"""Lesson 18.1 worked problems: binary search trees."""
from dsa.u17_trees import TreeNode, bst_insert, bst_search, inorder, is_valid_bst, kth_smallest_bst
from dsa.worked import lc
from dsa.worked._trees import random_bst, random_tree


def _values(root):
    out = []
    inorder(root, out)
    return out


def search_bst(root: TreeNode | None, val: int) -> TreeNode | None:
    return bst_search(root, val)


def _search_brute(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node and node.val == val:
            return node
        if node:
            stack += [node.left, node.right]
    return None


lc(700, args={"root": "tree"}, result="tree", brute=_search_brute,
   gen=lambda rng: {"root": random_bst(rng) or [5], "val": rng.randint(0, 30)})(search_bst)


def insert_into_bst(root: TreeNode | None, val: int) -> TreeNode:
    return bst_insert(root, val)


def _insert_ok(answer, root, val):
    from dsa.worked._trees import to_level_list  # noqa: F401
    return is_valid_bst(answer) and _values(answer) == sorted(_values(root) + [val])


def _gen_insert(rng):
    tree = random_bst(rng)
    present = {v for v in tree if v is not None}
    return {"root": tree, "val": rng.choice([v for v in range(0, 31) if v not in present])}


lc(701, args={"root": "tree"}, compare="valid", brute=_insert_ok, gen=_gen_insert)(insert_into_bst)


def is_valid(root: TreeNode | None) -> bool:
    return is_valid_bst(root)


def _valid_brute(root):
    values = _values(root)
    return all(a < b for a, b in zip(values, values[1:]))


lc(98, args={"root": "tree"}, brute=_valid_brute,
   gen=lambda rng: {"root": (random_bst(rng) if rng.random() < 0.5 else random_tree(rng, 8)) or [1]})(is_valid)


def _gen_kth(rng):
    tree = random_bst(rng) or [3]
    return {"root": tree, "k": rng.randint(1, sum(v is not None for v in tree))}


lc(230, args={"root": "tree"}, brute=lambda root, k: _values(root)[k - 1], gen=_gen_kth)(kth_smallest_bst)


# --8<-- [start:lc235]
def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    node = root
    while True:
        if p.val < node.val and q.val < node.val:
            node = node.left          # both are smaller: the split point is further left
        elif p.val > node.val and q.val > node.val:
            node = node.right         # both are larger: further right
        else:
            return node               # they split here (or one of them is this node)
# --8<-- [end:lc235]


def lca_bst_by_values(root: TreeNode, p: int, q: int) -> int:
    """Test adapter: LeetCode's examples give p and q as values."""
    return lowest_common_ancestor_bst(root, TreeNode(p), TreeNode(q)).val


def _lca_bst_brute(root, p, q):
    def path(v):
        out, node = [], root
        while node:
            out.append(node.val)
            if node.val == v:
                return out
            node = node.left if v < node.val else node.right
    a, b = path(p), path(q)
    return [x for x, y in zip(a, b) if x == y][-1]


def _gen_lca(rng):
    while True:
        tree = random_bst(rng)
        values = [v for v in tree if v is not None]
        if len(values) >= 2:
            p, q = rng.sample(values, 2)
            return {"root": tree, "p": p, "q": q}


lc(235, args={"root": "tree"}, brute=_lca_bst_brute, gen=_gen_lca)(lca_bst_by_values)


# --8<-- [start:lc450]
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
# --8<-- [end:lc450]


def _delete_ok(answer, root, key):
    before = _values(root)
    expected = [v for v in before if v != key]
    return is_valid_bst(answer) and _values(answer) == expected


def _gen_delete(rng):
    tree = random_bst(rng)
    values = [v for v in tree if v is not None]
    key = rng.choice(values) if values and rng.random() < 0.8 else rng.randint(0, 30)
    return {"root": tree, "key": key}


def delete_node_checked(root: TreeNode | None, key: int) -> TreeNode | None:
    return delete_node(root, key)


lc(450, args={"root": "tree"}, compare="valid", brute=_delete_ok, gen=_gen_delete)(delete_node_checked)
