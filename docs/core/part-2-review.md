# Part II review

*Core · several sessions · builds on all of Part II*

Every lesson in Part II told you which technique it was about, so every problem in it came with a big hint. Real interviews don't. The
problems on this page are a mix from the whole part, and the skill they practise is choosing the technique yourself from the problem
statement, which is exactly what an interview tests.

## How to use this page

1. Read only the problem's one-line summary below and the full statement on LeetCode. Don't open the hint.
2. Follow the routine from [lesson 0.2](../start/solving-unseen-problems.md): examples, brute force, find the waste.
3. Use the clue table below to pick a technique, and say *why* it fits.
4. Only then open the hint and compare.

If you get stuck, that's the review working: go back to the lesson the hint points to, re-solve its foundation
problem, then return.

## From clues to techniques

These are starting points, not rules. Several techniques often work; compare their costs.

| If the problem says or implies… | First try | Lesson |
| --- | --- | --- |
| "have I seen it?", duplicates, a complement in an unsorted array | Hash set / hash map | [5.1](hash-maps.md) |
| anagram, frequency, "most common", grouping by a property | Counting, signature as a key | [5.2](counting.md) |
| sorted array, pair / triple with a sum, palindrome | Two pointers from both ends | [6.1](two-pointers-ends.md) |
| in place, remove / compact, keep the order | Read and write pointers | [6.2](two-pointers-same-direction.md) |
| contiguous block of fixed length k | Fixed sliding window | [7.1](sliding-window-fixed.md) |
| longest / shortest contiguous block with a monotonic rule, positive numbers | Variable sliding window | [7.2](sliding-window-variable.md) |
| many range-sum queries; left part and right part | Prefix sums | [8.1](prefix-sums.md) |
| subarray sum equals / divisible by k, negative numbers allowed | Prefix sums + hash map | [8.2](prefix-sums-hash-map.md) |
| many range updates, then read everything | Difference array | [8.3](difference-arrays.md) |
| best contiguous sum or product | Kadane's running state | [9.1](kadane.md) |
| nesting, matching, "most recent unfinished" | Stack | [10.1](stacks.md) |
| process in arrival order | Queue (deque) | [10.2](queues.md) |
| next / previous greater or smaller | Monotonic stack | [10.3](monotonic-stack.md) |
| max or min of every window | Monotonic deque | [10.4](monotonic-deque.md) |
| linked list: reverse, middle, cycle, k-th from end | Pointer techniques | [11.2](linked-list-techniques.md) |
| sorted data, find a value or a boundary, O(log n) required | Binary search / bounds | [12.1](binary-search.md), [12.2](bounds.md) |
| "minimum value that's enough", monotonic yes/no check | Binary search on the answer | [12.3](binary-search-answer.md) |
| order doesn't matter, closest / overlapping / grouping | Sort first | [13.1](sorting-as-a-tool.md) |
| ranges, meetings, overlap, rooms | Sort by start, sweep | [13.2](intervals.md) |

### Questions that separate look-alikes

- *Sliding window or prefix sums + hash map?* Can numbers be negative (or zero, for "at least" rules)? Then the
  window rule isn't monotonic: use prefix sums.
- *Hash map or two pointers for a pair?* Is the input sorted, or is O(1) extra space required? Two pointers.
  Must original indices be returned from unsorted input? Hash map.
- *Monotonic stack or deque?* Do items also expire from the old end (a window)? Deque.
- *Binary search on an array or on the answer?* Are you looking for a position in given data, or for the smallest
  number that makes a check succeed?

## Mixed practice

--8<-- "practice-II.R.md"

Also revisit any **stretch** or **interview** problem from Part II lessons that you skipped.

## Check yourself

??? question "A problem asks for the longest subarray with sum at most k; values can be negative. Which technique, and why not the other obvious one?"
    Not a sliding window: with negative values, removing an item can increase the sum, so shrinking isn't safe.
    Prefix sums are the starting point: you need the earliest i with prefix[i] ≥ prefix[j + 1] − k. Finding it
    quickly needs one more idea (binary search over running prefix maximums), so this is harder than "equals k",
    which needs only a hash map.

??? question "Which three techniques in Part II rely on 'each item is added once and removed at most once' for their O(n) cost?"
    The variable sliding window, the monotonic stack and the monotonic deque (the two-stack queue too).

<div class="done-box" data-lesson="II.R"></div>
