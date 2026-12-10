# Reference notes

*Reference · read when needed*

These topics appear rarely in typical coding interviews. Three of them (digit DP, binary lifting, meet in the middle) now have full lessons. Each note says what the idea is, when it's used, and where to
read more. There's no code here; learn them only after the Core and Extended lessons.

## Suffix arrays and suffix automata

A **suffix array** lists the starting positions of all suffixes of a string in sorted order; with its companion LCP
array (longest common prefix of neighbours) it answers "longest repeated substring", "number of distinct substrings"
and fast pattern search. Built in O(n log n). A **suffix automaton** is a compact automaton recognising all substrings,
built in O(n). In interviews, rolling hash with binary search (lesson 31.1) usually suffices.
Further reading: CP-Algorithms, "Suffix Array" and "Suffix Automaton".

## Persistent data structures

Structures that keep every old version after updates, by copying only the O(log n) nodes on the changed path (for
example a persistent segment tree). Used for "k-th smallest in a range" offline queries. Rare outside competitive
programming.

## Maximum flow

Send as much as possible from a source to a sink through edges with capacities. Ford–Fulkerson / Edmonds–Karp repeatedly
find augmenting paths (BFS gives O(V · E²)); Dinic's algorithm is faster. Maximum bipartite matching (lesson 33.1) is a
special case, and the max-flow equals the minimum cut. Further reading: CLRS chapter on maximum flow; CP-Algorithms,
"Maximum flow".

## Digit DP

Count numbers up to N with a digit property ("no two equal adjacent digits", "digit sum k") with states (position,
tight bound flag, extra info). It's an application of lesson 27.1's state design to the digits of N. Now a full lesson:
[29.3](../dp/digit-dp.md).

## Manacher's algorithm

Finds the longest palindrome centred at every position in O(n) total, reusing information like the Z-function
(lesson 31.1). The O(n²) centre-expansion method is accepted in nearly every interview.

## Binary lifting

Precompute each node's 2ᵏ-th ancestor in a tree, so that k-th ancestor and lowest common ancestor queries take
O(log n). Useful when there are many LCA queries on a fixed tree. Now a full lesson: [33.2](../extended/binary-lifting.md).

## Offline queries

When all queries are known in advance, reorder them (by endpoint, by value) so a sweep with a Fenwick tree or
Union-Find answers them all, then report answers in the original order. Example: "for each query, how many values in a
range are ≤ x".

## Meet in the middle

Split a set of n ≤ 40 items into halves, enumerate the 2^(n/2) subsets of each half, sort one list, and combine with
binary search or two pointers. Turns 2⁴⁰ into about 2 × 2²⁰. Now a full lesson: [16.3](../recursion/meet-in-the-middle.md).

## Coordinate compression

When values are huge (up to 10⁹) but there are few of them, replace each value by its rank among the distinct values
(`sorted(set(values))` plus a dict or `bisect`). This lets Fenwick or segment trees index by rank.

<div class="done-box" data-lesson="ref"></div>
