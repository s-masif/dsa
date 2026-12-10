# 0.2 How to solve a problem you've never seen

*Core · about 30 minutes · builds on basic Python (loops, lists, functions)*

Most of this handbook teaches techniques: two pointers, hashing, binary search, dynamic programming and so on. But no technique helps if you
freeze in front of a problem you've never seen. This lesson is about the routine to follow *before* any technique comes to mind, a routine
that gets you from "I have no idea" to a working, fast solution in six small steps. We'll practise it once, slowly, on a real interview
problem.

It's worth saying now what the rest of the handbook is, seen from here. Almost every technique coming up is an answer to one question in step 4
of this routine: *where is the wasted work?* Keep that question in mind, and the techniques will feel less like tricks and more like answers.

## The six steps

The steps are a list because you'll want to come back to them:

1. **Understand.** Say the task back in your own words. What goes in? What should come out? What exactly is allowed?
2. **Examples.** Work through two or three small inputs by hand, including an awkward one: empty, a single item, all items equal.
3. **The simple way first.** Write the most obvious solution that's correct, however slow. This is usually called the *brute force*. Say roughly
   how much work it does.
4. **Find the waste.** Look at the simple solution and ask what it works out again and again, or what it looks at that can't possibly matter.
5. **Improve.** Remove that waste, usually by *remembering* something you've already worked out, or by *skipping* things you know can't help.
6. **Test.** Run your examples through the new version, especially the awkward one, and state how much work it does.

The order matters more than it seems. It's tempting to jump from step 1 straight to some half-remembered trick. Writing the simple version first gives
you a correct answer to compare against, a speed to beat, and, most of the time, a clear view of exactly where the waste is. In an interview it also
shows that you can always produce *something* that works.

## Worked example: Best Time to Buy and Sell Stock (LeetCode 121, Easy)

You get a list of a stock's prices, one per day. You may buy once, and later sell once. What's the largest profit you can make? If no profit is possible,
the answer is 0.

### Step 1: understand

The input is a list `prices`, where `prices[i]` is the price on day i, and the output is one number. The detail that matters: the buy day must come *before*
the sell day. So the answer isn't simply "largest price minus smallest price".

### Step 2: examples

With `[7, 1, 5, 3, 6, 4]`, the best trade is to buy at 1 on day 1 and sell at 6 on day 4, for a profit of 5. With `[7, 6, 4, 3, 1]`, prices only fall, so you
don't trade and the answer is 0. With `[5]` there's only one day, so no trade is possible: 0. The second example shows why "largest minus smallest" is wrong:
there the largest price, 7, comes *before* the smallest, 1.

### Step 3: the simple way

Try every buy day with every later sell day.

```python
--8<-- "dsa/u00_routine.py:brute"
```

For a list of n days, the outer loop runs n times and the inner loop up to n times, so this does on the order of n × n = n² comparisons. With 100,000 days that's
ten billion steps, far too slow. (Lesson 2.1 makes this kind of counting precise.)

### Step 4: find the waste

??? question "Try it first: what does the brute force repeat?"
    Fix a sell day, say day 4 (price 6). The loop over buy days asks the same question each time: *which earlier day was cheapest?* For day 4 the brute force
    checks days 0 to 3. For day 5 it checks days 0 to 4 again. It recomputes the minimum of the earlier prices from scratch for every sell day.

### Step 5: improve

If we walk through the days in order and *remember the cheapest price seen so far*, then on each day we already know the best day to have bought, and one pass is
enough.

<div class="stepper" data-trace="max-profit"></div>

```python
--8<-- "dsa/u00_routine.py:fast"
```

The order of the two lines inside the loop matters. We first try selling today, using only *earlier* days, and only then let today become a candidate buy day for the
future. Swapping them would allow buying and selling on the same day. Here that gives a profit of 0 and happens to be harmless, but in many similar problems the same swap
is a real bug, so it's a good habit to think about which comes first.

### Step 6: test, and state the cost

`[7, 1, 5, 3, 6, 4]` gives 5. `[7, 6, 4, 3, 1]` gives 0, because every `price − lowest_so_far` is negative or 0. The empty list gives 0, because the loop never runs, and `[5]`
gives 0 too. The loop visits each day once and does a constant amount of work, so the cost grows in proportion to n: in the notation of lesson 2.2, **O(n) time and O(1) extra
memory**. The tested version is compared with the brute force on 3,000 random price lists, and with the problem's own examples.

## What made this work

The improvement came from one question: *what am I recomputing?* The answer was "the minimum of a growing beginning of the list", and the fix was to keep it in a variable. You'll
meet this move constantly in different clothes: a running value (lesson 9.1), a count (lesson 5.2), a window (lesson 7.1), a table of earlier answers (Part VI). Each time, the
question that finds it is the same.

## When the routine gets stuck

Sometimes step 4 doesn't reveal anything. Then a few other questions help. Would sorting the input make it easier (lesson 13.1)? Is the input small enough, say 20 items, that
trying every subset is acceptable (lesson 16.1)? Can you guess the answer and check it quickly, and does a bigger guess always work if a smaller one does (lesson 12.3)? Is there
a hidden graph, where the items are places and the rules are roads (lesson 21.1)? The lessons that follow each add one more question to this list, and the reviews at the end of
each part give you practice in choosing among them. When you've finished Part II, read Part IX, [Recognising patterns](../patterns/reading-clues.md): it
collects all of these questions in one place, and shows how to match a new problem to one you've already solved.

## Practice

--8<-- "practice-0.2.md"

## Check yourself

??? question "Why must the brute force come before the optimisation, even if you already suspect the trick?"
    It gives you a correct answer to test against and a cost to beat, and it shows you exactly which repeated work the trick removes. In an interview it also shows you can
    always produce a working solution.

??? question "In the fast version, what goes wrong if `lowest_so_far` starts at 0 instead of infinity?"
    Every `price − 0` is the price itself, so `[7, 6, 4, 3, 1]` would return 7, as if you could buy for free. The starting value must mean "no day seen yet", which infinity
    does, because any real price is smaller.

<div class="done-box" data-lesson="0.2"></div>
