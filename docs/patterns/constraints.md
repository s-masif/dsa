# 37.2 What the constraints tell you

*Patterns · about 30 minutes · builds on [2.2](../foundations/big-o.md), [37.1](../patterns/reading-clues.md)*

At the bottom of every LeetCode problem, there is a short list of *constraints* (limits): `1 <= nums.length <= 10^5`, `-10^4 <= nums[i] <= 10^4`.

- Beginners skip them.
- Experienced solvers read them first. The limits tell you how fast the solution must be. So they tell you which patterns are even worth considering.

It is the nearest thing to a cheat code that interviews allow.

## The budget: roughly 10⁷ to 10⁸ simple steps

Judges give a solution about a second or two. In that time, compiled languages like C++ and Java do something like 10⁸ simple steps. Python does fewer.

These are rough figures. They change with the machine, and with what a "step" is. So treat them as a rule of thumb, not a law. For Python, try to stay around 10⁷
steps, and you will almost never be too slow.

Then work backwards. Put the largest allowed n into each running time, and see which ones fit the budget:

| Largest n | Running time that fits | Steps at that n | Patterns this suggests |
| --- | --- | --- | --- |
| about 10 | O(n!) | 10! ≈ 3.6 × 10⁶ | trying every arrangement: permutations (lesson [16.2](../recursion/backtracking-permutations.md)) |
| about 20 | O(2ⁿ) or O(n · 2ⁿ) | 2²⁰ ≈ 10⁶, 20 · 2²⁰ ≈ 2 × 10⁷ | every subset, backtracking, bitmask DP (lessons [16.1](../recursion/backtracking-subsets.md), [29.1](../dp/advanced-dp.md)) |
| about 40 | O(2^(n/2)) | 2²⁰ ≈ 10⁶ per half | meet in the middle (lesson [16.3](../recursion/meet-in-the-middle.md)) |
| a few hundred | O(n³) | 500³ = 1.25 × 10⁸ | interval DP, Floyd–Warshall (lessons [29.1](../dp/advanced-dp.md), [24.3](../graphs/bellman-ford-floyd.md)) |
| a few thousand | O(n²) | 5,000² = 2.5 × 10⁷ | all pairs, 2D DP over two strings (lesson [28.1](../dp/dp-2d.md)) |
| 10⁵ to 10⁶ | O(n log n) or O(n) | 10⁵ · 17 ≈ 1.7 × 10⁶; 10⁶ · 20 = 2 × 10⁷ | sorting, heaps, binary search, two pointers, sliding window, hashing, prefix sums |
| 10⁹ or more | O(log n) or O(1) | log₂ 10⁹ ≈ 30 | binary search on the answer, math, digit DP (lessons [12.3](../core/binary-search-answer.md), [29.3](../dp/digit-dp.md)) |

Read the table both ways:

- **If n ≤ 10⁵,** an O(n²) solution (10¹⁰ steps) is almost certainly too slow. So do not spend interview time improving one. Say it, then look for O(n log n).
- **If n ≤ 20,** do not look for a clever greedy rule. Trying all 2ⁿ subsets is probably intended.

## The values tell you things too

It is not only the length. The size and sign of the *values* matter just as much.

- **Values in [1, n]** for a list of length n: each value can act as an index (lesson [6.3](../core/cyclic-sort.md)).
- **Small values, say up to 10⁴**: you can index by value. Counting sort (lesson [15.4](../recursion/counting-sort.md)), a DP over sums (lesson [28.2](../dp/knapsack.md)), or a Fenwick tree over
  values (lesson [32.1](../extended/range-queries.md)).
- **Values up to 10⁹**: you cannot index by value directly. Sort, hash, compress coordinates, or binary search over the value range.
- **Negative numbers allowed**: a sliding window over sums no longer works, because adding an element can make the sum smaller. Use prefix sums with a
  hash map (lesson [8.2](../core/prefix-sums-hash-map.md)). Negative edge weights rule out Dijkstra (lesson [24.3](../graphs/bellman-ford-floyd.md)).
- **Only lowercase English letters**: a count list of size 26 instead of a dictionary, and "26 × n" is still O(n).
- **k is small** compared with n: a heap of size k, O(n log k) (lesson [19.2](../trees/heap-patterns.md)).
- **Answer may be huge, "return it modulo 10⁹ + 7"**: you are counting, almost always with DP or combinatorics (lesson [3.5](../foundations/modular-arithmetic.md)).

## Follow-ups hidden in the statement

Some statements end with a "Follow up:" line. It tells you what the interviewer will ask next. So read it early:

- "Could you do it in O(1) extra space?" → two pointers, in-place tricks, or reusing the input.
- "Could you do it in O(n) time?" → the obvious answer is probably O(n log n) with sorting; look for hashing, counting, or bucket ideas.
- "What if the input is a stream?" → a heap or a running state, since you cannot look at all the data at once.

## Worked example: one problem, three sizes

Take this task: *given a list of n numbers, how many pairs (i, j) with i < j add up to a target?*

- **n ≤ 1,000.** All pairs is about 5 × 10⁵ checks. Just do it.
- **n ≤ 10⁵.** All pairs is about 5 × 10⁹. Too slow. A hash map of counts, filled as you go, does it in O(n): for each number x, add how many times
  target − x has appeared already. That is the Two Sum idea from lesson [5.1](../core/hash-maps.md).
- **n ≤ 10⁵ but you may not use extra memory**, and the list is sorted: two pointers from both ends, lesson [6.1](../core/two-pointers-ends.md), also O(n).

The question did not change. The limits decided the method.

## Check yourself

??? question "n ≤ 15. What kind of solution is probably intended?"
    Something exponential: trying every subset (2¹⁵ = 32,768) or a bitmask DP, possibly with an extra factor of n.

??? question "n ≤ 2 × 10⁵ and your idea is O(n²). What should you do?"
    Say the idea and its cost, then look for O(n log n) or O(n), because (2 × 10⁵)² = 4 × 10¹⁰ steps is far too many. Think of sorting, hashing, a heap,
    binary search or a window.

??? question "The numbers can be negative and you want the longest subarray with sum k. Why not a sliding window?"
    With negative numbers, extending the window can lower the sum and shrinking can raise it, so there is no single direction to move. Use prefix sums
    with a hash map of first positions.

<div class="done-box" data-lesson="37.2"></div>
