# Part III review

*Core · several sessions · builds on Parts II and III*

Part III gave you recursion, recursion trees, three sorting algorithms and the backtracking template. In this review, you decide by yourself which of these a
problem needs:

- recursion that divides the input;
- recursion that tries every choice;
- or, after all, one of the Part II patterns.

Use the same method as in the [Part II review](../core/part-2-review.md):

1. Read the problem.
2. Do the routine.
3. Choose a technique, and say why.
4. Only then open the hint.

## From clues to techniques

| If the problem says or implies… | First try | Lesson |
| --- | --- | --- |
| defined in terms of smaller copies; nested data | Recursion with a base case | [14.1](recursion.md) |
| a recursive formula that repeats subproblems | Recursion + memoization | [14.2](recursion-trees.md) |
| sort, merge sorted parts, count pairs out of order | Merge sort / its merge step | [15.1](merge-sort.md) |
| k-th smallest / largest, median, "top k" without full order | Quickselect (or a heap, 19.2) | [15.3](quicksort.md) |
| small integer range | Counting sort | [15.4](counting-sort.md) |
| "all" subsets, combinations, ways to split, n ≤ about 20 | Backtracking, choose / explore / undo | [16.1](backtracking-subsets.md) |
| all orderings, placements with rules, grid paths without reuse | Backtracking with pruning | [16.2](backtracking-permutations.md) |

### Questions that separate look-alikes

- *Backtracking, or dynamic programming?*
    - Must you *list* every solution? Use backtracking.
    - Do you only need a *count* or the *best* value, and do subproblems repeat? Then memoization (lesson 27.1) may change exponential time into polynomial time.
- *Sort, or select?* If only one rank is needed, selecting is O(n) expected, instead of O(n log n).
- *Recursion depth:* if the input can be 10⁵ long, and the recursion goes one item at a time, plan a loop instead.

## Mixed practice

--8<-- "practice-III.R.md"

## Check yourself

??? question "Generating all subsets of 25 items: feasible?"
    No. 2²⁵ is about 33 million subsets, each up to 25 items long. That is much too slow in Python. Look for a counting or DP formulation, or a "meet in the
    middle" split (lesson 16.3).

<div class="done-box" data-lesson="III.R"></div>
