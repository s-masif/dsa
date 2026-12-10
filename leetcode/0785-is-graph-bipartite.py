"""LeetCode 785. Is Graph Bipartite? (Medium)
https://leetcode.com/problems/is-graph-bipartite/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def is_bipartite(graph: list[list[int]]) -> bool:
    color = [-1] * len(graph)                # -1 = not reached yet; otherwise side 0 or side 1
    for start in range(len(graph)):          # the graph may be in several pieces
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]  # neighbours go on the other side
                    queue.append(v)
                elif color[v] == color[u]:
                    return False             # an edge inside one side: impossible
    return True


class Solution:
    def isBipartite(self, graph):
        return is_bipartite(graph=graph)
