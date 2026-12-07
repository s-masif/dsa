# Part VI review

*Core · several sessions · builds on Parts II to VI*

**After this review you'll be able to** decide between greedy and DP yourself, and write the state and recurrence before
any code.

For every problem below, write these four lines **before** coding: what a state means, the last decision, the base
cases, and the fill order (lesson 27.3). Then the routine from the [Part II review](../core/part-2-review.md).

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

- **Greedy or DP?** Try to break the greedy rule on a tiny input. If you can, use DP.
- **DP or backtracking?** Need every solution listed: backtracking. Need a count or a best value: DP.
- **Combinations or sequences?** Does the order of choices matter? It decides the loop order (lesson 27.3).

## Mixed practice

--8<-- "practice-VI.R.md"

<div class="done-box" data-lesson="VI.R"></div>
