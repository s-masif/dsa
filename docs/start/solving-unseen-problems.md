# 0.2 How to solve a problem you've never seen

*Core · about 30 minutes · builds on basic Python (loops, lists, functions)*

**After this lesson you'll be able to** go from "I have no idea" to a working, fast solution by following six small
steps, and you'll have done it once on a real interview problem.

Every later lesson uses these steps. In fact, all the techniques coming up (two pointers, hashing, dynamic programming
and the rest) are answers to one question in step 4: *where is the wasted work?*

## The six steps

1. **Understand.** Say the task back in your own words. What goes in? What should come out?
2. **Examples.** Work through two or three small inputs by hand. Include an awkward one: empty, one item, all equal.
3. **The simple way first.** Write the most obvious solution that's correct, even if it's slow. People call this the
   *brute force* solution. Say roughly how much work it does.
4. **Find the waste.** Look at the simple solution and ask: what is it working out again and again? What is it looking
   at that can't possibly matter?
5. **Improve.** Remove that waste. Usually you do it by *remembering* something you already worked out, or by
   *skipping* things you know can't help.
6. **Test.** Run your examples through the new version, especially the awkward one. Then say how much work it does.

The order matters. It's tempting to jump straight from step 1 to some half-remembered trick. Writing the simple
version first gives you something correct to compare against, a speed to beat, and usually a clear view of the waste.

## Worked example: best time to buy and sell

**The task.** You get a list of a stock's prices, one per day. You may buy once and later sell once. What's the largest
profit you can make? If no profit is possible, the answer is 0.

### Step 1: Understand

Input: a list of numbers `prices`, where `prices[i]` is the price on day `i`. Output: one number. The buy day must come
*before* the sell day, so we can't just take the largest minus the smallest.

### Step 2: Examples

| prices | best trade | answer |
| --- | --- | --- |
| `[7, 1, 5, 3, 6, 4]` | buy at 1 (day 1), sell at 6 (day 4) | 5 |
| `[7, 6, 4, 3, 1]` | prices only fall; don't trade | 0 |
| `[5]` | only one day; no trade possible | 0 |

The second example shows why "largest minus smallest" is wrong: the largest (7) comes *before* the smallest (1).

### Step 3: Brute force

Try every buy day with every later sell day.

```python
--8<-- "dsa/u00_routine.py:brute"
```

For a list of length *n*, the outer loop runs *n* times and the inner loop up to *n* times, so this does on the order of
*n* × *n* = *n*² comparisons. With 100,000 days that's 10 billion steps: far too slow. (Lesson 2.1 makes this
counting precise.)

### Step 4: Find the waste

??? question "Try it first: what does the brute force repeat?"
    Fix a sell day, say day 4 (price 6). The inner loops for different buy days all ask the same thing: *which
    earlier day was cheapest?* For day 4 the brute force checks days 0, 1, 2 and 3. For day 5 it checks days 0 to 4
    again. It recomputes the minimum of the earlier prices from scratch for every sell day.

### Step 5: Improve

If we walk through the days in order and **remember the cheapest price seen so far**, then on each day we already know
the best day to have bought. One pass is enough.

<div class="stepper" data-trace="max-profit"></div>

```python
--8<-- "dsa/u00_routine.py:fast"
```

The order of the two lines inside the loop matters: we first try selling today (using only *earlier* days), then let
today become a candidate buy day for the *future*. Swapping them would allow buying and selling on the same day, which
here gives profit 0 and happens to be harmless, but in many similar problems the same swap is a real bug.

### Step 6: Test and state the cost

- `[7, 1, 5, 3, 6, 4]` gives 5. `[7, 6, 4, 3, 1]` gives 0 because every `price - lowest_so_far` is negative or 0.
- `[]` gives 0 (the loop never runs). `[5]` gives 0 (`5 - inf` is negative infinity, smaller than 0).
- The loop visits each day once and does a constant amount of work, so the cost grows in proportion to *n*. In the
  notation of lesson 2.2: **O(n) time, O(1) extra space**.

The tested version of this code is compared against the brute force on 3,000 random price lists.

## What made this work

The improvement came from one question: *what am I recomputing?* The answer was "the minimum of a growing prefix", and
the fix was to keep it in a variable. You'll meet this move constantly: keeping a running value (lesson 9.1), a count
(lesson 5.2), or a window (lesson 7.1) instead of recomputing it.

## Practice

--8<-- "practice-0.2.md"

## Quick check

??? question "Why must the brute force come before the optimisation, even if you already suspect the trick?"
    It gives you a correct answer to test against, a cost to beat, and it shows you the exact repeated work that the
    trick removes. In an interview it also shows the interviewer you can always produce a working solution.

??? question "In the fast version, what goes wrong if `lowest_so_far` starts at 0 instead of infinity?"
    Then every `price - 0` is the price itself, so `[7, 6, 4, 3, 1]` would return 7, as if you could buy for free. The
    starting value must mean "no day seen yet", which infinity does: any real price is smaller.

<div class="done-box" data-lesson="0.2"></div>
