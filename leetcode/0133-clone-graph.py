"""LeetCode 133. Clone Graph (Medium)
https://leetcode.com/problems/clone-graph/

Explained in lesson 21.2: https://s-masif.github.io/dsa/graphs/bfs-dfs/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines Node itself, so the file doesn't.
"""


from collections import deque


def clone_graph(node: Node | None) -> Node | None:
    if node is None:
        return None
    copies = {node: Node(node.val)}                  # original node -> its copy; also the visited set
    queue = deque([node])
    while queue:
        u = queue.popleft()
        for v in u.neighbors:
            if v not in copies:
                copies[v] = Node(v.val)              # first time we see v: make its copy and explore it later
                queue.append(v)
            copies[u].neighbors.append(copies[v])    # copy the edge u -> v
    return copies[node]


class Solution:
    def cloneGraph(self, node):
        return clone_graph(node=node)
