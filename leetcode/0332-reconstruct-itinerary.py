"""LeetCode 332. Reconstruct Itinerary (Hard)
https://leetcode.com/problems/reconstruct-itinerary/

Explained in lesson 33.1: https://s-masif.github.io/dsa/extended/advanced-graphs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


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


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    # Every ticket is a directed edge that must be used exactly once: an Eulerian path from "JFK",
    # visiting neighbours in alphabetical order to get the smallest itinerary.
    return eulerian_path([tuple(t) for t in tickets], "JFK")


class Solution:
    def findItinerary(self, tickets):
        return find_itinerary(tickets=tickets)
