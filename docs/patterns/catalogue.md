# 37.3 The pattern catalogue

*Patterns · reference · read a family at a time*

This page lists every pattern in the handbook in one place, in plain words. For each one, you get four things:

- the **clues** that usually point to it;
- the **idea**, in a sentence or two;
- the **lesson** that teaches it;
- a few **classic problems** to recognise it by.

Use it in two ways:

- **While learning:** read one family after you finish its lessons, and see how the patterns relate.
- **While practising:** when a problem feels unfamiliar, read the clues here quickly until one fits.

If you remember only a dozen patterns, make it these, because they cover most interview questions:

1. hashing;
2. two pointers;
3. sliding window;
4. prefix sums;
5. binary search (including on the answer);
6. monotonic stack;
7. BFS/DFS;
8. tree DFS that returns a value;
9. heap for top k;
10. backtracking;
11. topological sort;
12. one-dimensional DP.

## Arrays and strings

**Hash map lookup.** *Clues:* "find a pair", "seen before", "first repeated", any time you would search a list inside a loop. *Idea:* store what you have seen
in a dict or set so each lookup is O(1) instead of O(n). *Lesson:* [5.1](../core/hash-maps.md). *Classic:* [Two Sum (1)](../core/hash-maps.md), [Contains Duplicate (217)](../core/hash-maps.md), [Longest Consecutive Sequence (128)](../core/hash-maps.md).

**Counting.** *Clues:* anagrams, "same letters", frequencies, "most common". *Idea:* a `Counter` (or a list of 26) summarises a string or list; equal
summaries mean equal contents up to order. *Lesson:* [5.2](../core/counting.md). *Classic:* [Valid Anagram (242)](../core/counting.md), [Group Anagrams (49)](../core/counting.md), [Top K Frequent Elements (347)](../core/counting.md).

**Two pointers from both ends.** *Clues:* a sorted array, a pair or triple with a target sum, palindromes, "container". *Idea:* start at both ends and move
the pointer that cannot be part of a better answer. *Lesson:* [6.1](../core/two-pointers-ends.md). *Classic:* [Two Sum II - Input Array Is Sorted (167)](../core/two-pointers-ends.md), [3Sum (15)](../core/two-pointers-ends.md), [Container With Most Water (11)](../core/two-pointers-ends.md), [Trapping Rain Water (42)](../core/two-pointers-ends.md).

**Two pointers in the same direction.** *Clues:* "in place", remove or move items while keeping order. *Idea:* a read pointer scans everything, a write
pointer marks where the next kept item goes. *Lesson:* [6.2](../core/two-pointers-same-direction.md). *Classic:* [Remove Duplicates from Sorted Array (26)](../core/two-pointers-same-direction.md), [Move Zeroes (283)](../core/two-pointers-same-direction.md), [Sort Colors (75)](../core/two-pointers-same-direction.md).

**Index as a hash (cyclic sort).** *Clues:* values in [1, n], missing or duplicate numbers, O(1) extra memory. *Idea:* value v belongs at index v − 1;
put it there, or mark that seat. *Lesson:* [6.3](../core/cyclic-sort.md). *Classic:* [Find All Numbers Disappeared in an Array (448)](../core/cyclic-sort.md), [Find All Duplicates in an Array (442)](../core/cyclic-sort.md), [First Missing Positive (41)](../core/cyclic-sort.md).

**Fixed-size sliding window.** *Clues:* "every subarray of length k", "window of size k". *Idea:* slide the window one step, add the new item and remove the
old one, instead of recomputing. *Lesson:* [7.1](../core/sliding-window-fixed.md). *Classic:* [Maximum Average Subarray I (643)](../core/sliding-window-fixed.md), [Permutation in String (567)](../core/sliding-window-fixed.md), [Find All Anagrams in a String (438)](../core/sliding-window-fixed.md).

**Variable-size sliding window.** *Clues:* "longest/shortest substring or subarray such that ...", and the condition gets worse as the window grows.
*Idea:* grow the right end; when the window breaks the rule, shrink from the left until it is valid. *Lesson:* [7.2](../core/sliding-window-variable.md). *Classic:* [Longest Substring Without Repeating Characters (3)](../core/sliding-window-variable.md), [Minimum Size Subarray Sum (209)](../core/sliding-window-variable.md), [Longest Repeating Character Replacement (424)](../core/sliding-window-variable.md), [Minimum Window Substring (76)](../core/sliding-window-variable.md).

**Prefix sums.** *Clues:* many range-sum questions, "sum of positions i to j", "product except self". *Idea:* precompute running totals; any range is a
difference of two. *Lesson:* [8.1](../core/prefix-sums.md). *Classic:* [Range Sum Query - Immutable (303)](../core/prefix-sums.md), [Find Pivot Index (724)](../core/prefix-sums.md), [Product of Array Except Self (238)](../core/prefix-sums.md).

**Prefix sums with a hash map.** *Clues:* "number of subarrays with sum k", negative numbers, "divisible by k", "equal number of 0s and 1s". *Idea:* a subarray
sum is prefix[j] − prefix[i], so count earlier prefixes equal to prefix[j] − k. *Lesson:* [8.2](../core/prefix-sums-hash-map.md). *Classic:* [Subarray Sum Equals K (560)](../core/prefix-sums-hash-map.md), [Contiguous Array (525)](../core/prefix-sums-hash-map.md), [Subarray Sums Divisible by K (974)](../core/prefix-sums-hash-map.md).

**Difference array.** *Clues:* many "add v to every position from l to r", with questions only at the end. *Idea:* record +v at l and −v at r + 1, then one
running sum. *Lesson:* [8.3](../core/difference-arrays.md). *Classic:* [Corporate Flight Bookings (1109)](../core/difference-arrays.md), [Car Pooling (1094)](../core/difference-arrays.md).

**Running state (Kadane).** *Clues:* "maximum subarray", best so far ending here. *Idea:* carry the best answer ending at the current position and update it in
O(1). *Lesson:* [9.1](../core/kadane.md). *Classic:* [Maximum Subarray (53)](../core/kadane.md), [Maximum Product Subarray (152)](../core/kadane.md), [Best Time to Buy and Sell Stock (121)](../start/solving-unseen-problems.md).

**Index arithmetic on grids.** *Clues:* rotate, spiral, transpose a matrix. *Idea:* work out where cell (r, c) goes, or split the move into simple steps.
*Lesson:* [4.1](../core/arrays.md). *Classic:* [Spiral Matrix (54)](../core/arrays.md), [Rotate Image (48)](../core/arrays.md), [Set Matrix Zeroes (73)](../core/arrays.md).

**Sorting as a tool.** *Clues:* order does not matter in the input, "closest", "group", "greedy by deadline". *Idea:* sort first so neighbours are related, then do one
pass. *Lesson:* [13.1](../core/sorting-as-a-tool.md). *Classic:* [Minimum Absolute Difference (1200)](../core/sorting-as-a-tool.md), [Sort Characters By Frequency (451)](../core/sorting-as-a-tool.md), [Car Fleet (853)](../core/part-2-review.md).

**Intervals.** *Clues:* [start, end] pairs, overlapping, merging, meeting rooms. *Idea:* sort by start and merge or compare with the last kept interval; count
overlaps with a heap of end times or a sweep. *Lesson:* [13.2](../core/intervals.md). *Classic:* [Merge Intervals (56)](../core/intervals.md), [Insert Interval (57)](../core/intervals.md), [Meeting Rooms II (253)](../core/intervals.md).

## Stacks and queues

**Stack for nesting.** *Clues:* brackets, "valid", undo, nested structures, evaluating expressions. *Idea:* the most recent unfinished thing is on top.
*Lesson:* [10.1](../core/stacks.md). *Classic:* [Valid Parentheses (20)](../core/stacks.md), [Evaluate Reverse Polish Notation (150)](../core/stacks.md), [Decode String (394)](../core/stacks.md).

**Monotonic stack.** *Clues:* "next greater element", "previous smaller", spans, histograms. *Idea:* keep a stack in increasing (or decreasing) order; each new item
pops everything it beats, and those pops are answers. *Lesson:* [10.3](../core/monotonic-stack.md). *Classic:* [Daily Temperatures (739)](../core/monotonic-stack.md), [Online Stock Span (901)](../core/monotonic-stack.md), [Largest Rectangle in Histogram (84)](../core/monotonic-stack.md).

**Monotonic deque.** *Clues:* the maximum or minimum of every sliding window. *Idea:* a deque of candidates in decreasing order; the front is the window's maximum.
*Lesson:* [10.4](../core/monotonic-deque.md). *Classic:* [Sliding Window Maximum (239)](../core/monotonic-deque.md), [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (1438)](../core/monotonic-deque.md).

## Linked lists

**Dummy node and reversal.** *Clues:* rearrange links, remove nodes, reverse part of a list. *Idea:* a dummy before the head removes special cases; reversing is
three pointers. *Lesson:* [11.2](../core/linked-list-techniques.md). *Classic:* [Reverse Linked List (206)](../core/linked-list-techniques.md), [Merge Two Sorted Lists (21)](../core/linked-list-techniques.md), [Reverse Nodes in k-Group (25)](../core/linked-list-techniques.md).

**Fast and slow pointers.** *Clues:* the middle, a cycle, the n-th from the end, a sequence that might loop. *Idea:* two pointers at different speeds or with a
fixed gap. *Lesson:* [11.2](../core/linked-list-techniques.md). *Classic:* [Linked List Cycle (141)](../core/linked-list-techniques.md), [Linked List Cycle II (142)](../core/linked-list-techniques.md), [Remove Nth Node From End of List (19)](../core/linked-list-techniques.md), [Happy Number (202)](../core/linked-list-techniques.md).

## Searching

**Binary search.** *Clues:* sorted data, "O(log n)", find a position. *Idea:* halve the range by comparing with the middle. *Lesson:* [12.1](../core/binary-search.md). *Classic:*
[Binary Search (704)](../core/binary-search.md), [Search a 2D Matrix (74)](../core/binary-search.md).

**Lower and upper bounds.** *Clues:* first or last position, "insert position", first bad version. *Idea:* search for the boundary between "no" and "yes", not
for one value. *Lesson:* [12.2](../core/bounds.md). *Classic:* [Find First and Last Position of Element in Sorted Array (34)](../core/bounds.md), [First Bad Version (278)](../core/bounds.md), [Find Peak Element (162)](../core/bounds.md).

**Binary search on the answer.** *Clues:* "minimum speed/capacity/largest sum such that ...", "minimise the maximum". *Idea:* guess the answer, check it with a fast
yes/no test that only flips once, and binary-search the guess. *Lesson:* [12.3](../core/binary-search-answer.md). *Classic:* [Koko Eating Bananas (875)](../core/binary-search-answer.md), [Capacity To Ship Packages Within D Days (1011)](../core/binary-search-answer.md), [Split Array Largest Sum (410)](../core/binary-search-answer.md).

## Recursion and divide and conquer

**Divide and conquer.** *Clues:* the answer for the whole comes from answers for halves; counting pairs across halves. *Idea:* split, solve, combine (merge sort).
*Lesson:* [15.1](../recursion/merge-sort.md). *Classic:* [Sort List (148)](../recursion/merge-sort.md), [Count of Smaller Numbers After Self (315)](../recursion/merge-sort.md).

**Quickselect.** *Clues:* the k-th largest, the k closest, without sorting everything. *Idea:* partition around a pivot and recurse into one side only, O(n) on
average. *Lesson:* [15.3](../recursion/quicksort.md). *Classic:* [Kth Largest Element in an Array (215)](../recursion/quicksort.md), [K Closest Points to Origin (973)](../recursion/quicksort.md).

**Backtracking: subsets and combinations.** *Clues:* "all subsets", "all combinations that sum to", "generate all". *Idea:* at each step choose or skip,
recurse, undo. *Lesson:* [16.1](../recursion/backtracking-subsets.md). *Classic:* [Subsets (78)](../recursion/backtracking-subsets.md), [Combination Sum (39)](../recursion/backtracking-subsets.md), [Generate Parentheses (22)](../recursion/backtracking-subsets.md).

**Backtracking: permutations and constraints.** *Clues:* arrangements, placing items under rules (queens, sudoku), word search. *Idea:* try each allowed choice,
prune early, undo. *Lesson:* [16.2](../recursion/backtracking-permutations.md). *Classic:* [Permutations (46)](../recursion/backtracking-permutations.md), [Word Search (79)](../recursion/backtracking-permutations.md), [N-Queens (51)](../recursion/backtracking-permutations.md).

**Meet in the middle.** *Clues:* n around 30 to 40 and a choice per item. *Idea:* list each half's subsets and combine with sorting and binary search.
*Lesson:* [16.3](../recursion/meet-in-the-middle.md). *Classic:* [Closest Subsequence Sum (1755)](../recursion/meet-in-the-middle.md), [Partition Array Into Two Arrays to Minimize Sum Difference (2035)](../recursion/meet-in-the-middle.md).

## Trees

**Tree DFS that returns a value.** *Clues:* height, diameter, balanced, path sums, "for every node". *Idea:* each call returns what its parent needs; the answer is
built on the way back up. *Lesson:* [17.3](../trees/tree-recursion.md). *Classic:* [Maximum Depth of Binary Tree (104)](../trees/tree-recursion.md), [Diameter of Binary Tree (543)](../trees/tree-recursion.md), [Binary Tree Maximum Path Sum (124)](../trees/tree-recursion.md), [Lowest Common Ancestor of a Binary Tree (236)](../trees/tree-recursion.md).

**BFS by levels.** *Clues:* "level by level", "right side view", "minimum depth". *Idea:* a queue, processing one whole level per loop. *Lesson:* [17.2](../trees/breadth-first.md).
*Classic:* [Binary Tree Level Order Traversal (102)](../trees/breadth-first.md), [Binary Tree Right Side View (199)](../trees/breadth-first.md), [Minimum Depth of Binary Tree (111)](../trees/breadth-first.md).

**BST order.** *Clues:* binary *search* tree, k-th smallest, validate. *Idea:* an in-order walk visits values in sorted order; go left or right by comparing.
*Lesson:* [18.1](../trees/binary-search-trees.md). *Classic:* [Validate Binary Search Tree (98)](../trees/binary-search-trees.md), [Kth Smallest Element in a BST (230)](../trees/binary-search-trees.md), [Lowest Common Ancestor of a Binary Search Tree (235)](../trees/binary-search-trees.md).

**Trie.** *Clues:* prefixes, autocomplete, many words searched together. *Idea:* a tree of letters, shared prefixes stored once. *Lesson:* [20.1](../trees/tries.md). *Classic:*
[Implement Trie (Prefix Tree) (208)](../trees/tries.md), [Design Add and Search Words Data Structure (211)](../trees/tries.md), [Word Search II (212)](../trees/tries.md).

**Binary lifting and LCA.** *Clues:* many ancestor or path questions on one fixed tree. *Idea:* precompute jumps of 1, 2, 4, 8, ... levels. *Lesson:* [33.2](../extended/binary-lifting.md).
*Classic:* [Kth Ancestor of a Tree Node (1483)](../extended/binary-lifting.md), [Minimum Edge Weight Equilibrium Queries in a Tree (2846)](../extended/binary-lifting.md).

## Heaps

**Top k with a heap.** *Clues:* "k largest", "k most frequent", "k closest". *Idea:* a heap of size k keeps the best k seen so far, O(n log k). *Lesson:* [19.2](../trees/heap-patterns.md).
*Classic:* [Top K Frequent Elements (347)](../core/counting.md), [K Closest Points to Origin (973)](../recursion/quicksort.md), [Kth Largest Element in a Stream (703)](../trees/heaps.md).

**K-way merge.** *Clues:* several sorted lists, "k-th smallest in a sorted matrix". *Idea:* a heap holds the current front of each list. *Lesson:* [19.2](../trees/heap-patterns.md).
*Classic:* [Merge k Sorted Lists (23)](../trees/heap-patterns.md), [Kth Smallest Element in a Sorted Matrix (378)](../trees/heap-patterns.md).

**Two heaps.** *Clues:* a running median, balancing a lower and an upper half. *Idea:* a max-heap for the lower half and a min-heap for the upper half.
*Lesson:* [19.2](../trees/heap-patterns.md). *Classic:* [Find Median from Data Stream (295)](../trees/heap-patterns.md).

**Most urgent first (scheduling).** *Clues:* tasks with cooldowns, choose the best available item repeatedly, offline queries. *Idea:* a heap of what is available
now, sorted inputs to add things as they become available. *Lesson:* [19.2](../trees/heap-patterns.md). *Classic:* [Task Scheduler (621)](../trees/heap-patterns.md), [Minimum Interval to Include Each Query (1851)](../trees/heap-patterns.md), [IPO (502)](../trees/part-4-review.md).

## Graphs

**BFS/DFS on a grid or graph.** *Clues:* islands, regions, "connected", flood fill, cloning a graph. *Idea:* visit each cell or node once, marking it seen.
*Lesson:* [21.2](../graphs/bfs-dfs.md). *Classic:* [Number of Islands (200)](../graphs/bfs-dfs.md), [Max Area of Island (695)](../graphs/bfs-dfs.md), [Clone Graph (133)](../graphs/bfs-dfs.md).

**BFS for fewest steps.** *Clues:* "minimum number of moves/steps/minutes", every step costs the same, several starting points. *Idea:* BFS explores in order of
distance; put all starts in the queue for multi-source. *Lesson:* [21.2](../graphs/bfs-dfs.md). *Classic:* [Rotting Oranges (994)](../graphs/bfs-dfs.md), [01 Matrix (542)](../graphs/bfs-dfs.md), [Word Ladder (127)](../graphs/bfs-dfs.md).

**Topological sort.** *Clues:* prerequisites, dependencies, build order, "is there a cycle in a directed graph". *Idea:* repeatedly take a node with nothing left
pointing into it. *Lesson:* [22.1](../graphs/topological-sort.md). *Classic:* [Course Schedule (207)](../graphs/topological-sort.md), [Course Schedule II (210)](../graphs/topological-sort.md), [Alien Dictionary (269)](../graphs/topological-sort.md).

**Union-Find.** *Clues:* groups that merge, "connected components", redundant edge, accounts that share an email. *Idea:* each group has a representative; union
merges, find follows parents. *Lesson:* [23.1](../graphs/union-find.md). *Classic:* [Redundant Connection (684)](../graphs/union-find.md), [Number of Provinces (547)](../graphs/bfs-dfs.md), [Accounts Merge (721)](../graphs/union-find.md).

**Dijkstra.** *Clues:* weighted edges, all weights non-negative, cheapest or shortest path. *Idea:* always settle the closest unsettled node next, with a heap.
*Lesson:* [24.1](../graphs/dijkstra.md). *Classic:* [Network Delay Time (743)](../graphs/dijkstra.md), [Path With Minimum Effort (1631)](../graphs/dijkstra.md), [Swim in Rising Water (778)](../graphs/dijkstra.md).

**0-1 BFS.** *Clues:* edge costs are only 0 or 1 (free moves and paid moves). *Idea:* a deque; free moves go to the front. *Lesson:* [24.2](../graphs/zero-one-bfs.md). *Classic:* [Minimum Obstacle Removal to Reach Corner (2290)](../graphs/zero-one-bfs.md), [Minimum Cost to Make at Least One Valid Path in a Grid (1368)](../graphs/zero-one-bfs.md).

**Bellman–Ford and Floyd–Warshall.** *Clues:* at most k edges, negative weights, all-pairs distances on a small graph. *Idea:* relax every edge, round by round, or
try every middle node. *Lesson:* [24.3](../graphs/bellman-ford-floyd.md). *Classic:* [Cheapest Flights Within K Stops (787)](../graphs/bellman-ford-floyd.md), [Find the City With the Smallest Number of Neighbors at a Threshold Distance (1334)](../graphs/bellman-ford-floyd.md).

**Minimum spanning tree.** *Clues:* connect all points with minimum total cost. *Idea:* add the cheapest edge that does not make a cycle (Kruskal) or grow from one
node (Prim). *Lesson:* [25.1](../graphs/minimum-spanning-trees.md). *Classic:* [Min Cost to Connect All Points (1584)](../graphs/minimum-spanning-trees.md).

**Bridges and Euler paths.** *Clues:* critical connections, use every edge exactly once, itineraries. *Idea:* DFS with discovery times; Hierholzer's algorithm.
*Lesson:* [33.1](../extended/advanced-graphs.md). *Classic:* [Critical Connections in a Network (1192)](../extended/advanced-graphs.md), [Reconstruct Itinerary (332)](../graphs/part-5-review.md).

## Greedy and dynamic programming

**Greedy.** *Clues:* a local choice that can be proved safe; intervals by end time; "minimum number of ...", reach as far as possible. *Idea:* make the choice
an exchange argument says is never worse. *Lesson:* [26.1](../dp/greedy.md). *Classic:* [Jump Game (55)](../dp/greedy.md), [Non-overlapping Intervals (435)](../dp/greedy.md), [Gas Station (134)](../dp/greedy.md).

**One-dimensional DP.** *Clues:* "number of ways", "minimum cost to reach", choices at each position that depend on earlier ones. *Idea:* answer for i built from
answers for smaller i. *Lessons:* [27.1](../dp/memoization.md), [27.3](../dp/dp-1d.md). *Classic:* [Climbing Stairs (70)](../recursion/recursion-trees.md), [House Robber (198)](../dp/memoization.md), [Coin Change (322)](../dp/dp-1d.md), [Word Break (139)](../dp/dp-1d.md).

**Two-dimensional DP.** *Clues:* two strings (edit distance, common subsequence), grid paths, palindromic substrings. *Idea:* state (i, j), built from neighbours.
*Lesson:* [28.1](../dp/dp-2d.md). *Classic:* [Unique Paths (62)](../dp/dp-2d.md), [Longest Common Subsequence (1143)](../dp/dp-2d.md), [Edit Distance (72)](../dp/dp-2d.md).

**Knapsack.** *Clues:* pick items with a weight or sum limit, "partition into two equal sums", "target sum with + and −". *Idea:* state (items considered,
capacity used). *Lesson:* [28.2](../dp/knapsack.md). *Classic:* [Partition Equal Subset Sum (416)](../dp/knapsack.md), [Target Sum (494)](../dp/knapsack.md), [Coin Change II (518)](../dp/dp-1d.md).

**Longest increasing subsequence.** *Clues:* longest chain where each item beats the previous, nesting envelopes. *Idea:* O(n²) DP, or O(n log n) with patience
sorting. *Lesson:* [28.3](../dp/lis.md). *Classic:* [Longest Increasing Subsequence (300)](../dp/lis.md), [Russian Doll Envelopes (354)](../dp/lis.md).

**Advanced DP families.** *Clues:* states like holding/not holding (stocks), intervals (burst balloons), bitmasks of visited items, DP on trees. *Idea:* name the
state precisely. *Lesson:* [29.1](../dp/advanced-dp.md). *Classic:* [Best Time to Buy and Sell Stock with Cooldown (309)](../dp/advanced-dp.md), [Burst Balloons (312)](../dp/advanced-dp.md), [House Robber III (337)](../dp/advanced-dp.md).

**Game DP.** *Clues:* two players, "play optimally". *Idea:* best margin = max over moves of (gain − opponent's best margin). *Lesson:* [29.2](../dp/game-theory.md). *Classic:*
[Predict the Winner (486)](../dp/game-theory.md), [Stone Game II (1140)](../dp/game-theory.md), [Can I Win (464)](../dp/game-theory.md).

**Digit DP.** *Clues:* count numbers up to N (N up to 10⁹ or more) with a digit property. *Idea:* fill digits left to right with a "tight" flag. *Lesson:*
[29.3](../dp/digit-dp.md). *Classic:* [Number of Digit One (233)](../dp/digit-dp.md), [Numbers At Most N Given Digit Set (902)](../dp/digit-dp.md).

## Bits, maths and special structures

**Bit tricks.** *Clues:* "appears once, others twice", counting bits, "without + or −". *Idea:* XOR cancels pairs; `x & (x − 1)` drops the lowest set bit.
*Lesson:* [30.1](../extended/bit-manipulation.md). *Classic:* [Single Number (136)](../extended/bit-manipulation.md), [Counting Bits (338)](../extended/bit-manipulation.md), [Sum of Two Integers (371)](../extended/bit-manipulation.md).

**String matching.** *Clues:* find a pattern in a text, repeated substrings. *Idea:* KMP's failure function or a rolling hash. *Lesson:* [31.1](../extended/string-matching.md). *Classic:* [Find the Index of the First Occurrence in a String (28)](../extended/string-matching.md),
[Repeated Substring Pattern (459)](../extended/string-matching.md).

**Range queries with updates.** *Clues:* update a value and ask a range sum or minimum, many times. *Idea:* Fenwick tree or segment tree, O(log n) each. *Lessons:*
[32.1](../extended/range-queries.md), [32.2](../extended/lazy-segment-tree.md) for range updates. *Classic:* [Range Sum Query - Mutable (307)](../extended/range-queries.md), [Count of Smaller Numbers After Self (315)](../recursion/merge-sort.md), [My Calendar III (732)](../extended/lazy-segment-tree.md).

**Number theory and randomness.** *Clues:* gcd, primes, modular powers, "pick at random with probability ...". *Idea:* Euclid, a sieve, fast powers, prefix sums
with binary search for weights. *Lesson:* [34.1](../extended/number-theory-randomness.md). *Classic:* [Count Primes (204)](../extended/number-theory-randomness.md), [Random Pick with Weight (528)](../extended/number-theory-randomness.md).

**Geometry.** *Clues:* points, lines, rectangles, squares. *Idea:* cross products, squared distances, reduced slopes: integers only. *Lesson:* [34.2](../extended/geometry.md). *Classic:*
[Max Points on a Line (149)](../extended/geometry.md), [Rectangle Area (223)](../extended/geometry.md), [Detect Squares (2013)](../extended/geometry.md).

**Design.** *Clues:* a class with several operations, each with a required speed. *Idea:* combine structures (a hash map with a linked list, a list with an index
map) so every operation is fast. *Lesson:* [35.1](../extended/design-problems.md). *Classic:* [LRU Cache (146)](../extended/design-problems.md), [Insert Delete GetRandom O(1) (380)](../extended/design-problems.md), [Min Stack (155)](../core/stacks.md).

## Practise naming patterns

The [pattern drill](pattern-drill.md) gives you sixty problems from this handbook in a mixed order, each with a short description and the answer hidden. Read the
description, name the pattern, then check.

<div class="done-box" data-lesson="37.3"></div>
