# 0.2 How to solve a problem you've never seen

*Core · about 30 minutes · builds on basic Python (loops, lists, functions)*

Most of this handbook teaches techniques: two pointers, hashing, binary search, dynamic programming and many more. But a technique does not
help if you freeze when you see a new problem. This lesson gives you a routine to follow *before* you think of any technique. The routine has
six small steps. It takes you from "I have no idea" to a working, fast solution. We will practise it once, slowly, on a real interview
problem.

First, here is how the rest of the handbook looks from this point. Almost every technique in it answers one question, the question in step 4 of
this routine: *where is the wasted work?* Keep that question in mind. Then the techniques will seem less like tricks and more like answers.

## The six steps

The steps are a numbered list, because you will come back to them often:

1. **Understand.** Say the task again in your own words. What goes in? What must come out? What exactly is allowed?
2. **Examples.** Work through two or three small inputs by hand. Include one difficult input: an empty input, a single item, or all items equal.
3. **The simple way first.** Write the most obvious solution that is correct, even if it is slow. People usually call this the *brute force*. Say
   approximately how much work it does.
4. **Find the waste.** Look at the simple solution. Ask: what does it calculate again and again? What does it look at that cannot matter?
5. **Improve.** Remove that waste. Usually you do this by *remembering* something that you already calculated, or by *skipping* things that you know
   cannot help.
6. **Test.** Run your examples through the new version, especially the difficult one. Then say how much work the new version does.

The order is more important than it seems. It is tempting to go from step 1 directly to a trick that you half remember. But the simple version gives
you three things:

- a correct answer to compare against;
- a speed to beat;
- usually, a clear view of exactly where the waste is.

In an interview, it also shows that you can always produce *something* that works.

## Worked example: Best Time to Buy and Sell Stock (LeetCode 121, Easy)

You get a list of the prices of a stock, one price for each day. You can buy once, and then sell once on a later day. What is the largest profit that
you can make? If you cannot make a profit, the answer is 0.

### Step 1: understand

The input is a list `prices`. `prices[i]` is the price on day i. The output is one number.

One detail is important: the buy day must come *before* the sell day. So the answer is not simply "largest price minus smallest price".

### Step 2: examples

- `[7, 1, 5, 3, 6, 4]`: the best trade is to buy at 1 on day 1 and sell at 6 on day 4. The profit is 5.
- `[7, 6, 4, 3, 1]`: prices only go down, so you do not trade. The answer is 0.
- `[5]`: there is only one day, so no trade is possible. The answer is 0.

The second example shows why "largest minus smallest" is wrong. There, the largest price, 7, comes *before* the smallest price, 1.

### Step 3: the simple way

Try every buy day with every later sell day.

```python
--8<-- "dsa/u00_routine.py:brute"
```

How much work is this? Let n be the number of days. The outer loop runs n times. For each buy day, the inner loop runs up to n times. So the function does
approximately n × n = n² comparisons. With 100,000 days, that is ten billion steps. That is much too slow. (Lesson 2.1 shows how to count steps like this
exactly.)

### Step 4: find the waste

??? question "Try it first: what does the brute force repeat?"
    Choose one sell day, for example day 4 (price 6). The loop over buy days asks the same question each time: *which earlier day was the cheapest?* For day 4,
    the brute force checks days 0 to 3. For day 5, it checks days 0 to 4 again. For every sell day, it calculates the minimum of the earlier prices from the
    start again.

### Step 5: improve

The fix follows directly. Go through the days in order, and *remember the cheapest price seen so far*. Then, on each day, you already know the best day to have
bought. One pass through the list is enough.

<div class="stepper" data-trace="max-profit"></div>

```python
--8<-- "dsa/u00_routine.py:fast"
```

What each important line does:

- `best = 0`: the best profit found so far. It starts at 0, because "do not trade" is always possible.
- `lowest_so_far = float("inf")`: the cheapest price on an earlier day. It starts at infinity, which means "no day seen yet". Every real price is smaller than
  infinity.
- `best = max(best, price - lowest_so_far)`: try to sell today, after buying on the cheapest earlier day.
- `lowest_so_far = min(lowest_so_far, price)`: today becomes a possible buy day for the days that come later.

Here is the walk through `[7, 1, 5, 3, 6, 4]`:

| day | price | profit if we sell today | best | lowest_so_far after the day |
| --- | --- | --- | --- | --- |
| 0 | 7 | 7 − ∞ (no earlier day) | 0 | 7 |
| 1 | 1 | 1 − 7 = −6 | 0 | 1 |
| 2 | 5 | 5 − 1 = 4 | 4 | 1 |
| 3 | 3 | 3 − 1 = 2 | 4 | 1 |
| 4 | 6 | 6 − 1 = 5 | 5 | 1 |
| 5 | 4 | 4 − 1 = 3 | 5 | 1 |

**The order of the two lines inside the loop is important.** First we try to sell today, using only *earlier* days. Only after that does today become a
possible buy day. If you swap the two lines, you allow buying and selling on the same day. In this problem, that gives a profit of 0, so it does no harm. But in
many similar problems, the same swap is a real bug. So it is a good habit to think about which line must come first.

### Step 6: test, and state the cost

- `[7, 1, 5, 3, 6, 4]` gives 5.
- `[7, 6, 4, 3, 1]` gives 0, because every `price − lowest_so_far` is negative or 0.
- The empty list gives 0, because the loop never runs.
- `[5]` gives 0 too.

**The cost.** The loop visits each day once and does a fixed amount of work for each day. So the work grows in proportion to n. In the notation of lesson 2.2,
this is **O(n) time and O(1) extra memory**: the memory is only two variables, whatever the length of the list.

The tested version is compared with the brute force on 3,000 random price lists, and with the examples in the problem.

## What made this work

The improvement came from one question: *what am I calculating again and again?* The answer was "the minimum of the start of the list, which grows by one item
each day". The fix was to keep that minimum in a variable.

You will see this move many times, in different forms:

- a running value (lesson 9.1);
- a count (lesson 5.2);
- a window (lesson 7.1);
- a table of earlier answers (Part VI).

Each time, the question that finds it is the same.

## When the routine gets stuck

Sometimes step 4 does not show any waste. Then other questions can help:

- Would sorting the input make the problem easier (lesson 13.1)?
- Is the input small enough, for example 20 items, that you can try every subset (lesson 16.1)?
- Can you guess the answer and check the guess quickly? If a smaller guess works, does every bigger guess also work (lesson 12.3)?
- Is there a hidden graph, where the items are places and the rules are roads between them (lesson 21.1)?

Each lesson after this one adds one more question to this list. The review at the end of each part gives you practice in choosing among them.

When you finish Part II, read Part IX, [Recognising patterns](../patterns/reading-clues.md). It collects all of these questions in one place, and it shows how to
match a new problem to one that you already solved.

## Practice

--8<-- "practice-0.2.md"

## Check yourself

??? question "Why must the brute force come before the optimisation, even if you already suspect the trick?"
    It gives you a correct answer to test against and a cost to beat. It also shows you exactly which repeated work the trick removes. In an interview, it shows
    that you can always produce a working solution.

??? question "In the fast version, what goes wrong if `lowest_so_far` starts at 0 instead of infinity?"
    Then every `price − 0` is the price itself. So `[7, 6, 4, 3, 1]` returns 7, as if you could buy for free. The starting value must mean "no day seen yet".
    Infinity means that, because every real price is smaller.

<div class="done-box" data-lesson="0.2"></div>
