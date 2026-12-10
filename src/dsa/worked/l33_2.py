"""Lesson 33.2 worked problems: binary lifting and lowest common ancestors."""
from collections import Counter, deque

from dsa.u17_trees import TreeNode
from dsa.worked import lc
from dsa.worked._trees import random_tree


# --8<-- [start:lc1483]
class TreeAncestor:
    def __init__(self, n: int, parent: list[int]) -> None:
        # up[j][v] = the ancestor 2^j steps above v, or -1 if the tree isn't that tall
        self.up = [parent[:]]
        for _ in range(max(1, n.bit_length())):
            prev = self.up[-1]
            self.up.append([prev[prev[v]] if prev[v] != -1 else -1 for v in range(n)])  # two half-jumps

    def get_kth_ancestor(self, node: int, k: int) -> int:
        j = 0
        while k and node != -1:
            if k & 1:                      # write k in binary, and take one jump per 1 bit
                if j >= len(self.up):
                    return -1              # k is larger than any depth in the tree
                node = self.up[j][node]
            k >>= 1
            j += 1
        return node
# --8<-- [end:lc1483]


class _AncestorBrute:
    def __init__(self, n, parent):
        self.parent = parent

    def get_kth_ancestor(self, node, k):
        for _ in range(k):
            if node == -1:
                break
            node = self.parent[node]
        return node


def _gen_ancestor(rng):
    n = rng.randint(1, 30)
    parent = [-1] + [rng.randint(max(0, v - 3), v - 1) for v in range(1, n)]   # tall, thin trees
    ops, args = ["TreeAncestor"], [[n, parent]]
    for _ in range(rng.randint(1, 15)):
        ops.append("getKthAncestor")
        args.append([rng.randrange(n), rng.randint(1, n + 2)])
    return ops, args


lc(1483, compare="design", brute=_AncestorBrute, gen=_gen_ancestor)(TreeAncestor)


# --8<-- [start:lc1123]
def lca_deepest_leaves(root: TreeNode | None) -> TreeNode | None:
    def walk(node):
        """Return (height of this subtree, LCA of its deepest leaves)."""
        if node is None:
            return 0, None
        lh, lnode = walk(node.left)
        rh, rnode = walk(node.right)
        if lh > rh:
            return lh + 1, lnode           # all the deepest leaves are on the left
        if rh > lh:
            return rh + 1, rnode
        return lh + 1, node                # equally deep on both sides: this node joins them
    return walk(root)[1]
# --8<-- [end:lc1123]


def _deepest_lca_brute(root):
    if root is None:
        return None
    paths, stack = [], [(root, [root])]
    while stack:
        node, path = stack.pop()
        if not node.left and not node.right:
            paths.append(path)
        for child in (node.left, node.right):
            if child:
                stack.append((child, path + [child]))
    deepest = [p for p in paths if len(p) == max(map(len, paths))]
    answer = root
    for i in range(len(deepest[0])):         # the longest shared start of all the deepest paths
        if all(p[i] is deepest[0][i] for p in deepest):
            answer = deepest[0][i]
        else:
            break
    return answer


lc(1123, args={"root": "tree"}, result="tree", brute=_deepest_lca_brute,
   gen=lambda rng: {"root": random_tree(rng, 12, values=range(500), distinct=True) or [1]})(lca_deepest_leaves)


# --8<-- [start:lc2846]
def min_operations_queries(n: int, edges: list[list[int]], queries: list[list[int]]) -> list[int]:
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    # BFS from node 0: parent, depth, and count[v][w] = edges of weight w on the path root -> v
    parent, depth = [-1] * n, [0] * n
    count = [[0] * 27 for _ in range(n)]
    seen, queue = [False] * n, deque([0])
    seen[0] = True
    while queue:
        u = queue.popleft()
        for v, w in graph[u]:
            if not seen[v]:
                seen[v] = True
                parent[v], depth[v] = u, depth[u] + 1
                count[v] = count[u][:]
                count[v][w] += 1
                queue.append(v)
    # binary lifting table, as in Kth Ancestor
    levels = max(1, n.bit_length())
    up = [[p if p != -1 else 0 for p in parent]]       # the root's "parent" is itself
    for _ in range(1, levels):
        prev = up[-1]
        up.append([prev[prev[v]] for v in range(n)])

    def lca(a: int, b: int) -> int:
        if depth[a] < depth[b]:
            a, b = b, a
        diff = depth[a] - depth[b]
        for j in range(levels):                        # 1. lift the deeper node to the same depth
            if diff >> j & 1:
                a = up[j][a]
        if a == b:
            return a
        for j in reversed(range(levels)):              # 2. lift both while they stay different
            if up[j][a] != up[j][b]:
                a, b = up[j][a], up[j][b]
        return up[0][a]                                # now they are children of the answer

    answer = []
    for a, b in queries:
        c = lca(a, b)
        path_len = depth[a] + depth[b] - 2 * depth[c]
        keep = max(count[a][w] + count[b][w] - 2 * count[c][w] for w in range(1, 27))
        answer.append(path_len - keep)                 # change every edge except the most common weight
    return answer
# --8<-- [end:lc2846]


def _equilibrium_brute(n, edges, queries):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    out = []
    for a, b in queries:
        prev = {a: None}
        queue = deque([a])
        while queue:
            u = queue.popleft()
            for v, w in graph[u]:
                if v not in prev:
                    prev[v] = (u, w)
                    queue.append(v)
        weights, node = [], b
        while prev[node]:
            node, w = prev[node]
            weights.append(w)
        out.append(len(weights) - max(Counter(weights).values(), default=0))
    return out


def _gen_equilibrium(rng):
    n = rng.randint(1, 12)
    edges = [[rng.randrange(v), v, rng.randint(1, 4)] for v in range(1, n)]
    labels = list(range(n))
    rng.shuffle(labels)                                 # so node 0 isn't always the natural root
    edges = [[labels[u], labels[v], w] for u, v, w in edges]
    queries = [[rng.randrange(n), rng.randrange(n)] for _ in range(rng.randint(1, 6))]
    return {"n": n, "edges": edges, "queries": queries}


lc(2846, brute=_equilibrium_brute, gen=_gen_equilibrium)(min_operations_queries)
