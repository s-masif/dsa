# 36.4 Worked mock interviews

*Core · about 60 minutes · builds on Parts II to VI and lessons 36.1 to 36.3*

This lesson plays the whole routine out on three problems, as it would sound in a real interview:

- what to say first;
- where the waste is found;
- how the code is written and tested;
- how the follow-up questions go.

Try each problem yourself first, with a 35-minute timer, before you read its walkthrough.

## Mock 1: longest run of consecutive values

*Given an unsorted list of integers, return the length of the longest run of consecutive values (for example 1, 2, 3,
4), in O(n) time.* (LeetCode [128](https://leetcode.com/problems/longest-consecutive-sequence/).)

??? note "Walkthrough"
    **Clarify.** Duplicates? (Yes; they do not extend a run.) Empty list? (Return 0.) Negative numbers? (Yes.)

    **Examples.** `[100, 4, 200, 1, 3, 2]` → 4 (1, 2, 3, 4). `[]` → 0. `[5, 5]` → 1.

    **Brute force.** Sort the distinct values and count runs of +1 steps: O(n log n).

    ```python
    --8<-- "dsa/u36_mocks.py:consecutive-sort"
    ```

    **Find the waste.** The interviewer asks for O(n), so sorting must go.

    - Sorting gives us "what comes next?". A set answers "is x + 1 present?" in O(1), without sorting.
    - But walking forwards from **every** value repeats work: from 2, we count 3 and 4 again.
    - The fix: only start counting at values that **begin** a run. Those are the values whose x − 1 is absent.

    ```python
    --8<-- "dsa/u36_mocks.py:consecutive-set"
    ```

    **Defend the cost.** "There is a while loop inside a for loop. But each value is counted inside a while loop only once, because the while loop runs only from
    the start of its run. So the total is O(n), with O(n) space for the set."

    **Follow-up.** *"What if memory is tight?"* Then sorting in place is O(1) extra space and O(n log n) time. That is a trade-off worth stating explicitly.

## Mock 2: a key-value store with history

*Design `set(key, value, timestamp)` and `get(key, timestamp)`, which returns the value set for that key at the latest
time at or before `timestamp`, or "" if none. Timestamps for `set` arrive in increasing order.* (LeetCode
[981](https://leetcode.com/problems/time-based-key-value-store/).)

??? note "Walkthrough"
    **Clarify.** Increasing timestamps per key? (Yes, guaranteed.) How many calls? (Up to 2 × 10⁵.)

    **Brute force.** Store every (timestamp, value) for each key in a list. `get` scans the list backwards: O(n) for each get.

    **Find the waste.** The list for each key is **already sorted** by timestamp, because sets arrive in order. A sorted list plus "latest at or before t" is a
    boundary search (lesson 12.2): the first timestamp **greater** than t, minus one.

    ```python
    --8<-- "dsa/u36_mocks.py:time-map"
    ```

    **Cost.** `set` is O(1) amortized. `get` is O(log m), for m entries of that key. Space: O(total sets).

    **Follow-ups.**

    - *"What if timestamps can arrive out of order?"* Appending no longer keeps the list sorted. Inserting in sorted position costs O(m) for each set with a list
      (lesson 4.1). So discuss a balanced tree or `SortedList`.
    - *"What if old versions can be deleted?"* Discuss keeping only the last k versions.

## Mock 3: maximum profit from non-overlapping jobs

*Jobs have start time, end time and profit. Choose jobs that do not overlap (a job may start exactly when another ends)
to maximise total profit.* (LeetCode [1235](https://leetcode.com/problems/maximum-profit-in-job-scheduling/).)

??? note "Walkthrough"
    **Clarify.** Up to 5 × 10⁴ jobs; times up to 10⁹. So no table indexed by time is possible.

    **Recognise.** It looks like interval scheduling (lesson 26.1). But with **profits**, the earliest-end greedy fails: one long, valuable job can be better than
    several short ones. Choices interact → DP.

    **Brute force.** Sort by start. For each job, skip it, or take it if it starts after the last taken job ends. Exponential.

    ```python
    --8<-- "dsa/u36_mocks.py:jobs-brute"
    ```

    **State and recurrence.** Sort by **end** time. `best[i]` = max profit using only the first i jobs. The last job i is either:

    - skipped: `best[i − 1]`; or
    - taken. Then everything before it must end by its start. The jobs that end at or before that start form a **prefix** of the sorted list, found by binary
      search.

    ```python
    --8<-- "dsa/u36_mocks.py:jobs"
    ```

    **Defend.** "Sorting is O(n log n). Each of n states does one binary search, O(log n). Total: O(n log n) time, O(n) space. Correctness: every optimal set either
    uses the last job or not. In both cases, the remaining jobs form an earlier prefix whose best value is already calculated."

    **Follow-up.** *"Return the chosen jobs too."* Record the decision at each i. Then walk back from the end.

All three walkthrough solutions are checked against brute force on random inputs.

## What to take from these

Each mock followed the same path: **clarify → example → brute force → name the waste → technique → code → defend the cost → follow-up**.

When you practise, try to make that path visible to the interviewer, aloud.

<div class="done-box" data-lesson="36.4"></div>
