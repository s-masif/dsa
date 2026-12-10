"""LeetCode 207. Course Schedule (Medium)
https://leetcode.com/problems/course-schedule/

Explained in lesson 22.1: https://s-masif.github.io/dsa/graphs/topological-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def adjacency_list(n: int, edges: list[tuple[int, int]], directed: bool = False) -> list[list[int]]:
    """Nodes are 0..n-1. graph[u] lists the neighbours of u."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)  # an undirected edge goes both ways
    return graph


def has_directed_cycle(n: int, edges: list[tuple[int, int]]) -> bool:
    graph = adjacency_list(n, edges, directed=True)
    WHITE, GREY, BLACK = 0, 1, 2  # unvisited, on the current path, finished
    color = [WHITE] * n
    for start in range(n):
        if color[start] != WHITE:
            continue
        color[start] = GREY
        stack = [(start, iter(graph[start]))]
        while stack:
            u, neighbours = stack[-1]
            v = next(neighbours, None)
            if v is None:  # all neighbours explored
                color[u] = BLACK
                stack.pop()
            elif color[v] == GREY:
                return True  # an edge back to the current path: a cycle
            elif color[v] == WHITE:
                color[v] = GREY
                stack.append((v, iter(graph[v])))
    return False


def can_finish(numCourses: int, prerequisites: list[list[int]]) -> bool:  # noqa: N803
    # [a, b] means "b before a", which is the edge b -> a
    return not has_directed_cycle(numCourses, [(b, a) for a, b in prerequisites])


class Solution:
    def canFinish(self, numCourses, prerequisites):
        return can_finish(numCourses=numCourses, prerequisites=prerequisites)
