# 9.1 Kadane's algorithm and running state

*Core · about 55 minutes · builds on [0.2](../start/solving-unseen-problems.md), [3.3](../foundations/invariants-and-induction.md), [8.1](prefix-sums.md)*

In lesson 0.2 we solved the stock problem by walking through the prices once and remembering one thing: the cheapest
price so far. That small idea, carrying a little bit of state forward instead of looking back over everything, is
much more general than it looked. This lesson takes it one step further, to one of the prettiest algorithms in the
handbook: Kadane's algorithm for the largest sum of a contiguous run.

It's also a preview. The way of thinking in this lesson, "what's the best answer that ends exactly here, and how does
it follow from the best answer that ended one step earlier?", is the heart of dynamic programming, which is the
subject of Part VI. Kadane's algorithm is dynamic programming in its smallest possible form, with only one number to
remember.

## The problem

Find the largest sum of a non-empty contiguous subarray. For `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` the answer is 6, from
`[4, -1, 2, 1]`. The brute force tries every start and extends to every end, keeping a running sum as it goes:

```python
--8<-- "dsa/u08_prefix.py:kadane-brute"
```

That's O(n²). Prefix sums from lesson 8.1 can do it in O(n) too, by keeping the smallest prefix sum seen so far and
subtracting it from the current one, which is exactly the stock problem again. But Kadane's way of looking at it is the
one that generalises, so let's learn that.

## The idea: the best run that ends right here

Instead of asking for the best run anywhere, ask a narrower question at each position: what's the best sum of a run
that ends *exactly* at position i? Call it `best_ending_here`. There are only two kinds of run that end at i. Either the
run is just `nums[i]` on its own, or it's some run ending at i − 1 with `nums[i]` added on. And if we're extending a
run that ends at i − 1, we may as well extend the best one. So:

```text
best_ending_here = max(nums[i], best_ending_here + nums[i])
```

In plain words: if the run you've been building has a negative sum, it can only drag things down, so drop it and start
fresh at the current number. Otherwise, keep it and add the current number. The overall answer is the largest
`best_ending_here` you ever see, because every run ends somewhere.

Let's run it on the example. Start at −2: the best run ending there is −2. At 1: starting fresh (1) beats extending
(−2 + 1 = −1), so 1. At −3: extending gives −2, starting fresh gives −3, so −2. At 4: starting fresh (4) beats extending
(2), so 4. Then −1 gives 3, 2 gives 5, 1 gives 6, −5 gives 1, and 4 gives 5. The largest value seen was 6.

<div class="stepper" data-trace="kadane"></div>

```python
--8<-- "dsa/u08_prefix.py:kadane"
```

## Why it works

The loop keeps two promises after handling position i. First, `best_ending_here` is the largest sum of a run that ends
at i. Second, `best` is the largest sum of any run that ends at or before i. The first promise holds after each step by
the two-case argument above: every run ending at i is either `[nums[i]]` alone or an extension of a run ending at
i − 1, and the best extension uses the best run ending at i − 1. The second promise holds because we update `best`
whenever the first one gives something bigger. At the end, the second promise says `best` is the largest sum of any
run at all.

The cost is **O(n) time and O(1) extra memory**: one pass, two numbers. The tests compare it with the brute force on
3,000 random lists, including lists where every number is negative.

## The kinds of running-state problems

Kadane's algorithm is one member of a family. In each case you walk once and carry a small amount of state that
summarises "everything useful about the past". What changes is what the state is.

### A running extreme

The simplest state is a single minimum or maximum so far. The stock problem of lesson 0.2 keeps the cheapest price
seen; "the largest gap between an item and a later, larger item" is the same problem with a different story. The state
answers "what's the best partner to my left?"

### The best run ending here

That's Kadane's algorithm. The state is the best value of a run that ends exactly at the current position, and the
update decides between extending and restarting. Maximum sum, minimum sum (the same with `min`), longest run of
increasing numbers, longest run without a zero: all of them have this shape.

### Several pieces of state

Sometimes one number isn't enough to summarise the past. The maximum *product* run is the standard example: a negative
number turns the most negative product into the most positive one, so you have to carry both the largest and the
smallest product ending here. The worked problem 152 below shows it. Problems where you can be in one of several
"modes" (holding a stock or not, having used a skip or not) carry one value per mode, and they lead straight into the
state machines of dynamic programming in lesson 29.1.

## Spotting it in a problem

The signals are "**maximum** (or minimum) **sum subarray**", "**best contiguous run**", "**best profit**" from one buy
and one sell, and more generally any problem where the best answer for a run ending at i depends only on the best answer
ending at i − 1. A good test: can you describe everything you need to remember about the past in one or two numbers?
If yes, a single pass with running state will likely work. If you find you need to remember a whole list of past
values, you're probably looking at a stack, a window or full dynamic programming instead.

## Worked problems

### LeetCode 53 · Maximum Subarray (Medium)

This is the problem of the lesson: given `nums`, return the largest sum of a non-empty contiguous subarray. The code
above is the solution, and what's worth practising is explaining it out loud. A good explanation has three parts. The
state is "the best sum of a run that ends here". The update is "either start fresh here or extend the previous best
run, whichever is larger", because a run with a negative sum only hurts. The answer is the largest state seen, because
every run ends somewhere.

The one bug to avoid is starting `best` at 0. For `[-3, -1, -2]` the answer is −1, the single least negative number,
because the subarray must not be empty. Starting at 0 would report 0, which isn't the sum of any subarray. Starting both
values at `nums[0]` avoids that. LeetCode's follow-up asks for a divide-and-conquer solution; the straightforward version of
that runs in O(n log n), so it's slower, and it's best seen as practice for lesson 15.1 rather than a better answer.

### LeetCode 152 · Maximum Product Subarray (Medium)

Now find the largest *product* of a non-empty contiguous subarray. For `[2, 3, -2, 4]` the answer is 6, from `[2, 3]`.

Try to copy Kadane's algorithm directly, keeping only the largest product ending here, and `[-2, 3, -4]` breaks it. The
best product ending at 3 is 3, and extending with −4 gives −12, so the copy would report 3. But the true answer is 24,
the product of all three. The problem is that the most *negative* product ending at 3, which is −6, becomes the most
positive one when multiplied by −4. A negative number swaps the roles of the largest and the smallest.

So carry both: the largest and the smallest product of a run ending here. At each new number, the candidates for both
are the number itself (starting fresh), the old largest times the number, and the old smallest times the number. The new
largest is the biggest of the three and the new smallest is the smallest of the three.

```python
--8<-- "dsa/u08_prefix.py:max-product"
```

The time is O(n) and the extra memory is O(1). Zeros need no special handling: when x is 0, all three candidates are 0
or the run restarts at the next number, so a zero cleanly cuts the list into independent pieces. Computing both new
values from the *old* pair before overwriting either is important, which is why the code builds `candidates` first. The
tests compare it with multiplying out every subarray.

### LeetCode 918 · Maximum Sum Circular Subarray (Medium)

Now the list is circular: the item after the last one is the first one again, so a subarray may wrap around the end. Each
item may be used at most once. For `[5, -3, 5]` the answer is 10, from the wrapping run `[5, 5]`.

The first idea is to glue the list to a copy of itself and run Kadane's algorithm on the doubled list. That doesn't work
directly, because a run in the doubled list could be longer than n and use an item twice. Fixing that needs extra
machinery.

The neat idea is to split the answers into two kinds. A best run that *doesn't* wrap is found by ordinary Kadane. A run
that *does* wrap takes some items from the end and some from the start, which means it leaves out a run in the middle.
Its sum is the total minus the sum of the middle run it leaves out. To make that as large as possible, leave out the
middle run with the *smallest* sum, which is Kadane's algorithm with `min` instead of `max`. So the answer is the larger
of "the best ordinary run" and "the total minus the smallest run".

```python
--8<-- "dsa/worked/l09_1.py:lc918"
```

There's one trap. If every number is negative, the smallest run is the whole list, and "total minus smallest run" is 0,
which corresponds to taking no items at all, and that's not allowed. In that case the best ordinary run, the single
least negative number, is the answer. The check `best_max < 0` catches exactly this case, since the best ordinary run is
negative only when every number is negative. The time is O(n) and the extra memory O(1). The tests compare it with
trying every start position and every length around the circle.

## Mistakes people make

Starting `best` at 0 returns 0 for all-negative input. Resetting a run when its sum turns negative but then not starting
the new run at the current number allows an empty subarray. Tracking only the maximum for products misses cases like
`[-2, 3, -4]`. Updating `hi` and then using the new `hi` to compute `lo` uses the wrong value. And in the circular
version, forgetting the all-negative case returns 0.

## Practice

--8<-- "practice-9.1.md"

## Check yourself

??? question "What does Kadane's algorithm return for [-3, -1, -2], and why must `best` start at nums[0]?"
    −1. The subarray can't be empty, and starting at 0 would report 0, which isn't the sum of any subarray.

??? question "How is lesson 0.2's stock problem the same idea?"
    The profit of selling on day i is price[i] minus the cheapest price before i, and the running minimum is the state
    carried forward. Put another way, it's the maximum-sum run of the day-to-day price changes.

??? question "In the circular problem, why does the all-negative case need special handling?"
    The smallest run is then the whole list, so "total minus smallest run" describes taking nothing, which gives 0
    and isn't allowed.

## Follow-ups interviewers ask

??? question "Return the subarray itself, not just the sum."
    Track where the current run started; when the best sum improves, record that start and the current index as the best range.

??? question "Why does Maximum Product Subarray keep both a maximum and a minimum?"
    A negative number turns the smallest product into the largest. So at each step the new best can come from the old maximum or the old minimum times the
    current value.

??? question "What if the array is circular?"
    The best circular subarray either doesn't wrap (normal Kadane) or wraps, which equals the total minus the minimum subarray. Take the larger, except
    when every number is negative.
<div class="done-box" data-lesson="9.1"></div>
