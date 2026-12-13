# Part V review

*Core · several sessions · builds on Parts II to V*

The problems here don't say "graph". Recognising the graph inside a problem, deciding what the nodes and edges are, and then picking the
right search is the skill this review practises. Work as in the [Part II review](../core/part-2-review.md): the routine first, then the
technique and the reason it fits, and only then the hint.

## From clues to techniques

| If the problem says or implies… | First try | Lesson |
| --- | --- | --- |
| grid of cells, islands, regions, flood fill | DFS/BFS on the grid | [21.2](bfs-dfs.md) |
| fewest moves / steps / transformations | BFS | [21.2](bfs-dfs.md) |
| spreading from several places at once | Multi-source BFS | [21.2](bfs-dfs.md) |
| prerequisites, ordering, "is it possible to finish" | Topological sort / cycle check | [22.1](topological-sort.md) |
| groups that merge, "redundant connection", accounts sharing a key | Union-Find | [23.1](union-find.md) |
| cheapest / fastest route, non-negative weights | Dijkstra | [24.1](dijkstra.md) |
| route with at most k edges, negative weights | Bellman–Ford | [24.3](bellman-ford-floyd.md) |
| connect everything as cheaply as possible | Minimum spanning tree | [25.1](minimum-spanning-trees.md) |

### Questions that separate look-alikes

- *What are the nodes?* Often not given: cells, words, states. Decide nodes and edges before choosing an algorithm.
- *BFS or Dijkstra?* Are all steps equally expensive? BFS. Different costs? Dijkstra.
- *Union-Find or DFS for components?* Edges arriving over time, or only connectivity questions: Union-Find. Need the
  actual paths or distances: DFS/BFS.

## Mixed practice

--8<-- "practice-V.R.md"

<div class="done-box" data-lesson="V.R"></div>
