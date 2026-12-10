# Glossary

*Reference · look things up as you need them*

Short, plain definitions of the terms used across the handbook, in alphabetical order. Each entry links to the lesson where the idea is
explained properly. If a word in a lesson stops you, look here first.

**Adjacency list.** A way to store a graph: for each node, a list of its neighbours. The usual choice for interviews. [21.1](../graphs/graphs.md)

**Amortized cost.** The average cost per operation over a long run of operations, even if a few single operations are expensive. Appending to a
Python list is amortized O(1). [2.3](../foundations/cases-and-amortized.md)

**Ancestor.** In a rooted tree, any node on the path from a node up to the root (its parent, its parent's parent, and so on). [17.1](../trees/binary-trees.md), [33.2](../extended/binary-lifting.md)

**Backtracking.** Building candidate solutions one choice at a time, and undoing the last choice to try the next one. [16.1](../recursion/backtracking-subsets.md)

**BFS (breadth-first search).** Visiting nodes in order of distance from the start, level by level, using a queue. [17.2](../trees/breadth-first.md), [21.2](../graphs/bfs-dfs.md)

**Big-O.** An upper bound on how the cost grows with the input size, ignoring constant factors. O(n) means "at most proportional to n". [2.2](../foundations/big-o.md)

**Binary search.** Finding a position in sorted data (or a boundary between "no" and "yes") by halving the range each step. O(log n). [12.1](../core/binary-search.md)

**Binary tree.** A tree in which every node has at most two children, called left and right. [17.1](../trees/binary-trees.md)

**Bitmask.** An integer used as a set of small numbers: bit k is 1 if k is in the set. [3.4](../foundations/binary-and-bits.md), [29.1](../dp/advanced-dp.md)

**Brute force.** The most direct correct solution, usually trying everything. The starting point for finding a faster one. [0.2](../start/solving-unseen-problems.md)

**BST (binary search tree).** A binary tree where every node's left subtree holds smaller values and right subtree larger ones. [18.1](../trees/binary-search-trees.md)

**Call stack.** The stack of function calls that haven't finished yet. Recursion depth is limited by it. [14.1](../recursion/recursion.md)

**Cycle.** A path in a graph that returns to where it started. [22.1](../graphs/topological-sort.md), [23.1](../graphs/union-find.md)

**DAG (directed acyclic graph).** A directed graph with no cycles. Exactly the graphs that have a topological order. [22.1](../graphs/topological-sort.md)

**Deque.** A double-ended queue: fast to add or remove at both ends. `collections.deque` in Python. [10.2](../core/queues.md)

**DFS (depth-first search).** Going as deep as possible along one path before backing up, by recursion or with a stack. [17.1](../trees/binary-trees.md), [21.2](../graphs/bfs-dfs.md)

**Difference array.** A list recording changes at range boundaries (+v at the start, −v after the end), so that a running sum rebuilds the values. [8.3](../core/difference-arrays.md)

**Dijkstra's algorithm.** Shortest paths from one start when all edge weights are non-negative, settling the closest node first with a heap. [24.1](../graphs/dijkstra.md)

**Divide and conquer.** Splitting a problem into smaller parts, solving each, and combining the results. Merge sort is the classic example. [15.1](../recursion/merge-sort.md)

**Dummy node.** An extra node placed before the head of a linked list so the head needs no special handling. [11.2](../core/linked-list-techniques.md)

**Dynamic programming (DP).** Solving a problem by combining answers to smaller versions of it, each computed once and remembered. [27.1](../dp/memoization.md)

**Edge.** A connection between two nodes of a graph. It can have a direction and a weight. [21.1](../graphs/graphs.md)

**Exchange argument.** A way to prove a greedy choice is safe: show that swapping any other choice for the greedy one never makes the answer worse. [26.1](../dp/greedy.md)

**Fenwick tree (binary indexed tree).** A list-based structure for prefix sums with updates, both in O(log n). [32.1](../extended/range-queries.md)

**Greedy algorithm.** Making the choice that looks best right now, never reconsidering it. Correct only when it can be proved safe. [26.1](../dp/greedy.md)

**Hash map.** A structure that stores key–value pairs and finds a key in O(1) on average. `dict` in Python. [5.1](../core/hash-maps.md)

**Heap.** A tree kept in a list, where the smallest item (in a min-heap) is always at the top. Push and pop are O(log n). [19.1](../trees/heaps.md)

**In place.** Changing the input directly, using only O(1) extra memory. [6.2](../core/two-pointers-same-direction.md)

**In-order traversal.** Visiting a binary tree's left subtree, then the node, then the right subtree. Gives a BST's values in sorted order. [17.1](../trees/binary-trees.md), [18.1](../trees/binary-search-trees.md)

**Invariant.** A statement that stays true every time a loop goes round. The tool for proving a loop correct. [3.3](../foundations/invariants-and-induction.md)

**Lazy propagation.** In a segment tree, storing a pending range update at a node and passing it to the children only when needed. [32.2](../extended/lazy-segment-tree.md)

**LCA (lowest common ancestor).** The deepest node that is an ancestor of both of two given nodes. [17.3](../trees/tree-recursion.md), [33.2](../extended/binary-lifting.md)

**Leaf.** A tree node with no children. [17.1](../trees/binary-trees.md)

**Memoization.** Remembering the result of a function call so the same call is never computed twice. Top-down DP. [27.1](../dp/memoization.md)

**Minimax.** Choosing moves in a two-player game assuming the opponent always answers with their best move. [29.2](../dp/game-theory.md)

**Monotonic stack.** A stack whose items stay in increasing (or decreasing) order; each new item pops the items it beats. [10.3](../core/monotonic-stack.md)

**Multi-source BFS.** BFS that starts from several nodes at once, by putting all of them in the queue first. [21.2](../graphs/bfs-dfs.md)

**Node.** An item in a linked list, tree or graph. Also called a vertex in a graph. [11.1](../core/linked-lists.md), [21.1](../graphs/graphs.md)

**Offline queries.** Answering all queries after reading them, in whatever order is convenient, then reporting answers in the original order. [19.2](../trees/heap-patterns.md)

**Pointer.** In this handbook, usually an index into a list (two pointers), or a reference to a node (linked lists). [6.1](../core/two-pointers-ends.md), [11.1](../core/linked-lists.md)

**Prefix sum.** The total of the first i items. Any range sum is a difference of two prefix sums. [8.1](../core/prefix-sums.md)

**Priority queue.** A collection where you can always remove the item with the highest priority next. Usually built with a heap. [19.1](../trees/heaps.md)

**Pruning.** Stopping a branch of a search early because it can't lead to a valid or better answer. [16.2](../recursion/backtracking-permutations.md)

**Quickselect.** Finding the k-th smallest item by partitioning around a pivot and recursing into one side. O(n) on average. [15.3](../recursion/quicksort.md)

**Recurrence.** An equation that defines a value, or a running time, in terms of smaller cases, like T(n) = 2T(n/2) + n. [15.2](../recursion/master-theorem.md)

**Recursion.** A function that calls itself on a smaller version of its input, with a base case that stops it. [14.1](../recursion/recursion.md)

**Relaxation.** Improving a node's best-known distance through a neighbour: if dist[u] + w < dist[v], update dist[v]. [24.1](../graphs/dijkstra.md), [24.3](../graphs/bellman-ford-floyd.md)

**Rolling hash.** A hash of a window of text that can be updated in O(1) when the window slides by one character. [31.1](../extended/string-matching.md)

**Segment tree.** A tree over ranges of a list, where each node stores an answer (sum, minimum, ...) for its range. Range queries and updates in O(log n). [32.1](../extended/range-queries.md)

**Sentinel.** A special value, like infinity or −1, that stands for "nothing yet" or "not found" and simplifies the code. [0.2](../start/solving-unseen-problems.md)

**Sliding window.** A contiguous range of a list that moves along it, updated in O(1) per step instead of being recomputed. [7.1](../core/sliding-window-fixed.md), [7.2](../core/sliding-window-variable.md)

**Space complexity.** How much extra memory an algorithm uses as the input grows. [2.2](../foundations/big-o.md)

**Stable sort.** A sort that keeps equal items in their original order. Python's sort is stable. [13.1](../core/sorting-as-a-tool.md)

**State.** In DP or search, the information that completely describes a sub-problem or a position. [27.1](../dp/memoization.md)

**Subarray, substring.** A contiguous piece of a list or a string. [7.1](../core/sliding-window-fixed.md)

**Subsequence.** Items taken in their original order, with gaps allowed. [28.1](../dp/dp-2d.md), [28.3](../dp/lis.md)

**Subset.** Any selection of items, in any order, with no repeats. [16.1](../recursion/backtracking-subsets.md)

**Tabulation.** Filling a table of DP answers from the smallest cases up, with loops instead of recursion. Bottom-up DP. [27.2](../dp/tabulation.md)

**Time complexity.** How the running time grows as the input grows, written in big-O. [2.2](../foundations/big-o.md)

**Topological sort.** An order of a directed graph's nodes in which every edge goes from earlier to later. [22.1](../graphs/topological-sort.md)

**Trie.** A tree of characters where each path from the root spells a prefix. [20.1](../trees/tries.md)

**Two pointers.** Two indices moving through a list, from both ends or in the same direction, to avoid nested loops. [6.1](../core/two-pointers-ends.md), [6.2](../core/two-pointers-same-direction.md)

**Union-Find (disjoint set union).** A structure that tracks which items are in the same group, with near-constant-time merge and find. [23.1](../graphs/union-find.md)

**Weighted graph.** A graph whose edges carry numbers, such as distances or costs. [24.1](../graphs/dijkstra.md)

<div class="done-box" data-lesson="glossary"></div>
