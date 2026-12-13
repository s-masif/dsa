# Cheat sheet

Everything from the course on a few printed pages: what to look for, which tool to use, and what it costs.

To print it, use your browser's **Print** (or "Save as PDF"). The menus and buttons are left out of the printout.

It is a reminder, not a replacement for the lessons. If a line here does not make sense, look at the lesson whose number is next to it.

## 1. Read the limits first

The size of the input tells you how fast your solution must be (lesson [2.2](../foundations/big-o.md)).

| Largest input | You can afford about | Typical approach |
| --- | --- | --- |
| up to 20 | 2ⁿ or n! | try everything, backtracking |
| up to 500 | n³ | three nested loops, small DP tables |
| up to 5,000 | n² | all pairs, 2D DP |
| up to 10⁶ | n log n or n | sorting, one pass, hashing, heaps |
| bigger, or many questions | log n or 1 per question | binary search, precomputing |

## 2. What the problem says → what to try

| You see… | Try | Lesson |
| --- | --- | --- |
| "have I seen it?", duplicates, a matching partner | set / dict | [5.1](../core/hash-maps.md) |
| anagrams, "most common", grouping | counting with a dict | [5.2](../core/counting.md) |
| sorted input, a pair or triple with a sum | two pointers from both ends | [6.1](../core/two-pointers-ends.md) |
| "in place", remove or compact, keep order | read and write pointers | [6.2](../core/two-pointers-same-direction.md) |
| block of exactly k items | fixed sliding window | [7.1](../core/sliding-window-fixed.md) |
| longest / shortest block that obeys a rule (positive numbers) | grow-and-shrink window | [7.2](../core/sliding-window-variable.md) |
| many range sums | prefix sums | [8.1](../core/prefix-sums.md) |
| block with sum k, negative numbers allowed | prefix sums + dict | [8.2](../core/prefix-sums-hash-map.md) |
| best block sum | Kadane: best ending here | [9.1](../core/kadane.md) |
| brackets, nesting, undo | stack | [10.1](../core/stacks.md) |
| next bigger / smaller | monotonic stack | [10.3](../core/monotonic-stack.md) |
| max of every window | monotonic deque | [10.4](../core/monotonic-deque.md) |
| linked list: middle, cycle, k-th from end | fast and slow pointers | [11.2](../core/linked-list-techniques.md) |
| sorted data, find a position | binary search, `bisect` | [12.2](../core/bounds.md) |
| "smallest value that is enough" | binary search on the answer | [12.3](../core/binary-search-answer.md) |
| meetings, ranges, overlaps | sort by start, then sweep | [13.2](../core/intervals.md) |
| "list all" subsets / orders / placements | backtracking | [16.1](../recursion/backtracking-subsets.md) |
| k-th smallest without sorting everything | quickselect or heap | [15.3](../recursion/quicksort.md) |
| tree: answer from the children | return a value up | [17.3](../trees/tree-recursion.md) |
| tree: depends on the path from the root | pass a value down | [17.3](../trees/tree-recursion.md) |
| tree: level by level | BFS with a queue | [17.2](../trees/breadth-first.md) |
| top k, merge k sorted, running median | heap | [19.2](../trees/heap-patterns.md) |
| prefixes of many words | trie | [20.1](../trees/tries.md) |
| fewest steps, grid, spreading | BFS | [21.2](../graphs/bfs-dfs.md) |
| prerequisites, order of tasks | topological sort | [22.1](../graphs/topological-sort.md) |
| groups that merge | Union-Find | [23.1](../graphs/union-find.md) |
| cheapest route, weights ≥ 0 | Dijkstra | [24.1](../graphs/dijkstra.md) |
| locally best choice that you can prove | greedy | [26.1](../dp/greedy.md) |
| max / min / count / "is it possible", choices affect later choices | dynamic programming | [27.1](../dp/memoization.md) |

## 3. What Python operations cost

| Operation | Cost |
| --- | --- |
| `a[i]`, `a.append(x)`, `a.pop()`, `len(a)` | O(1) |
| `a.insert(0, x)`, `a.pop(0)`, `x in a`, `a[i:j]` | O(n) |
| `x in s`, `d[k]`, `d[k] = v` (set / dict) | O(1) on average |
| `dq.appendleft`, `dq.popleft` (deque) | O(1) |
| `heappush`, `heappop` | O(log n); `heapify` is O(n) |
| `sorted(a)`, `a.sort()` | O(n log n), stable |
| `"".join(parts)` | O(total length); avoid `s += piece` in a loop |

## 4. Templates

All of these are copied from the tested code behind the lessons.

**Binary search for a boundary** (first index with `nums[i] >= target`, lesson 12.2):

```python
--8<-- "dsa/u12_binary_search.py:lower-bound"
```

**Grow-and-shrink window** (lesson 7.2):

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique-shrink"
```

**Prefix sums + dict** (lesson 8.2):

```python
--8<-- "dsa/u08_prefix.py:subarray-sum-k"
```

**Monotonic stack** (lesson 10.3):

```python
--8<-- "dsa/u10_stacks.py:next-greater"
```

**Backtracking: choose, explore, undo** (lesson 16.1):

```python
--8<-- "dsa/u16_backtracking.py:subsets"
```

**BFS shortest path** (lesson 21.2):

```python
--8<-- "dsa/u21_graphs.py:bfs"
```

**Dijkstra** (lesson 24.1):

```python
--8<-- "dsa/u21_graphs.py:dijkstra"
```

**Union-Find** (lesson 23.1):

```python
--8<-- "dsa/u21_graphs.py:dsu"
```

**Dynamic programming in four questions** (lesson 27.3):

1. What does `dp[i]` mean, in one sentence?
2. What is the last decision that leads to it?
3. What are the smallest cases?
4. In what order can I fill the table so everything I need is ready?

## 5. How long common algorithms take

| Algorithm | Time | Extra space |
| --- | --- | --- |
| Binary search | O(log n) | O(1) |
| Merge sort / `sorted` | O(n log n) | O(n) |
| Quickselect | O(n) expected | O(1) |
| BFS / DFS | O(V + E) | O(V) |
| Dijkstra with a heap | O(E log V) | O(V + E) |
| Union-Find (both tricks) | almost O(1) per operation | O(n) |
| Backtracking over subsets | O(n · 2ⁿ) | O(n) |
| DP | number of states × work per state | number of states |

## 6. In the interview

1. Repeat the problem back, ask about sizes, duplicates, empty input.
2. Work a small example by hand, including an awkward one.
3. Say the simple solution and its cost.
4. Find what it repeats; pick the tool that removes that.
5. Agree on the plan, then code.
6. Walk through your example line by line, fix bugs, state time and space.

Stuck around minute 15? Write the simple version cleanly and test it. A working answer beats an unfinished clever one.
