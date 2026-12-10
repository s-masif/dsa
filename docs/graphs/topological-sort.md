# 22.1 Topological sort and cycle detection

*Core · about 70 minutes · builds on [21.1](graphs.md), [21.2](bfs-dfs.md)*

Getting dressed has rules. Socks before shoes, underwear before trousers, shirt before tie. Within those rules there's some freedom,
but some orders are impossible: you can't put shoes on before socks. A university degree works the same way, with courses that have
prerequisites, and so does building software, where each part must be compiled after the parts it depends on. Each of these is a
directed graph with an edge u → v meaning "u must come before v". An order that respects every edge is called a *topological order*.

Two questions come up again and again with such graphs: give me a valid order, and tell me whether one exists at all. They're really
the same question, because an order exists exactly when the graph has no directed cycle. A cycle would mean something has to come
before itself. This lesson gives two ways to answer both questions, one based on BFS and one on DFS, and shows the many disguises the
problem wears.

## Kahn's algorithm: take whatever has nothing left to wait for

Call the number of edges pointing *into* a node its *in-degree*. For a course, that's the number of prerequisites it still has. A node
with in-degree 0 has nothing to wait for, so it can go first. Once it's done, every node it points to has one fewer prerequisite to wait
for. Any of those whose count drops to 0 is now ready too. Keep a queue of ready nodes, take them out one at a time, and reduce the
counts of their successors.

```python
--8<-- "dsa/u21_graphs.py:kahn"
```

This is a breadth-first search in which a node enters the queue only when *all* its predecessors are done. If the graph has a cycle, the
nodes on the cycle all wait for each other, their counts never reach 0, and they never come out. So the check `len(order) == n` detects a
cycle for free. Every node and edge is handled once: **O(V + E)**.

Step through it on six nodes with edges 0→2, 1→2, 2→3, 2→4, 3→5 and 4→5:

<div class="stepper" data-trace="kahn"></div>

## DFS colouring: is there an edge back into the current path?

The second method uses depth-first search with three colours. A *white* node hasn't been visited. A *grey* node is on the current path:
its search has started and not yet finished. A *black* node is finished, with everything below it explored.

If the search follows an edge to a *grey* node, it has found an edge leading back to a node on the current path, which closes a cycle. An
edge to a *black* node is fine: that node was explored on another branch, and reaching it again only means two paths lead to it.

```python
--8<-- "dsa/u21_graphs.py:dfs-cycle"
```

This version keeps an explicit stack of pairs (node, iterator over its neighbours), which is exactly what recursion does internally, so deep
graphs don't hit the recursion limit. As a bonus, listing nodes in the order they turn black, and reversing that list, also gives a
topological order. Both methods are tested on 500 random directed graphs, including self-loops, against a brute-force reachability check,
and every order produced is checked edge by edge.

### Why two colours aren't enough

A plain visited set, with only "seen" and "not seen", can't tell an edge to the current path from an edge to an earlier, finished branch. In
the graph 0 → 1, 0 → 2, 2 → 1, the search visits 1 from 0, finishes it, then goes to 2 and sees 1 again. With two colours that looks like a
cycle; with three it's clearly a black node, and there's no cycle. *Undirected* graphs are different: there, an edge to any visited node other
than the one you just came from is a cycle, so two colours are enough, or you can use Union-Find (lesson 23.1).

## The kinds of ordering problems

**Is there a valid order?** That's cycle detection. Course Schedule below.

**Give a valid order.** Kahn's order or the reversed finishing order. Course Schedule II below. If the problem wants the *smallest* order in
some sense, such as alphabetically first, replace Kahn's queue with a heap.

**Which nodes are safe from cycles?** Sometimes the question isn't about the whole graph but about which nodes can never reach a cycle. Running
Kahn's algorithm *backwards*, from the nodes with no outgoing edges, answers it. Find Eventual Safe States below.

**What can be built from what we have?** Recipes, build systems, spreadsheets with formulas. Start Kahn's algorithm from the things already
available and see what becomes ready. Find All Possible Recipes below.

**Hidden orders.** "Alien dictionary" problems give words sorted in an unknown alphabet; each pair of neighbouring words reveals one "letter x
comes before letter y" edge, and a topological sort recovers the alphabet. Longest path in a DAG, or the minimum number of semesters to finish all
courses, is a topological order with a little dynamic programming on top (Part VI).

## Spotting it in a problem

Look for "**prerequisite**", "**depends on**", "**must come before**", "**order of tasks**", "**build order**", "**schedule**", and for questions
asking whether something is "**possible**" given such rules. Any time a problem describes one-way "before" relationships, draw the directed graph
and ask whether it has a cycle. And read carefully which way each edge points: "a requires b" is the edge b → a.

## Worked problems

### LeetCode 207 · Course Schedule (Medium)

There are `numCourses` courses, numbered 0 to n − 1, and pairs `[a, b]` meaning "you must take b before a". Can you finish every course?

Draw the edge b → a for each pair, and the question becomes "does this directed graph have no cycle?". Either method above answers it. The only
thing to get right is the direction of the edges, and for this question it happens not to matter, because reversing every edge keeps every cycle a
cycle. It matters for the next problem.

```python
--8<-- "dsa/worked/l22_1.py:lc207"
```

O(V + E) time and memory. The tests compare it with NetworkX's own check for directed acyclic graphs.

### LeetCode 210 · Course Schedule II (Medium)

Same courses and pairs, but now return a valid order to take them in, or an empty list if it's impossible.

This is Kahn's algorithm, and now the edge direction matters: with b → a for "b before a", Kahn's algorithm puts b first. Reverse it by mistake and
you get a perfectly valid order for the *wrong* rules, exactly backwards.

```python
--8<-- "dsa/worked/l22_1.py:lc210"
```

Many orders can be valid, and LeetCode accepts any of them, so our tests don't compare with one fixed order. They check that the answer contains
every course once and that every prerequisite comes before the course that needs it, and that the answer is empty exactly when NetworkX finds a cycle.

### LeetCode 802 · Find Eventual Safe States (Medium)

`graph[i]` lists the nodes that node i points to. A node is *terminal* if it points nowhere, and *safe* if every path starting from it ends at a terminal
node. Return all the safe nodes, in increasing order.

A node is unsafe exactly when some path from it can reach a cycle, because then a walk could go round that cycle forever. Here's a neat way to find the
safe ones. Terminal nodes are safe. A node is safe once *every* edge leaving it leads to a safe node. That's Kahn's algorithm with the edges reversed: count,
for each node, how many of its outgoing edges are still unresolved; start from the terminal nodes; and each time a node is found safe, reduce the counts of
the nodes that point to it. Nodes whose count never reaches 0 can reach a cycle.

```python
--8<-- "dsa/worked/l22_1.py:lc802"
```

O(V + E) time and memory. The three-colour DFS also solves it: a node is safe if its search finishes without ever meeting a grey node. The tests compare the
answer with a NetworkX computation that finds every node on a cycle (using strongly connected components, lesson 33.1) and keeps the nodes that can't reach
any of them.

### LeetCode 2115 · Find All Possible Recipes from Given Supplies (Medium)

You have a list of recipes, the ingredients each one needs, and a list of supplies you have in unlimited amounts. A recipe's ingredients can include other
recipes. Return every recipe you can make, in any order.

This is "what can be built from what we have", and it's Kahn's algorithm in a friendly story. For each recipe, count how many of its ingredients are still
missing, and for each item, remember which recipes use it. Start a queue with the supplies. Each item taken from the queue reduces the missing count of every
recipe that uses it, and a recipe whose count reaches 0 can be made, so it joins the queue in turn, since it may be an ingredient of other recipes. Recipes
that depend on each other in a circle never reach 0, which is correct: you can't make either one first.

```python
--8<-- "dsa/worked/l22_1.py:lc2115"
```

The time is O(total number of ingredients listed + number of supplies). The tests compare it with a slow method that keeps sweeping over all the recipes, making
anything whose ingredients are available, until a sweep makes nothing new.

## Mistakes people make

Using a plain visited set for directed cycles reports cycles that aren't there. Forgetting nodes with no edges leaves them out of the order; Kahn's algorithm
handles them naturally because their in-degree is 0. Reversing the edge direction gives orders that are exactly backwards. And with DFS colouring, forgetting to
turn a node black when its search finishes leaves it grey, so later branches reaching it wrongly report a cycle.

## Practice

--8<-- "practice-22.1.md"

## Check yourself

??? question "Edges 0 → 1, 1 → 2, 0 → 2. Give all topological orders."
    Only one: 0, 1, 2.

??? question "Why is a black node not a cycle signal in a directed graph?"
    A black node is fully explored and isn't on the current path, so reaching it again means two paths lead to it, not that the current path loops back
    on itself.

??? question "How does Kahn's algorithm detect a cycle?"
    Nodes on a cycle wait for each other, so their in-degree never reaches 0 and they never come out. Fewer than n nodes in the order means there is a
    cycle.

## Follow-ups interviewers ask

??? question "How do you detect a cycle with DFS instead of Kahn's algorithm?"
    Colour nodes: unvisited, in progress, done. Reaching a node that's still in progress means a back edge, which is a cycle.

??? question "The order isn't unique. How do you return the smallest one in alphabetical order?"
    Use a min-heap instead of a queue in Kahn's algorithm, so the smallest available node is always taken next.

??? question "How do you find the longest path in a DAG?"
    Process nodes in topological order and relax each edge with max instead of min. It's O(V + E); in general graphs, longest path is hard.
<div class="done-box" data-lesson="22.1"></div>
