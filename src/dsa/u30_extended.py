"""Lessons 30.1-35.1: extended topics."""
import random
from bisect import bisect_left, bisect_right
from collections import OrderedDict, defaultdict
from itertools import accumulate


# ---------------------------------------------------------------- 30.1 bits

# --8<-- [start:popcount]
def count_set_bits(x: int) -> int:
    """Number of 1 bits in x >= 0. Each step clears the lowest set bit."""
    count = 0
    while x:
        x &= x - 1
        count += 1
    return count
# --8<-- [end:popcount]


# --8<-- [start:counting-bits]
def bits_up_to(n: int) -> list[int]:
    """ones[i] = number of 1 bits in i, for i = 0..n, in O(n)."""
    ones = [0] * (n + 1)
    for i in range(1, n + 1):
        ones[i] = ones[i >> 1] + (i & 1)  # i without its last bit, plus that bit
    return ones
# --8<-- [end:counting-bits]


# --8<-- [start:missing]
def missing_number(nums: list[int]) -> int:
    """nums holds n distinct values from 0..n with one missing."""
    x = len(nums)
    for i, v in enumerate(nums):
        x ^= i ^ v  # every present value cancels with its index
    return x
# --8<-- [end:missing]


# --8<-- [start:add-32]
def add_32bit(a: int, b: int) -> int:
    """a + b without + or -, as 32-bit two's complement (as Java/C++ would compute)."""
    MASK, MAX = 0xFFFFFFFF, 0x7FFFFFFF
    a, b = a & MASK, b & MASK
    while b:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK  # sum without carries, and the carries
    return a if a <= MAX else ~(a ^ MASK)  # turn the 32-bit pattern back into a Python int
# --8<-- [end:add-32]


# ---------------------------------------------------------------- 31.1 strings

# --8<-- [start:rabin-karp]
def find_all_rabin_karp(text: str, pattern: str) -> list[int]:
    m, n = len(pattern), len(text)
    if m == 0 or m > n:
        return [] if m else list(range(n + 1))
    BASE, MOD = 911382323, (1 << 61) - 1
    high = pow(BASE, m - 1, MOD)  # weight of the character leaving the window
    hp = ht = 0
    for i in range(m):
        hp = (hp * BASE + ord(pattern[i])) % MOD
        ht = (ht * BASE + ord(text[i])) % MOD
    found = []
    for i in range(n - m + 1):
        if ht == hp and text[i:i + m] == pattern:  # confirm: equal hashes can collide
            found.append(i)
        if i + m < n:  # roll: remove text[i], add text[i + m]
            ht = ((ht - ord(text[i]) * high) * BASE + ord(text[i + m])) % MOD
    return found
# --8<-- [end:rabin-karp]


# --8<-- [start:kmp]
def prefix_function(s: str) -> list[int]:
    """pi[i] = length of the longest proper prefix of s[:i+1] that is also its suffix."""
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k and s[i] != s[k]:
            k = pi[k - 1]  # fall back to the next shorter border
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def find_all_kmp(text: str, pattern: str) -> list[int]:
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    found, k = [], 0
    for i, ch in enumerate(text):
        while k and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == len(pattern):
            found.append(i - k + 1)
            k = pi[k - 1]  # keep going: matches may overlap
    return found
# --8<-- [end:kmp]


# --8<-- [start:z]
def z_function(s: str) -> list[int]:
    """z[i] = length of the longest common prefix of s and s[i:] (z[0] = 0 by convention)."""
    n = len(s)
    z = [0] * n
    left = right = 0  # s[left:right] is the rightmost match of a prefix found so far
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])  # reuse what we know inside the box
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
    return z
# --8<-- [end:z]


# ---------------------------------------------------------------- 32.1 range queries

# --8<-- [start:fenwick]
class Fenwick:
    """Point updates and prefix sums in O(log n). Positions are 0-based outside, 1-based inside."""

    def __init__(self, n: int) -> None:
        self.tree = [0] * (n + 1)

    def add(self, i: int, delta: int) -> None:
        i += 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i  # move to the next node responsible for i

    def prefix_sum(self, i: int) -> int:
        """Sum of positions 0..i-1."""
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i  # drop the lowest set bit
        return total

    def range_sum(self, left: int, right: int) -> int:
        """Sum of positions left..right inclusive."""
        return self.prefix_sum(right + 1) - self.prefix_sum(left)
# --8<-- [end:fenwick]


# --8<-- [start:segment-tree]
class SegmentTree:
    """Point assignment and range minimum in O(log n), iterative (bottom-up) version."""

    def __init__(self, values: list[int]) -> None:
        self.n = len(values)
        self.t = [float("inf")] * (2 * self.n)
        self.t[self.n:] = values  # leaves at n..2n-1
        for i in range(self.n - 1, 0, -1):
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])

    def set(self, i: int, value: int) -> None:
        i += self.n
        self.t[i] = value
        while i > 1:
            i //= 2
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])

    def query(self, left: int, right: int) -> int:
        """Minimum of positions left..right inclusive."""
        best = float("inf")
        lo, hi = left + self.n, right + self.n + 1  # half-open [lo, hi) over leaves
        while lo < hi:
            if lo & 1:  # lo is a right child: take it and move right
                best = min(best, self.t[lo])
                lo += 1
            if hi & 1:  # the node just left of hi lies inside the range: take it
                hi -= 1
                best = min(best, self.t[hi])
            lo //= 2
            hi //= 2
        return best
# --8<-- [end:segment-tree]


# --8<-- [start:sparse-table]
def build_sparse_table(values: list[int]) -> list[list[int]]:
    """table[k][i] = min of values[i : i + 2^k]. Build O(n log n); no updates allowed."""
    table = [values[:]]
    k = 1
    while (1 << k) <= len(values):
        prev, half = table[-1], 1 << (k - 1)
        table.append([min(prev[i], prev[i + half]) for i in range(len(values) - (1 << k) + 1)])
        k += 1
    return table


def sparse_min(table: list[list[int]], left: int, right: int) -> int:
    k = (right - left + 1).bit_length() - 1  # largest power of two that fits
    return min(table[k][left], table[k][right - (1 << k) + 1])  # two overlapping blocks
# --8<-- [end:sparse-table]


# ---------------------------------------------------------------- 33.1 advanced graphs

# --8<-- [start:scc]
def strongly_connected_components(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Kosaraju: order nodes by DFS finish time, then search the reversed graph in reverse finish order."""
    graph, reverse = defaultdict(list), defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        reverse[v].append(u)
    seen, order = [False] * n, []
    for s in range(n):  # pass 1: finish order (iterative DFS)
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, iter(graph[s]))]
        while stack:
            u, it = stack[-1]
            v = next(it, None)
            if v is None:
                order.append(u)
                stack.pop()
            elif not seen[v]:
                seen[v] = True
                stack.append((v, iter(graph[v])))
    comp = [-1] * n
    components = []
    for s in reversed(order):  # pass 2: each search in the reversed graph is one SCC
        if comp[s] != -1:
            continue
        comp[s] = len(components)
        members, stack = [], [s]
        while stack:
            u = stack.pop()
            members.append(u)
            for v in reverse[u]:
                if comp[v] == -1:
                    comp[v] = comp[s]
                    stack.append(v)
        components.append(members)
    return components
# --8<-- [end:scc]


# --8<-- [start:bridges]
def bridges(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Edges whose removal disconnects the graph (Tarjan's low-link). Recursive: fine for small graphs."""
    graph = defaultdict(list)
    for idx, (u, v) in enumerate(edges):
        graph[u].append((v, idx))
        graph[v].append((u, idx))
    disc, low = [-1] * n, [0] * n  # discovery time; lowest time reachable from the subtree
    result, timer = [], [0]

    def dfs(u: int, parent_edge: int) -> None:
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v, idx in graph[u]:
            if idx == parent_edge:
                continue  # do not go straight back along the same edge
            if disc[v] == -1:
                dfs(v, idx)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:  # v's subtree cannot reach u or above without this edge
                    result.append(tuple(sorted(edges[idx])))
            else:
                low[u] = min(low[u], disc[v])

    for s in range(n):
        if disc[s] == -1:
            dfs(s, -1)
    return sorted(result)
# --8<-- [end:bridges]


# --8<-- [start:euler]
def eulerian_path(edges: list[tuple[str, str]], start: str) -> list[str]:
    """Hierholzer: walk until stuck, record nodes on the way back. Uses every directed edge once.

    Neighbours are visited in sorted order, giving the lexically smallest path (as in Reconstruct Itinerary).
    """
    graph = defaultdict(list)
    for u, v in sorted(edges, reverse=True):
        graph[u].append(v)  # reverse-sorted, so pop() gives the smallest
    path, stack = [], [start]
    while stack:
        while graph[stack[-1]]:
            stack.append(graph[stack[-1]].pop())
        path.append(stack.pop())  # stuck: this node is final at this position
    return path[::-1]
# --8<-- [end:euler]


# --8<-- [start:matching]
def max_bipartite_matching(left_size: int, adj: list[list[int]], right_size: int) -> int:
    """Kuhn's algorithm: try to find an augmenting path for each left node."""
    match_of_right = [-1] * right_size

    def try_assign(u: int, visited: list[bool]) -> bool:
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                # v is free, or the left node holding v can move elsewhere
                if match_of_right[v] == -1 or try_assign(match_of_right[v], visited):
                    match_of_right[v] = u
                    return True
        return False

    return sum(try_assign(u, [False] * right_size) for u in range(left_size))
# --8<-- [end:matching]


# ---------------------------------------------------------------- 34.1 number theory and randomness

# --8<-- [start:gcd]
def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b  # gcd(a, b) = gcd(b, a mod b)
    return abs(a)
# --8<-- [end:gcd]


# --8<-- [start:fast-pow]
def power_mod(base: int, exp: int, mod: int) -> int:
    """base ** exp % mod with O(log exp) multiplications (same as Python's pow(base, exp, mod))."""
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result % mod
# --8<-- [end:fast-pow]


# --8<-- [start:sieve]
def primes_up_to(n: int) -> list[int]:
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False][: n + 1]
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):  # smaller multiples were crossed out already
                is_prime[multiple] = False
        p += 1
    return [i for i in range(n + 1) if is_prime[i]]
# --8<-- [end:sieve]


# --8<-- [start:reservoir]
def reservoir_sample(stream, rng=random):
    """One item chosen uniformly from a stream of unknown length, using O(1) memory."""
    chosen = None
    for count, item in enumerate(stream, start=1):
        if rng.randrange(count) == 0:  # keep the new item with probability 1 / count
            chosen = item
    return chosen
# --8<-- [end:reservoir]


# --8<-- [start:weighted]
class WeightedPicker:
    """Pick index i with probability weights[i] / sum(weights), in O(log n) per pick."""

    def __init__(self, weights: list[int], rng=random) -> None:
        self.totals = list(accumulate(weights))  # prefix sums
        self.rng = rng

    def pick(self) -> int:
        target = self.rng.randrange(self.totals[-1])  # 0 .. total - 1
        return bisect_right(self.totals, target)  # first prefix total > target
# --8<-- [end:weighted]


# ---------------------------------------------------------------- 35.1 design

# --8<-- [start:lru-ordered]
class LRUCacheSimple:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.data = OrderedDict()  # keeps keys in order of last use

    def get(self, key: int) -> int:
        if key not in self.data:
            return -1
        self.data.move_to_end(key)  # now the most recently used
        return self.data[key]

    def put(self, key: int, value: int) -> None:
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)  # evict the least recently used
# --8<-- [end:lru-ordered]


# --8<-- [start:lru-manual]
class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=0, value=0) -> None:
        self.key, self.value = key, value
        self.prev = self.next = None


class LRUCache:
    """Hash map for O(1) lookup + doubly linked list for O(1) reordering."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.nodes = {}
        self.head, self.tail = _Node(), _Node()  # dummies: head.next is oldest, tail.prev newest
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node: _Node) -> None:
        node.prev.next, node.next.prev = node.next, node.prev

    def _append(self, node: _Node) -> None:  # insert just before tail = most recent
        node.prev, node.next = self.tail.prev, self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        node = self.nodes.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._append(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self._unlink(self.nodes[key])
        node = _Node(key, value)
        self.nodes[key] = node
        self._append(node)
        if len(self.nodes) > self.capacity:
            oldest = self.head.next
            self._unlink(oldest)
            del self.nodes[oldest.key]
# --8<-- [end:lru-manual]


# --8<-- [start:lfu]
class LFUCache:
    """Evict the least frequently used key; ties broken by least recently used."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.value, self.freq = {}, {}
        self.by_freq = defaultdict(OrderedDict)  # frequency -> keys in order of last use
        self.min_freq = 0

    def _touch(self, key: int) -> None:
        f = self.freq[key]
        del self.by_freq[f][key]
        if not self.by_freq[f]:
            del self.by_freq[f]
            if self.min_freq == f:
                self.min_freq = f + 1
        self.freq[key] = f + 1
        self.by_freq[f + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.value:
            return -1
        self._touch(key)
        return self.value[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.value:
            self.value[key] = value
            self._touch(key)
            return
        if len(self.value) == self.capacity:
            old, _ = self.by_freq[self.min_freq].popitem(last=False)
            if not self.by_freq[self.min_freq]:
                del self.by_freq[self.min_freq]
            del self.value[old], self.freq[old]
        self.value[key], self.freq[key] = value, 1
        self.by_freq[1][key] = None
        self.min_freq = 1
# --8<-- [end:lfu]
