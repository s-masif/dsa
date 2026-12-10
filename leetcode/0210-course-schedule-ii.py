"""LeetCode 210. Course Schedule II (Medium)
https://leetcode.com/problems/course-schedule-ii/

Explained in lesson 22.1: https://s-masif.github.io/dsa/graphs/topological-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def adjacency_list(n: int, edges: list[tuple[int, int]], directed: bool = False) -> list[list[int]]:
    """Nodes are 0..n-1. graph[u] lists the neighbours of u."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)  # an undirected edge goes both ways
    return graph


def topological_order(n: int, edges: list[tuple[int, int]]) -> list[int] | None:
    """Order nodes so every edge u -> v has u first. None if there is a cycle."""
    graph = adjacency_list(n, edges, directed=True)
    indegree = [0] * n
    for u, v in edges:
        indegree[v] += 1
    ready = deque(u for u in range(n) if indegree[u] == 0)  # nothing must come before these
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1  # u is done, one requirement of v is met
            if indegree[v] == 0:
                ready.append(v)
    return order if len(order) == n else None  # leftovers are stuck in a cycle


def find_order(numCourses: int, prerequisites: list[list[int]]) -> list[int]:  # noqa: N803
    order = topological_order(numCourses, [(b, a) for a, b in prerequisites])
    return order if order is not None else []    # no valid order: return an empty list


class Solution:
    def findOrder(self, numCourses, prerequisites):
        return find_order(numCourses=numCourses, prerequisites=prerequisites)
