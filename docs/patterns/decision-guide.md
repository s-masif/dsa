# 37.4 A decision guide

*Patterns · about 30 minutes · builds on [37.1](../patterns/reading-clues.md), [37.3](../patterns/catalogue.md)*

The catalogue in lesson 37.3 is organised by topic. In an interview, you start from the other end: you have a problem, not a topic. This lesson turns the catalogue
round into a series of questions:

1. Start at the input.
2. Follow the branch that matches. You will usually reach two or three candidate patterns in under a minute.
3. Then check each candidate's conditions against the problem. (Lesson [37.5](../patterns/look-alikes.md) shows why that check matters.)

The guide is a starting point, not a machine. Some problems combine two patterns (a heap inside a BFS, binary search over a greedy check). Those show up as two
branches that both seem to fit.

## The first question: what goes in?

```mermaid
flowchart TB
  Q["What goes in?"] --> A["Array or string"]
  Q --> G["Grid"]
  Q --> L["Linked list"]
  Q --> T["Tree"]
  Q --> E["Edges, pairs, dependencies"]
  Q --> I["Intervals"]
  Q --> N["A single number n"]
  Q --> D["A series of calls"]
```

Each box has its own list below.

## Array or string

Ask these in order, and stop at the first yes.

1. **Does it ask for all subsets, combinations or arrangements?** Backtracking ([16.1](../recursion/backtracking-subsets.md), [16.2](../recursion/backtracking-permutations.md)). If n is around 30 to 40, meet in the middle ([16.3](../recursion/meet-in-the-middle.md)).
2. **Is it about a contiguous piece (subarray or substring)?**
    - Fixed length k → fixed window ([7.1](../core/sliding-window-fixed.md)).
    - Longest or shortest with a condition that only gets worse as the window grows → variable window ([7.2](../core/sliding-window-variable.md)).
    - Count of subarrays with a sum, or negative numbers involved → prefix sums with a hash map ([8.2](../core/prefix-sums-hash-map.md)).
    - Best sum or product ending somewhere → running state, Kadane ([9.1](../core/kadane.md)).
    - Many range-sum questions → prefix sums ([8.1](../core/prefix-sums.md)); with updates in between → Fenwick or segment tree ([32.1](../extended/range-queries.md)).
3. **Is it about a subsequence (order kept, gaps allowed)?** Usually DP: LIS ([28.3](../dp/lis.md)) for "increasing", two-string DP ([28.1](../dp/dp-2d.md)) for comparing two sequences.
4. **Is the array sorted, or would sorting help?** Pairs or triples → two pointers ([6.1](../core/two-pointers-ends.md)). A position or a value → binary search ([12.1](../core/binary-search.md), [12.2](../core/bounds.md)).
   Neighbours being related → sort first ([13.1](../core/sorting-as-a-tool.md)).
5. **Is it about the next or previous greater or smaller element?** Monotonic stack ([10.3](../core/monotonic-stack.md)). For every window's maximum → monotonic deque ([10.4](../core/monotonic-deque.md)).
6. **"Have I seen this before?" or counting frequencies?** Hash map or Counter ([5.1](../core/hash-maps.md), [5.2](../core/counting.md)). Values in [1, n] with O(1) memory → index as a hash ([6.3](../core/cyclic-sort.md)).
7. **Top k, k-th largest?** Heap of size k ([19.2](../trees/heap-patterns.md)) or quickselect ([15.3](../recursion/quicksort.md)).
8. **Minimise the maximum or maximise the minimum, or "smallest x such that ..."?** Binary search on the answer ([12.3](../core/binary-search-answer.md)).
9. **Number of ways, or the best total over choices that depend on earlier choices?** DP ([27.3](../dp/dp-1d.md), [28.2](../dp/knapsack.md)).
10. **A local choice you can prove is safe?** Greedy ([26.1](../dp/greedy.md)), but check it against a small brute force first.

## Grid

- **Count or measure regions** (islands, areas) → DFS or BFS from each unvisited cell ([21.2](../graphs/bfs-dfs.md)).
- **Fewest steps** → BFS; several starts → multi-source BFS ([21.2](../graphs/bfs-dfs.md)). Some moves free and some cost 1 → 0-1 BFS ([24.2](../graphs/zero-one-bfs.md)). Different costs → Dijkstra ([24.1](../graphs/dijkstra.md)).
- **Number of paths or best path moving only right and down** → grid DP ([28.1](../dp/dp-2d.md)).
- **Rotate, spiral, transpose** → index arithmetic ([4.1](../core/arrays.md)).
- **Find a word or place items under rules** → backtracking ([16.2](../recursion/backtracking-permutations.md)).

## Linked list

- **Reverse or re-link** → dummy node and pointer surgery ([11.2](../core/linked-list-techniques.md)).
- **Middle, cycle, n-th from the end** → fast and slow pointers ([11.2](../core/linked-list-techniques.md)).
- **Merge several sorted lists** → a heap ([19.2](../trees/heap-patterns.md)).

## Tree

- **A value computed from children** (height, sums, balanced, diameter) → DFS that returns a value ([17.3](../trees/tree-recursion.md)).
- **Anything "by level"** → BFS ([17.2](../trees/breadth-first.md)).
- **A binary search tree** → use the order: in-order is sorted ([18.1](../trees/binary-search-trees.md)).
- **Many ancestor or path questions** → binary lifting ([33.2](../extended/binary-lifting.md)).
- **Choose nodes with a rule between parent and child** → DP on trees ([29.1](../dp/advanced-dp.md)).

## Edges, pairs, dependencies

- **An order that respects dependencies, or a cycle in a directed graph** → topological sort ([22.1](../graphs/topological-sort.md)).
- **Groups that merge, connectivity, a redundant edge** → Union-Find ([23.1](../graphs/union-find.md)) or DFS ([21.2](../graphs/bfs-dfs.md)).
- **Shortest path:** equal costs → BFS; non-negative weights → Dijkstra; at most k edges or negative weights → Bellman–Ford ([24.3](../graphs/bellman-ford-floyd.md)); all pairs, small n → Floyd–Warshall ([24.3](../graphs/bellman-ford-floyd.md)).
- **Connect everything as cheaply as possible** → minimum spanning tree ([25.1](../graphs/minimum-spanning-trees.md)).

## Intervals

- **Merge or insert** → sort by start ([13.2](../core/intervals.md)).
- **Most overlapping at once, rooms needed** → sort and a heap of end times, or a sweep ([13.2](../core/intervals.md)).
- **Remove the fewest to make them disjoint** → greedy by end time ([26.1](../dp/greedy.md)).
- **Many range updates with range questions in between** → lazy segment tree ([32.2](../extended/lazy-segment-tree.md)).

## A single number n

- **n up to about 10⁴ to 10⁶, and the answer for n builds on smaller n** → DP over 0..n ([27.3](../dp/dp-1d.md)).
- **n up to 10⁹ or more, counting numbers with a digit property** → digit DP ([29.3](../dp/digit-dp.md)).
- **n up to 10⁹, "find the smallest x such that"** → binary search ([12.3](../core/binary-search-answer.md)).
- **Primes, divisors, gcd, powers** → number theory ([34.1](../extended/number-theory-randomness.md)).
- **Two players taking turns** → game DP, and try small cases by hand first ([29.2](../dp/game-theory.md)).

## A series of calls

Write down every operation and the speed it needs, then pick a structure for each and connect them. Recent use → a linked list with a hash map (LRU, [35.1](../extended/design-problems.md)).
Random choice with O(1) removal → a list plus an index map ([35.1](../extended/design-problems.md)). Smallest or largest so far → a heap ([19.1](../trees/heaps.md)). Prefix questions → a trie ([20.1](../trees/tries.md)).

## Check yourself

??? question "Input: an array with negative numbers. Question: how many subarrays sum to k? Walk the guide."
    Array → contiguous → a count with negative numbers → prefix sums with a hash map (lesson 8.2). That is Subarray Sum Equals K (560).

??? question "Input: a grid of 0s and 1s, where moving into a 1 costs one removal. Question: fewest removals to reach the corner?"
    Grid → fewest steps, but some moves are free and some cost 1 → 0-1 BFS (lesson 24.2). That is Minimum Obstacle Removal to Reach Corner (2290).

??? question "Input: a list of words in an alien language's sorted order. Question: the order of its letters."
    Pairs of adjacent words give 'letter a comes before letter b' edges → an order that respects dependencies → topological sort (lesson 22.1). That is Alien
    Dictionary (269).

<div class="done-box" data-lesson="37.4"></div>
