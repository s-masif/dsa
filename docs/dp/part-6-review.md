# Part VI review

*Core · several sessions · builds on Parts II to VI*

This review mixes greedy and dynamic programming problems. So the first decision is which of the two a problem needs.

For every problem below, write these four lines *before* you write code (lesson 27.3):

1. what a state means;
2. what the last decision is;
3. the base cases;
4. the fill order.

Then follow the routine from the [Part II review](../core/part-2-review.md).

## From clues to techniques

| If the problem says or implies… | First try | Lesson |
| --- | --- | --- |
| a local "best next step" with a convincing exchange argument | Greedy | [26.1](greedy.md) |
| max / min / count / possible, choices affect later choices | DP: states + recurrence | [27.1](memoization.md) |
| reach a total from pieces (coins, words, digits) | 1D DP over the total or prefix | [27.3](dp-1d.md) |
| grid paths, two sequences compared | 2D DP | [28.1](dp-2d.md) |
| choose items under a capacity or target sum | Knapsack / subset sum | [28.2](knapsack.md) |
| longest increasing / chain / nesting | LIS | [28.3](lis.md) |
| modes or holding states, tree shape, intervals, small sets | State machine, tree, interval, bitmask DP | [29.1](advanced-dp.md) |

### Questions that separate look-alikes

- *Greedy, or DP?* Try to break the greedy rule on a tiny input. If you can, use DP.
- *DP, or backtracking?* If you need every solution listed, use backtracking. If you need a count or a best value, use DP.
- *Combinations, or sequences?* Does the order of choices matter? It decides the loop order (lesson 27.3).

## Mixed practice

--8<-- "practice-VI.R.md"

<div class="done-box" data-lesson="VI.R"></div>
