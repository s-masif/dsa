"""LeetCode 2097. Valid Arrangement of Pairs (Hard)
https://leetcode.com/problems/valid-arrangement-of-pairs/

Explained in lesson 33.1: https://s-masif.github.io/dsa/extended/advanced-graphs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter
from collections import defaultdict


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


def valid_arrangement(pairs: list[list[int]]) -> list[list[int]]:
    balance = Counter()                     # out-degree minus in-degree for every number
    for a, b in pairs:
        balance[a] += 1
        balance[b] -= 1
    # Start where one more edge leaves than arrives, if there is such a node; otherwise anywhere.
    start = next((v for v, d in balance.items() if d == 1), pairs[0][0])
    path = eulerian_path([tuple(p) for p in pairs], start)
    return [[a, b] for a, b in zip(path, path[1:])]


class Solution:
    def validArrangement(self, pairs):
        return valid_arrangement(pairs=pairs)
