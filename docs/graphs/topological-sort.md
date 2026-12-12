# 22.1 Topological sort and cycle detection

*Core · about 70 minutes · builds on [21.1](graphs.md), [21.2](bfs-dfs.md)*

Getting dressed has rules: socks before shoes, underwear before trousers, shirt before tie. Within those rules there is some freedom. But some orders are
impossible: you cannot put shoes on before socks.

Other examples work in the same way:

- a university degree, with courses that have prerequisites;
- building software, where each part must be compiled after the parts that it depends on.

Each of these is a directed graph, with an edge u → v meaning "u must come before v". An order that respects every edge is called a *topological order*.

Two questions come up again and again with such graphs:

1. Give me a valid order.
2. Tell me whether one exists at all.

They are really the same question. An order exists exactly when the graph has no directed cycle. (A cycle would mean that something has to come before itself.)

This lesson gives two ways to answer both questions, one based on BFS and one on DFS. It also shows the many disguises of the problem.

## Kahn's algorithm: take whatever has nothing left to wait for

The number of edges that point *into* a node is its *in-degree*. For a course, that is the number of prerequisites that it still has.

1. A node with in-degree 0 has nothing to wait for. So it can go first.
2. When it is done, every node that it points to has one fewer prerequisite to wait for.
3. Any of those whose count drops to 0 is now ready too.

So keep a queue of ready nodes. Take them out one at a time, and reduce the counts of their successors.

```python
--8<-- "dsa/u21_graphs.py:kahn"
```

**This is a breadth-first search in which a node enters the queue only when *all* its predecessors are done.**

**Cycle detection comes free.** If the graph has a cycle, the nodes on the cycle all wait for each other. Their counts never reach 0, and they never come out. So the check
`len(order) == n` detects a cycle.

**Cost.** Every node and edge is handled once: **O(V + E)**.

Step through it on six nodes, with edges 0→2, 1→2, 2→3, 2→4, 3→5 and 4→5:

<div class="stepper" data-trace="kahn"></div>

## DFS colouring: is there an edge back into the current path?

The second method uses depth-first search with three colours:

| Colour | Meaning |
| --- | --- |
| *white* | not visited yet |
| *grey* | on the current path: its search has started, and has not finished yet |
| *black* | finished, with everything below it explored |

- **An edge to a *grey* node** leads back to a node on the current path. That closes a cycle.
- **An edge to a *black* node** is fine. That node was explored on another branch. Reaching it again only means that two paths lead to it.

```python
--8<-- "dsa/u21_graphs.py:dfs-cycle"
```

**This version keeps an explicit stack of pairs** (node, iterator over its neighbours). That is exactly what recursion does internally. So deep graphs do not hit the recursion
limit.

**As a bonus,** if you list the nodes in the order in which they turn black, and reverse that list, you also get a topological order.

Both methods are tested on 500 random directed graphs, including self-loops, against a brute-force reachability check. Every order produced is checked edge by edge.

### Why two colours aren't enough

A plain visited set, with only "seen" and "not seen", cannot tell an edge to the current path from an edge to an earlier, finished branch.

Take the graph 0 → 1, 0 → 2, 2 → 1:

1. The search visits 1 from 0, and finishes it.
2. Then it goes to 2, and sees 1 again.
3. With two colours, that looks like a cycle. With three, 1 is clearly a black node, and there is no cycle.

*Undirected* graphs are different. There, an edge to any visited node other than the one you just came from is a cycle. So two colours are enough, or you can use Union-Find
(lesson 23.1).

## The kinds of ordering problems

**Is there a valid order?** That is cycle detection. Course Schedule, below.

**Give a valid order.** Kahn's order, or the reversed finishing order. Course Schedule II, below. If the problem wants the *smallest* order in some sense, such as alphabetically
first, replace Kahn's queue with a heap.

**Which nodes are safe from cycles?** Sometimes the question is not about the whole graph, but about which nodes can never reach a cycle. Running Kahn's algorithm *backwards*, from
the nodes with no outgoing edges, answers it. Find Eventual Safe States, below.

**What can be built from what we have?** Recipes, build systems, spreadsheets with formulas. Start Kahn's algorithm from the things that are already available, and see what becomes
ready. Find All Possible Recipes, below.

**Hidden orders.**

- "Alien dictionary" problems give words sorted in an unknown alphabet. Each pair of neighbouring words shows one "letter x comes before letter y" edge. A topological sort recovers
  the alphabet.
- The longest path in a DAG, or the minimum number of semesters to finish all courses, is a topological order with a little dynamic programming on top (Part VI).

## Spotting it in a problem

**Look for:** "**prerequisite**", "**depends on**", "**must come before**", "**order of tasks**", "**build order**", "**schedule**", and questions that ask whether something is
"**possible**" with such rules.

Any time a problem describes one-way "before" relationships, draw the directed graph, and ask whether it has a cycle.

**Read carefully which way each edge points:** "a requires b" is the edge b → a.

## Worked problems

### LeetCode 207 · Course Schedule (Medium)

There are `numCourses` courses, numbered 0 to n − 1, and pairs `[a, b]` meaning "you must take b before a". Can you finish every course?

Draw the edge b → a for each pair. Then the question becomes "does this directed graph have no cycle?". Either method above answers it.

The only thing to get right is the direction of the edges. For this question, it does not matter, because reversing every edge keeps every cycle a cycle. It matters for the next
problem.

```python
--8<-- "dsa/worked/l22_1.py:lc207"
```

**Cost.** O(V + E) time and memory.

The tests compare it with NetworkX's own check for directed acyclic graphs.

### LeetCode 210 · Course Schedule II (Medium)

The same courses and pairs, but now return a valid order to take them in, or an empty list if it is impossible.

This is Kahn's algorithm, and now the edge direction matters. With b → a for "b before a", Kahn's algorithm puts b first. If you reverse it by mistake, you get a perfectly valid
order for the *wrong* rules: exactly backwards.

```python
--8<-- "dsa/worked/l22_1.py:lc210"
```

Many orders can be valid, and LeetCode accepts any of them. So our tests do not compare with one fixed order. They check that:

- the answer contains every course once;
- every prerequisite comes before the course that needs it;
- the answer is empty exactly when NetworkX finds a cycle.

### LeetCode 802 · Find Eventual Safe States (Medium)

`graph[i]` lists the nodes that node i points to. A node is *terminal* if it points nowhere. It is *safe* if every path that starts from it ends at a terminal node. Return all the safe
nodes, in increasing order.

**A node is unsafe exactly when some path from it can reach a cycle,** because then a walk could go round that cycle forever.

**A neat way to find the safe ones:**

- Terminal nodes are safe.
- A node is safe when *every* edge that leaves it leads to a safe node.

That is Kahn's algorithm with the edges reversed:

1. Count, for each node, how many of its outgoing edges are still unresolved.
2. Start from the terminal nodes.
3. Each time a node is found safe, reduce the counts of the nodes that point to it.
4. Nodes whose count never reaches 0 can reach a cycle.

```python
--8<-- "dsa/worked/l22_1.py:lc802"
```

**Cost.** O(V + E) time and memory.

The three-colour DFS also solves it: a node is safe if its search finishes without ever meeting a grey node.

The tests compare the answer with a NetworkX calculation. It finds every node on a cycle (using strongly connected components, lesson 33.1), and keeps the nodes that cannot reach any of
them.

### LeetCode 2115 · Find All Possible Recipes from Given Supplies (Medium)

You have a list of recipes, the ingredients that each one needs, and a list of supplies that you have in unlimited amounts. A recipe's ingredients can include other recipes. Return every
recipe that you can make, in any order.

This is "what can be built from what we have". It is Kahn's algorithm in a friendly story:

1. For each recipe, count how many of its ingredients are still missing.
2. For each item, remember which recipes use it.
3. Start a queue with the supplies.
4. Each item taken from the queue reduces the missing count of every recipe that uses it.
5. A recipe whose count reaches 0 can be made. So it joins the queue in turn, because it may be an ingredient of other recipes.

Recipes that depend on each other in a circle never reach 0. That is correct: you cannot make either one first.

```python
--8<-- "dsa/worked/l22_1.py:lc2115"
```

**Cost.** O(total number of ingredients listed + number of supplies).

The tests compare it with a slow method. That method keeps sweeping over all the recipes, making anything whose ingredients are available, until a sweep makes nothing new.

## Mistakes people make

1. **Using a plain visited set for directed cycles.** It reports cycles that are not there.
2. **Forgetting nodes with no edges.** They are left out of the order. Kahn's algorithm handles them naturally, because their in-degree is 0.
3. **Reversing the edge direction.** It gives orders that are exactly backwards.
4. **With DFS colouring, forgetting to make a node black when its search finishes.** It stays grey, so later branches that reach it wrongly report a cycle.

## Practice

--8<-- "practice-22.1.md"

## Check yourself

??? question "Edges 0 → 1, 1 → 2, 0 → 2. Give all topological orders."
    Only one: 0, 1, 2.

??? question "Why is a black node not a cycle signal in a directed graph?"
    A black node is fully explored, and it is not on the current path. So reaching it again means that two paths lead to it, not that the current path loops back on
    itself.

??? question "How does Kahn's algorithm detect a cycle?"
    Nodes on a cycle wait for each other. So their in-degree never reaches 0, and they never come out. Fewer than n nodes in the order means that there is a cycle.

## Follow-ups interviewers ask

??? question "How do you detect a cycle with DFS instead of Kahn's algorithm?"
    Colour nodes: unvisited, in progress, done. Reaching a node that is still in progress means a back edge, which is a cycle.

??? question "The order isn't unique. How do you return the smallest one in alphabetical order?"
    Use a min-heap instead of a queue in Kahn's algorithm. Then the smallest available node is always taken next.

??? question "How do you find the longest path in a DAG?"
    Process nodes in topological order, and relax each edge with max instead of min. It is O(V + E). In general graphs, the longest path is hard.
<div class="done-box" data-lesson="22.1"></div>
