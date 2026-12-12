# 37.5 Look-alike problems

*Patterns · about 40 minutes · builds on [37.3](../patterns/catalogue.md)*

The most common recognition mistake is not failing to see a pattern. It is seeing the *wrong* one:

1. Two problems share a story or a keyword.
2. You use the method that solved the first.
3. It fails on the second, without any warning.

This lesson collects the pairs that catch people most often. For each pair, the useful part is the **deciding detail**: the one fact in the statement that sends you
one way or the other. Learning those details changes "I have seen something like this" into "I know exactly which one this is".

## Sums of subarrays: window or prefix sums?

[Minimum Size Subarray Sum (209)](../core/sliding-window-variable.md) and [Subarray Sum Equals K (560)](../core/prefix-sums-hash-map.md) both ask about subarrays and sums.

*Deciding detail:* can the numbers be negative? In 209 all numbers are positive, so extending a window always raises the sum and shrinking always lowers it: a
variable window works ([7.2](../core/sliding-window-variable.md)). In 560 numbers can be negative, so the window has no safe direction to move, and you need prefix sums with a hash map ([8.2](../core/prefix-sums-hash-map.md)).

## Two Sum: sorted or not?

[Two Sum (1)](../core/hash-maps.md) and [Two Sum II - Input Array Is Sorted (167)](../core/two-pointers-ends.md).

*Deciding detail:* is the input sorted, and is extra memory allowed? Unsorted → a hash map of values seen ([5.1](../core/hash-maps.md)). Sorted and O(1) memory → two pointers from
both ends ([6.1](../core/two-pointers-ends.md)). Sorting an unsorted list first also works, but loses the original indices unless you keep them.

## Subarray, substring or subsequence?

[Longest Substring Without Repeating Characters (3)](../core/sliding-window-variable.md) and [Longest Common Subsequence (1143)](../dp/dp-2d.md).

*Deciding detail:* must the chosen elements be *next to each other*? Substring and subarray mean yes: a window or prefix sums. Subsequence means no (gaps are
allowed, order kept): almost always DP ([28.1](../dp/dp-2d.md), [28.3](../dp/lis.md)).

## Longest increasing: subsequence or consecutive run?

[Longest Increasing Subsequence (300)](../dp/lis.md) and [Longest Consecutive Sequence (128)](../core/hash-maps.md).

*Deciding detail:* does order in the list matter? LIS keeps the list's order and skips items: DP or patience sorting ([28.3](../dp/lis.md)). Longest Consecutive Sequence ignores
the order completely and asks for values like 4, 5, 6, 7 anywhere: a set, starting only from values whose predecessor is missing ([5.1](../core/hash-maps.md)).

## Fewest steps: BFS or Dijkstra?

[Rotting Oranges (994)](../graphs/bfs-dfs.md) and [Network Delay Time (743)](../graphs/dijkstra.md).

*Deciding detail:* does every step cost the same? Yes → BFS ([21.2](../graphs/bfs-dfs.md)). Different non-negative costs → Dijkstra ([24.1](../graphs/dijkstra.md)). Costs of only 0 and 1 → 0-1 BFS
([24.2](../graphs/zero-one-bfs.md)). A limit on the number of edges, as in [Cheapest Flights Within K Stops (787)](../graphs/bellman-ford-floyd.md) → Bellman–Ford rounds ([24.3](../graphs/bellman-ford-floyd.md)), because Dijkstra's "closest first" ignores the edge count.

## Cycles: directed or undirected?

[Course Schedule (207)](../graphs/topological-sort.md) and [Redundant Connection (684)](../graphs/union-find.md).

*Deciding detail:* do edges have a direction? Prerequisites are directed: a cycle means some task can never start, found with topological sort ([22.1](../graphs/topological-sort.md)). Undirected
edges form a cycle when an edge joins two nodes already connected, found with Union-Find ([23.1](../graphs/union-find.md)).

## Subsets, combinations or permutations?

[Subsets (78)](../recursion/backtracking-subsets.md), [Combinations (77)](../recursion/backtracking-subsets.md), [Permutations (46)](../recursion/backtracking-permutations.md).

*Deciding detail:* does order matter, and is the size fixed? Subsets: any size, order does not matter. Combinations: fixed size k, order does not matter (start each
level after the last chosen index). Permutations: order matters (track which items are used). All three are backtracking ([16.1](../recursion/backtracking-subsets.md), [16.2](../recursion/backtracking-permutations.md)).

## Duplicates in backtracking

[Combination Sum (39)](../recursion/backtracking-subsets.md) and [Combination Sum II (40)](../recursion/backtracking-permutations.md).

*Deciding detail:* can an item be reused, and does the input have duplicates? 39 reuses each number as often as you like, so the recursion stays at the same index.
40 uses each item once and the input has repeated values, so sort and skip equal neighbours at the same level to avoid repeated answers.

## Knapsack: once or many times?

[Partition Equal Subset Sum (416)](../dp/knapsack.md) and [Coin Change (322)](../dp/dp-1d.md).

*Deciding detail:* can each item be used once or unlimited times? Once (0/1 knapsack) → loop capacities from high to low in the one-row version. Unlimited
(coins) → loop from low to high. Getting the loop direction wrong silently changes which problem you solve ([28.2](../dp/knapsack.md), [27.3](../dp/dp-1d.md)).

## Counting ways: order matters or not?

[Coin Change II (518)](../dp/dp-1d.md) and [Combination Sum IV (377)](../dp/dp-1d.md).

*Deciding detail:* are 1 + 2 and 2 + 1 the same way? In Coin Change II they are (combinations): loop over coins outside, amounts inside. In Combination Sum IV
they are different (sequences): amounts outside, coins inside ([27.3](../dp/dp-1d.md)).

## Intervals: merge or remove?

[Merge Intervals (56)](../core/intervals.md) and [Non-overlapping Intervals (435)](../dp/greedy.md).

*Deciding detail:* do you combine overlapping intervals, or throw some away? Merging → sort by start and extend ([13.2](../core/intervals.md)). Removing the fewest so that the rest
do not overlap → greedy by *end* time, keep the interval that finishes first ([26.1](../dp/greedy.md)).

## Top k: heap or sort or quickselect?

[Kth Largest Element in an Array (215)](../recursion/quicksort.md) and [Top K Frequent Elements (347)](../core/counting.md).

*Deciding detail:* how big is k, and is the data a stream? Small k or a stream → a heap of size k, O(n log k) ([19.2](../trees/heap-patterns.md)). One-off on a list → quickselect, O(n) on
average ([15.3](../recursion/quicksort.md)). Frequencies bounded by n → bucket by count, O(n) ([5.2](../core/counting.md)).

## Jump Game: greedy or BFS?

[Jump Game (55)](../dp/greedy.md) and [Jump Game II (45)](../dp/greedy.md).

*Deciding detail:* the first asks *whether* you can reach the end, the second the *fewest jumps*. Both are greedy here ([26.1](../dp/greedy.md)): keep the furthest reachable point,
and for 45 count how many times you have to extend the current reach. The second is really a BFS by levels in disguise, where a "level" is everything reachable with
the same number of jumps.

## Stock problems: one pattern or a state machine?

[Best Time to Buy and Sell Stock (121)](../start/solving-unseen-problems.md) and [Best Time to Buy and Sell Stock with Cooldown (309)](../dp/advanced-dp.md).

*Deciding detail:* how many transactions, and are there rules between them? One transaction → keep the lowest price so far ([0.2](../start/solving-unseen-problems.md)). Unlimited with a cooldown or
a fee → DP over states "holding" and "not holding" ([29.1](../dp/advanced-dp.md)).

## Check yourself

??? question "Longest subarray with sum at most k, all numbers positive. Window or prefix sums?"
    A window works: with positive numbers, growing raises the sum and shrinking lowers it, so 'shrink while the sum is too big' is always correct.

??? question "You wrote a 0/1 knapsack with one row and looped capacities from low to high. What did you actually solve?"
    The unlimited version: an item added at a small capacity can be added again at a larger one in the same pass.

??? question "Directed graph, 'is there a cycle?'. Why is Union-Find the wrong tool?"
    Union-Find ignores direction. A → B and A → C → B form no directed cycle, but Union-Find would report one when it sees that A and B are already connected.

<div class="done-box" data-lesson="37.5"></div>
