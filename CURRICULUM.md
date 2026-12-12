# Curriculum map

This file is the single source of truth for the learning order. Lessons are written in exactly this order, and every
lesson may assume only what comes before it. If a lesson needs something later, the dependency is a bug in this map.

## Design rules for gradual learning

1. **One new idea at a time.** Each lesson introduces one main idea. Everything else in it is already known.
2. **"You already know" first.** Every lesson opens by naming the earlier ideas it builds on, with links.
3. **Concrete before general.** A small example traced by hand comes before the rule, the code or the notation.
4. **Brute force first.** Every technique is shown as the fix for a specific waste in the obvious solution.
5. **Try before you read.** Key steps are hidden behind "Try it first" boxes so the reader predicts before checking.
6. **Same shape every time.** Lessons share one template, so the reader always knows where things are.
7. **Short lessons.** About 20-40 minutes of reading per lesson; a unit may have several lessons.
8. **Practice in a ladder.** Each lesson ends with problems ordered so each one changes one thing from the last.
9. **Spaced review.** Every part ends with a mixed review whose problems do not say which technique to use.
10. **Python first.** All code is Python, tested in `tests/`, and shown from the tested file.

## Tiers

- **Core**: needed for typical FAANG-style coding rounds. Full lessons.
- **Extended**: appears in harder rounds. Full lessons, after Core.
- **Reference**: rarely asked. Short notes only.

## The path

Status values: `planned`, `drafted`, `code-tested`, `reviewed`, `verified` (see IMPLEMENTATION_STATUS.md).

### Part 0. Orientation (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 0.1 How to study with this handbook | Know the lesson template, how to use the practice ladders, and how to review | - |
| 0.2 How to solve a problem you have never seen | Follow a 6-step routine: understand, examples, brute force, find the waste, improve, test | - |

### Part I. Foundations (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 1.1 Python values, names and references | Predict aliasing and mutation; know which types are mutable | - |
| 1.2 Python's built-in containers and their costs | Choose list, dict, set, deque, heapq for an operation and state its cost | 1.1 |
| 1.3 The Python toolkit for interviews | Use enumerate, sorted keys, Counter, defaultdict, deque, heapq, bisect, itertools, cache; avoid // and string traps | 1.2 |
| 2.1 Counting steps | Count how many basic steps a loop or nested loop does as a function of n | 1.2 |
| 2.2 Big-O, Big-Omega, Big-Theta | Describe growth with O, Omega, Theta; drop constants and lower terms correctly | 2.1 |
| 2.3 Best, worst, average and amortized cost | Explain why list.append is O(1) amortized | 2.2 |
| 3.1 Logarithms and powers of two | Know why halving gives log2 n steps | 2.2 |
| 3.2 Sums that appear in loops | Evaluate 1+2+...+n and 1+2+4+...+n; recognise them in code | 2.1 |
| 3.3 Loop invariants and induction | State an invariant and use it to argue a loop is correct | 2.1 |
| 3.4 Binary numbers and bitwise operators | Read binary; use &, |, ^, <<, >> on small examples | 3.1 |
| 3.5 Modular arithmetic | Use % for wrap-around and for keeping numbers small | 3.4 |

### Part II. Linear structures and core patterns (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 4.1 Arrays and dynamic arrays | Know index access, insertion and deletion costs; why appends are cheap | 2.3 |
| 4.2 Strings in Python | Know immutability and why repeated += in a loop can be slow; build with join | 4.1 |
| 5.1 Hash maps and sets | Know how hashing gives average O(1) lookup; use dict and set for "have I seen this?" | 4.1 |
| 5.2 Counting with hash maps | Use Counter / dict counts for frequency problems (anagrams, duplicates, top-k by counting) | 5.1 |
| 6.1 Two pointers from both ends | Use left/right pointers on sorted arrays and palindromes; argue why no pair is missed | 3.3, 4.1 |
| 6.2 Two pointers in the same direction | Read/write pointers for in-place filtering; fast/slow on arrays | 6.1 |
| 6.3 Index as a hash: cyclic sort | Seat value v at index v − 1, or mark seats with a sign, to find missing and repeated values in O(1) memory | 6.2, 5.1 |
| 7.1 Fixed-size sliding window | Turn O(nk) window sums into O(n) by add-one/remove-one updates | 6.2 |
| 7.2 Variable-size sliding window | Grow and shrink a window under a condition; know when the condition must be monotonic | 7.1, 5.2 |
| 8.1 Prefix sums | Answer range-sum queries in O(1) after O(n) setup | 4.1, 3.2 |
| 8.2 Prefix sums with a hash map | Count subarrays with a given sum, including negative numbers (where windows fail) | 8.1, 5.1, 7.2 |
| 8.3 Difference arrays | Apply many range updates in O(1) each | 8.1 |
| 9.1 Kadane's algorithm and running state | Find the best subarray with one pass and one running value | 8.1 |
| 10.1 Stacks | LIFO; matching brackets; evaluating expressions | 4.1 |
| 10.2 Queues and deques | FIFO with collections.deque; why list.pop(0) is O(n) | 10.1 |
| 10.3 Monotonic stack | Next greater / smaller element in O(n) | 10.1 |
| 10.4 Monotonic deque | Sliding window maximum in O(n) | 10.2, 10.3, 7.1 |
| 11.1 Linked lists | Nodes and references; traversal; dummy head | 1.1 |
| 11.2 Linked-list techniques | Reverse in place; fast/slow pointers; merge two lists | 11.1, 6.2 |
| 12.1 Binary search on a sorted array | Write a correct loop with a clear invariant | 3.1, 3.3 |
| 12.2 Lower and upper bounds | Find first/last position; use bisect | 12.1 |
| 12.3 Binary search on the answer | Search over a value range with a monotonic yes/no check | 12.2 |
| 13.1 Sorting as a tool and custom keys | Use sorted with key; know stability; sort to make a problem easier | 4.1 |
| 13.2 Intervals | Merge, insert and count overlapping intervals | 13.1 |
| II.R Part II review | Mixed problems, technique not named | all of Part II |

### Part III. Recursion and divide and conquer (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 14.1 Recursion and the call stack | Trace a recursive function; base case, progress, combine | 3.3 |
| 14.2 Recursion trees and their cost | Count calls with a recursion tree; see why naive Fibonacci is exponential | 14.1, 3.2 |
| 15.1 Merge sort | Divide, sort halves, merge; O(n log n) from the tree | 14.2 |
| 15.2 Recurrences and the Master theorem | Solve T(n) = aT(n/b) + f(n) for common cases | 15.1 |
| 15.3 Quicksort and quickselect | Partition; expected O(n log n) and O(n); k-th element | 15.2 |
| 15.4 Counting sort | Sort small-range integers in O(n + k) | 15.1 |
| 16.1 Backtracking: subsets and combinations | Build choices step by step; undo after each try | 14.2 |
| 16.2 Backtracking: permutations and constraints | Permutations, duplicates handling, pruning, N-Queens | 16.1 |
| 16.3 Meet in the middle (Extended) | Split n ≤ 40 items in two halves, list subset sums, combine with sorting and binary search | 16.1, 12.2 |
| III.R Part III review | Mixed problems | Parts II-III |

### Part IV. Trees and heaps (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 17.1 Binary trees and depth-first traversal | Pre/in/post order recursively and with a stack | 14.1, 10.1 |
| 17.2 Breadth-first traversal | Level order with a queue | 17.1, 10.2 |
| 17.3 Tree recursion patterns | Return a value up vs keep a global best (height, diameter, path sums) | 17.1 |
| 18.1 Binary search trees | Search, insert, validate; in-order gives sorted order | 17.1, 12.1 |
| 19.1 Heaps and priority queues | heapq; push/pop O(log n); heapify O(n) | 17.2, 3.1 |
| 19.2 Heap patterns | Top-k, k-way merge, two heaps for a running median | 19.1 |
| 20.1 Tries | Prefix lookups; word search with a trie | 17.1, 5.1 |
| IV.R Part IV review | Mixed problems | Parts II-IV |

### Part V. Graphs (Core, with Extended lessons marked)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 21.1 Graphs and their representations | Adjacency list vs matrix; build a graph from edges | 5.1 |
| 21.2 BFS and DFS on graphs | Visited sets; components; grids as graphs; multi-source BFS | 21.1, 17.2 |
| 22.1 Topological sort and cycle detection | Kahn's algorithm and DFS colours | 21.2 |
| 23.1 Union-Find | Union by size and path compression; connectivity | 21.1 |
| 24.1 Dijkstra's algorithm | Shortest paths with non-negative weights using a heap | 21.2, 19.1 |
| 24.2 0-1 BFS (Extended) | Weights 0 and 1 with a deque | 24.1, 10.2 |
| 24.3 Bellman-Ford and Floyd-Warshall (Extended) | Negative edges; all pairs; limits on edges | 24.1 |
| 25.1 Minimum spanning trees (Extended) | Kruskal with Union-Find; Prim with a heap | 23.1, 24.1 |
| V.R Part V review | Mixed problems | Parts II-V |

### Part VI. Greedy and dynamic programming (Core, with Extended lesson marked)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 26.1 Greedy choices and exchange arguments | Prove a greedy choice is safe; interval scheduling; jump game | 13.2 |
| 27.1 From recursion to memoization | Spot repeated subproblems; cache them | 14.2, 5.1 |
| 27.2 From memoization to tables | Bottom-up order; base cases; space saving | 27.1 |
| 27.3 One-dimensional DP | Climbing stairs, house robber, coin change, word break | 27.2 |
| 28.1 Two-dimensional DP | Grid paths, LCS, edit distance | 27.3 |
| 28.2 Knapsack | 0/1 and unbounded; subset sum | 28.1 |
| 28.3 Longest increasing subsequence | O(n^2) DP and O(n log n) with binary search | 27.3, 12.2 |
| 29.1 Advanced DP (Extended) | State machines (stock problems), interval DP, tree DP, bitmask DP | 28.x, 17.3, 3.4 |
| 29.2 Two-player games and minimax (Extended) | Winning/losing positions; best-margin recurrence; game DP over intervals and bitmasks | 27.1, 28.1 |
| 29.3 Digit DP (Extended) | Count numbers up to N digit by digit with a tight flag and a started flag | 27.1, 3.4 |
| VI.R Part VI review | Mixed problems | Parts II-VI |

### Part VII. Extended topics (Extended)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 30.1 Bit manipulation patterns | XOR tricks, masks, counting bits | 3.4 |
| 31.1 String matching | Rolling hash, KMP prefix function, Z-function | 4.2, 3.5 |
| 32.1 Range queries | Fenwick tree, segment tree, sparse table | 8.1, 17.1 |
| 32.2 Lazy propagation | Range set and range add with range max/min; trees that grow as needed | 32.1, 8.3 |
| 33.1 Advanced graphs | Strongly connected components, bridges, Eulerian paths, bipartite matching | 21.2 |
| 33.2 Binary lifting and LCA | k-th ancestor and LCA in O(log n); path queries with root-to-node counts | 17.3, 21.2, 3.4 |
| 34.1 Number theory and randomness | gcd, fast power, sieve, reservoir sampling, weighted random | 3.5 |
| 34.2 Geometry basics | Cross products, rectangle overlap, squared distances, reduced slopes; integers only | 5.1, 34.1 |
| 35.1 Design problems | LRU and LFU caches, iterators, time-based stores | 5.1, 11.2, 19.1 |

### Reference notes (Reference)

Suffix arrays and automata, persistent data structures, max-flow, Manacher, offline queries, coordinate compression.
Digit DP, binary lifting and meet in the middle were reference notes and now have full lessons (29.3, 33.2, 16.3).

### Part VIII. Interview layer (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 36.1 The interview routine | Use the 6-step routine aloud under time pressure | 0.2 |
| 36.2 Explaining and defending a solution | State invariant, complexity and trade-offs clearly | 36.1 |
| 36.3 Hints, changed constraints, getting unstuck | Use a hint well; adapt when constraints change | 36.1 |
| 36.4 Worked mock interviews | Full walkthroughs of unseen problems | Parts II-VI |
| 36.5 Twelve more timed mock interviews | Practise the routine on twelve problems across the main patterns, with tested code | Parts II-VI, 36.4 |

### Part IX. Recognising patterns (Core)

| Lesson | Objective | Needs |
| --- | --- | --- |
| 37.1 Reading a problem for clues | Strip the story; answer five questions (input, output, words, size, promises) | 0.2, Part II |
| 37.2 What the constraints tell you | Turn n and value limits into a time budget and a short list of patterns | 2.2, 37.1 |
| 37.3 The pattern catalogue | Name every pattern in the handbook with its clues, idea, lesson and classic problems | Parts II-VI |
| 37.4 A decision guide | Walk from the input type to two or three candidate patterns | 37.1, 37.3 |
| 37.5 Look-alike problems | Tell apart pairs that share a story but need different methods, by their deciding detail | 37.3 |
| 37.6 Matching a new problem to one you've seen | Use eight standard reductions; keep a pattern journal; drill recognition | 37.1-37.5 |
| Pattern drill | Sixty problems, mixed, to name the pattern before solving | 37.3 |

### Part X. Remember it (Core, start in week 1)

| Lesson | Outcome | Needs |
| --- | --- | --- |
| 38.1 How to remember what you learn | Use retrieval, spacing and mixing; follow the hifz structure (sabaq, sabqi, manzil) every day | 0.1 |
| 38.2 Templates to recite | Write 28 core and 4 advanced templates from memory, each with its cue and its trap | the lesson of each template |
| 38.3 Your daily revision | Keep a spaced revision list in the browser, and move it between computers | 38.1 |

### Reference pages

Cheat sheet, glossary, study plans (12, 8 and 4 weeks), problem index (with Blind 75 and NeetCode 150 tags), and judge-ready
solutions for every worked problem in the `leetcode/` folder of the repository.
