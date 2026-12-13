# 23.1 Union-Find

*Core · about 55 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [21.2](bfs-dfs.md)*

Breadth-first and depth-first search can tell you which nodes of a graph belong together. But they work on a graph that is already complete.

Sometimes the connections arrive one at a time. After each one, you must answer: are these two things now in the same group? Did this new connection join two
separate groups, or was it redundant? Running a search again after every new edge costs O(V + E) each time, and that adds up quickly.

*Union-Find*, also called the *disjoint-set* structure, is built for exactly this situation:

- It keeps track of groups that only ever merge.
- It answers "same group?" in practically constant time.

It is a small piece of code with a surprisingly deep analysis. It is the engine behind Kruskal's minimum spanning tree algorithm (lesson 25.1), and behind many grouping problems.

## The idea: every group is a tree with a representative root

Give every item a *parent*.

- At the start, each item is its own parent: every item is a group of one.
- Following parents from any item leads to the *root* of its group. The root is the group's representative.
- Two items are in the same group exactly when they lead to the same root.

That gives the two operations their names:

- **`find(x)`** follows parents from x up to the root.
- **`union(a, b)`** finds the roots of a and b.
    - If they are different, it makes one root the parent of the other. That merges the two groups.
    - If the roots are the same, a and b were already together. `union` reports that by returning `False`.

<div class="stepper" data-trace="dsu"></div>

```python
--8<-- "dsa/u21_graphs.py:dsu"
```

### Two tricks that keep the trees flat

Done naively, the trees can grow into long chains, and `find` becomes slow. Two small methods prevent that:

- ***Union by size*** attaches the smaller tree under the larger one. Then an item's depth only grows when its group at least doubles in size. That can happen at most log₂ n times. So
  depths stay O(log n).
- ***Path compression*** makes every `find` leave the tree flatter than it found it. After finding the root, it goes back along the path, and points every node on it directly at the
  root. So later finds for any of them take one step.

**Cost.** With both methods, any sequence of m operations costs O(m · α(n)), where α is the *inverse Ackermann function*. It grows so slowly that it is at most 4 for any input size that
you could ever store. In practice, each operation is **nearly O(1) amortized**.

The tests compare the class's answers with BFS component counts on random graphs. A separate test checks that union by size really does attach the smaller tree under the larger.

## The kinds of Union-Find problems

**Connectivity as edges arrive.**

- "After each new road, how many separate regions are there?" Start with n groups, and subtract one for every `union` that returns `True`.
- "Are a and b connected yet?" is `find(a) == find(b)`.

**Cycle detection in an undirected graph.** An edge whose two ends already have the same root connects two items that were already connected. So it closes a cycle. That is what `union`
returning `False` means. Redundant Connection, below, is this kind. Kruskal's algorithm uses the same test to skip edges that would make a cycle.

**Grouping by "shares something".** Accounts that share an email, people who share a phone number, equations `a == b`. Each shared item is an edge, and the groups are the answer.
Accounts Merge and Satisfiability of Equality Equations, below, are this kind.

**Union-Find on grids.** Number each cell r × cols + c, and merge neighbouring land cells. The number of successful unions tells you how islands merge as land is added. That is the
efficient way to handle "islands after each new piece of land" questions.

**What Union-Find *cannot* do is split a group.** If edges are removed over time, you need a different method. Or you can process the removals in reverse, as additions; that is a classic
method.

## Spotting it in a problem

**Look for:**

- **groups** that **only merge**;
- connections that **arrive one at a time**;
- "**are these connected**", asked many times;
- "**redundant**" or "**extra**" edges in an undirected graph;
- items that belong together because they **share** something.

If the whole graph is given at once, and you only need the components once, BFS or DFS works just as well. Union-Find is best when the questions are mixed with the merges, or when its
short code is simply convenient.

## Worked problems

### LeetCode 684 · Redundant Connection (Medium)

A graph started as a tree with n nodes, numbered 1 to n. Then one extra edge was added. Given the n edges, return an edge whose removal leaves a tree. If there are several answers, return
the one that appears last in the input.

**The reasoning:**

1. The extra edge made exactly one cycle. Removing any edge of that cycle leaves a tree.
2. Process the edges in order with Union-Find. Each edge either joins two separate groups, or connects two items that are already in the same group. The second case means that it closes a
   cycle.
3. There is only one cycle. So the edge that closes it during this scan is the last edge of the cycle in the input order. That is exactly the answer that the problem asks for.

```python
--8<-- "dsa/worked/l23_1.py:lc684"
```

**Cost.** n edges, each with two finds that are nearly O(1): nearly O(n) in total.

The tests compare it with trying each edge from the last to the first, and checking with NetworkX whether removing it leaves a tree.

### LeetCode 990 · Satisfiability of Equality Equations (Medium)

You get equations like `"a==b"` and `"b!=c"` between single lowercase letters. Can you give each letter a whole-number value so that every equation holds?

**The equalities force letters into groups,** because equality spreads: if a == b and b == c, then a == c. **The inequalities only fail** when they separate two letters that the
equalities have forced into the same group.

1. Process all the `==` equations first, and merge their letters.
2. Then check each `!=` equation. If its two letters have the same root, the equations cannot all hold.

```python
--8<-- "dsa/worked/l23_1.py:lc990"
```

**The order is important.** Checking each `!=` as soon as you meet it would miss equalities that come later in the list and join the two letters.

**Cost.** With 26 letters, the work is O(number of equations).

The tests compare it with NetworkX's connected components over the equality edges.

### LeetCode 721 · Accounts Merge (Medium)

Each account is a name, followed by some email addresses. Two accounts belong to the same person if they share at least one email. (People with the same name may still be different
people.) Merge the accounts of each person. Return each merged account as the name, followed by its emails in sorted order.

**The groups are defined by sharing, which spreads.** If account 1 shares an email with account 2, and account 2 shares a different email with account 3, all three belong to one person.
That is Union-Find over the accounts:

1. Walk through every email, and remember the first account that listed it.
2. When an email has been seen before, merge the current account with that first owner.
3. At the end, collect each email under the root of its owner's group, and build the answer.

```python
--8<-- "dsa/worked/l23_1.py:lc721"
```

**Cost.** With E emails in total, the merging is nearly O(E). Sorting the emails of each group costs O(E log E) overall.

**Notice that we never merge by name.** Two different people called John stay separate unless they share an email. That is what the problem says.

The tests compare the result with the connected components of a graph that joins each account to its emails, built in NetworkX.

## Mistakes people make

1. **Making the new parent of `b` the item `a`, instead of a's *root*.** It corrupts the trees. Always link roots.
2. **Forgetting that `union` should report whether anything changed.** Then cycle detection is impossible.
3. **Skipping union by size and path compression.** That is fine for small inputs, but it can make long chains on large ones.
4. **In equation problems, checking inequalities before all the equalities are merged.** It gives wrong answers.
5. **Trying to use Union-Find when groups can split.** It does not work: it only merges.

## Practice

--8<-- "practice-23.1.md"

## Check yourself

??? question "In the visual, why does union(0, 2) do nothing?"
    0 and 2 were already joined through earlier unions (0–1, 2–3, 1–3). So they have the same root. Adding the edge 0–2 would close a cycle.

??? question "Why does union by size keep the trees shallow?"
    An item's depth only grows when its tree is attached under a tree at least as large. So its group at least doubles. That can happen at most log₂ n times.

??? question "How would you count components as edges arrive?"
    Start the count at n, and subtract one for every union that returns True, because only those merge two groups.

## Follow-ups interviewers ask

??? question "Why do you need both path compression and union by size?"
    Each one alone keeps trees short in practice. But together, they make each operation nearly O(1) (the inverse Ackermann function). That is the guarantee usually
    quoted.

??? question "Can Union-Find handle removing an edge?"
    No; it only merges. If edges are removed, process the operations in reverse, so that removals become additions. Or use a different structure.

??? question "How do you count the components at the end?"
    Keep a counter that starts at n, and drops by one on every union that actually merges two different groups.
<div class="done-box" data-lesson="23.1"></div>
