import random

from dsa.u17_trees import (TreeNode, bst_insert, bst_search, build, diameter, has_path_sum, height, inorder,
                           inorder_iterative, is_balanced, is_valid_bst, kth_smallest_bst, level_order,
                           lowest_common_ancestor, postorder, preorder, preorder_iterative, trace_traversal)

rng = random.Random(20)


def random_tree(n):
    """Random shape with values 0..n-1 assigned in insertion order."""
    if n == 0:
        return None, []
    nodes = [TreeNode(0)]
    for v in range(1, n):
        while True:
            parent = rng.choice(nodes)
            side = rng.choice(("left", "right"))
            if getattr(parent, side) is None:
                child = TreeNode(v)
                setattr(parent, side, child)
                nodes.append(child)
                break
    return nodes[0], nodes


def all_paths(node):
    if node is None:
        return []
    if not node.left and not node.right:
        return [[node.val]]
    return [[node.val] + p for p in all_paths(node.left) + all_paths(node.right)]


def depth_of(node):
    return 0 if node is None else 1 + max(depth_of(node.left), depth_of(node.right))


def test_build_and_traversals():
    root = build([1, 2, 3, 4, 5, None, 7])
    pre, ino, post = [], [], []
    preorder(root, pre), inorder(root, ino), postorder(root, post)
    assert pre == [1, 2, 4, 5, 3, 7] and ino == [4, 2, 5, 1, 3, 7] and post == [4, 5, 2, 7, 3, 1]
    assert level_order(root) == [[1], [2, 3], [4, 5, 7]]
    assert build([]) is None and level_order(None) == []
    for _ in range(500):
        r, _ = random_tree(rng.randint(0, 15))
        a, b = [], []
        preorder(r, a)
        inorder(r, b)
        assert preorder_iterative(r) == a and inorder_iterative(r) == b
        assert sum(len(l) for l in level_order(r)) == len(a)


def brute_diameter(nodes):
    # longest path = max over pairs of distance; compute via parent map BFS
    adj = {id(n): [] for n in nodes}
    for n in nodes:
        for c in (n.left, n.right):
            if c:
                adj[id(n)].append(id(c))
                adj[id(c)].append(id(n))
    best = 0
    for s in adj:
        dist, frontier = {s: 0}, [s]
        while frontier:
            nxt = []
            for u in frontier:
                for v in adj[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        nxt.append(v)
            frontier = nxt
        best = max(best, max(dist.values()))
    return best


def brute_balanced(n):
    if n is None:
        return True
    return abs(depth_of(n.left) - depth_of(n.right)) <= 1 and brute_balanced(n.left) and brute_balanced(n.right)


def test_tree_recursion_patterns():
    for _ in range(800):
        r, nodes = random_tree(rng.randint(0, 14))
        assert height(r) == depth_of(r)
        assert diameter(r) == (brute_diameter(nodes) if nodes else 0)
        assert is_balanced(r) == brute_balanced(r)
        t = rng.randint(0, 40)
        assert has_path_sum(r, t) == any(sum(p) == t for p in all_paths(r))
        if nodes:
            p, q = rng.choice(nodes), rng.choice(nodes)
            got = lowest_common_ancestor(r, p, q)

            def path_to(node, target, acc):
                if node is None:
                    return None
                acc = acc + [node]
                if node is target:
                    return acc
                return path_to(node.left, target, acc) or path_to(node.right, target, acc)
            pp, qq = path_to(r, p, []), path_to(r, q, [])
            common = [a for a, b in zip(pp, qq) if a is b]
            assert got is common[-1]


def test_bst():
    for _ in range(500):
        vals = rng.sample(range(100), rng.randint(0, 20))
        root = None
        for v in vals:
            root = bst_insert(root, v)
        out = []
        inorder(root, out)
        assert out == sorted(vals)
        assert is_valid_bst(root)
        for v in vals:
            assert bst_search(root, v).val == v
        assert bst_search(root, 1000) is None
        if vals:
            k = rng.randint(1, len(vals))
            assert kth_smallest_bst(root, k) == sorted(vals)[k - 1]
    # the classic trap: valid locally, invalid globally
    assert not is_valid_bst(build([5, 1, 6, None, None, 3, 7]))
    assert not is_valid_bst(build([2, 2, 2]))


def test_traces():
    t = trace_traversal([1, 2, 3, 4, 5, 6, 7], "in")
    assert t["steps"][-1]["arrays"]["visited"] == [4, 2, 5, 1, 6, 3, 7]
