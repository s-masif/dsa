# 9.1 Kadane's algorithm and running state

*Core · about 55 minutes · builds on [0.2](../start/solving-unseen-problems.md), [3.3](../foundations/invariants-and-induction.md), [8.1](prefix-sums.md)*

In lesson 0.2, we solved the stock problem by walking through the prices once and remembering one thing: the cheapest price so far. That small idea is
much more general than it looked. The idea: carry a little *state* forward, instead of looking back over everything.

This lesson takes the idea one step further, to one of the most elegant algorithms in the handbook: *Kadane's algorithm* for the largest sum of a
contiguous run.

It is also a preview. This lesson uses one way of thinking: "what is the best answer that ends exactly here, and how does it follow from the best answer
that ended one step earlier?". That way of thinking is the centre of *dynamic programming*, the subject of Part VI. Kadane's algorithm is dynamic programming
in its smallest possible form, with only one number to remember.

## The problem

Find the largest sum of a non-empty contiguous subarray. For `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`, the answer is 6, from `[4, -1, 2, 1]`.

The brute force tries every start, and extends to every end, keeping a running sum as it goes:

```python
--8<-- "dsa/u08_prefix.py:kadane-brute"
```

That is O(n²).

Prefix sums from lesson 8.1 can also do it in O(n): keep the smallest prefix sum seen so far, and subtract it from the current one. That is exactly the stock
problem again. But Kadane's way of looking at it is the one that extends to other problems, so this lesson teaches that.

## The idea: the best run that ends right here

Instead of asking for the best run anywhere, ask a narrower question at each position: *what is the best sum of a run that ends exactly at position i?* Call it
`best_ending_here`.

**Only two kinds of run end at i:**

1. the run is just `nums[i]` on its own; or
2. the run is some run that ends at i − 1, with `nums[i]` added.

And if we extend a run that ends at i − 1, we should extend the best one. So:

```text
best_ending_here = max(nums[i], best_ending_here + nums[i])
```

In plain words: if the run that you have been building has a negative sum, it can only make things worse. So drop it, and start again at the current number.
Otherwise, keep it and add the current number.

**The overall answer** is the largest `best_ending_here` that you ever see, because every run ends somewhere.

Here is the walk through the example:

| i | nums[i] | start again | extend | best_ending_here | best |
| --- | --- | --- | --- | --- | --- |
| 0 | −2 | −2 | (none) | −2 | −2 |
| 1 | 1 | 1 | −2 + 1 = −1 | 1 | 1 |
| 2 | −3 | −3 | 1 − 3 = −2 | −2 | 1 |
| 3 | 4 | 4 | −2 + 4 = 2 | 4 | 4 |
| 4 | −1 | −1 | 4 − 1 = 3 | 3 | 4 |
| 5 | 2 | 2 | 3 + 2 = 5 | 5 | 5 |
| 6 | 1 | 1 | 5 + 1 = 6 | 6 | 6 |
| 7 | −5 | −5 | 6 − 5 = 1 | 1 | 6 |
| 8 | 4 | 4 | 1 + 4 = 5 | 5 | 6 |

The largest value seen was 6.

<div class="stepper" data-trace="kadane"></div>

```python
--8<-- "dsa/u08_prefix.py:kadane"
```

## Why it works

After the loop handles position i, it keeps two promises:

1. `best_ending_here` is the largest sum of a run that ends at i.
2. `best` is the largest sum of any run that ends at or before i.

**Promise 1 stays true** because of the two-case argument above. Every run that ends at i is either `[nums[i]]` alone, or an extension of a run that ends at i − 1.
The best extension uses the best run that ends at i − 1.

**Promise 2 stays true** because we update `best` whenever promise 1 gives something bigger.

**At the end,** promise 2 says that `best` is the largest sum of any run at all.

**Cost.** **O(n) time and O(1) extra memory**: one pass, and two numbers.

The tests compare it with the brute force on 3,000 random lists, including lists where every number is negative.

## The kinds of running-state problems

Kadane's algorithm is one member of a family. In each case, you walk once and carry a small amount of state. The state summarises "everything useful about the past".
What changes is what the state is.

### A running extreme

The simplest state is a single minimum or maximum so far.

- The stock problem of lesson 0.2 keeps the cheapest price seen.
- "The largest gap between an item and a later, larger item" is the same problem with a different story.

The state answers: "what is the best partner on my left?"

### The best run ending here

That is Kadane's algorithm. The state is the best value of a run that ends exactly at the current position. The update decides between extending and starting again.

These all have this shape: maximum sum, minimum sum (the same with `min`), the longest run of increasing numbers, the longest run without a zero.

### Several pieces of state

Sometimes one number is not enough to summarise the past.

- **The maximum *product* run** is the standard example. A negative number changes the most negative product into the most positive one. So you must carry both the
  largest and the smallest product that ends here. The worked problem 152 below shows it.
- **Problems with several "modes"** (holding a stock or not; having used a skip or not) carry one value for each mode. They lead directly to the *state machines* of
  dynamic programming in lesson 29.1.

## Spotting it in a problem

The signs are:

- "**maximum** (or minimum) **sum subarray**";
- "**best contiguous run**";
- "**best profit**" from one buy and one sell;
- more generally, any problem where the best answer for a run that ends at i depends only on the best answer that ends at i − 1.

**A good test:** can you describe everything that you need to remember about the past in one or two numbers? If yes, a single pass with running state will probably work.
If you need to remember a whole list of past values, you are probably looking at a stack, a window, or full dynamic programming instead.

## Worked problems

### LeetCode 53 · Maximum Subarray (Medium)

This is the problem of the lesson: given `nums`, return the largest sum of a non-empty contiguous subarray. The code above is the solution. What is worth practising is
explaining it out loud. A good explanation has three parts:

1. **The state:** "the best sum of a run that ends here".
2. **The update:** "either start again here, or extend the previous best run, whichever is larger", because a run with a negative sum only makes things worse.
3. **The answer:** the largest state seen, because every run ends somewhere.

**The one bug to avoid is starting `best` at 0.** For `[-3, -1, -2]`, the answer is −1, the single least negative number, because the subarray must not be empty.
Starting at 0 would report 0, which is not the sum of any subarray. Starting both values at `nums[0]` avoids that.

LeetCode's follow-up asks for a divide-and-conquer solution. The straightforward version of that runs in O(n log n), so it is slower. See it as practice for lesson 15.1,
not as a better answer.

### LeetCode 152 · Maximum Product Subarray (Medium)

Now find the largest *product* of a non-empty contiguous subarray. For `[2, 3, -2, 4]`, the answer is 6, from `[2, 3]`.

**Why a direct copy of Kadane fails.** Try to copy Kadane's algorithm directly, keeping only the largest product that ends here. `[-2, 3, -4]` breaks it:

1. The best product that ends at 3 is 3.
2. Extending with −4 gives −12. So the copy would report 3.
3. But the true answer is 24, the product of all three.

The problem: the most *negative* product that ends at 3 is −6, and it becomes the most positive one when multiplied by −4. A negative number swaps the roles of the
largest and the smallest.

**The fix: carry both** the largest and the smallest product of a run that ends here. At each new number, the candidates for both are:

- the number itself (start again);
- the old largest times the number;
- the old smallest times the number.

The new largest is the biggest of the three. The new smallest is the smallest of the three.

```python
--8<-- "dsa/u08_prefix.py:max-product"
```

**Cost.** O(n) time and O(1) extra memory.

**Zeros need no special handling.** When x is 0, all three candidates are 0, or the run starts again at the next number. So a zero cleanly cuts the list into separate
pieces.

**Calculate both new values from the *old* pair before you overwrite either one.** That is why the code builds `candidates` first.

The tests compare it with multiplying out every subarray.

### LeetCode 918 · Maximum Sum Circular Subarray (Medium)

Now the list is *circular*: the item after the last item is the first item again. So a subarray may wrap around the end. Each item may be used at most once. For
`[5, -3, 5]`, the answer is 10, from the wrapping run `[5, 5]`.

**The first idea, and why it fails.** Join the list to a copy of itself, and run Kadane's algorithm on the doubled list. That does not work directly, because a run in
the doubled list could be longer than n and use an item twice. Fixing that needs extra machinery.

**The neat idea** splits the answers into two kinds:

1. **A best run that does not wrap.** Ordinary Kadane finds it.
2. **A run that wraps.** It takes some items from the end and some from the start. So it leaves out a run in the middle. Its sum is the total minus the sum of the
   middle run that it leaves out. To make that as large as possible, leave out the middle run with the *smallest* sum. That is Kadane's algorithm with `min` instead of
   `max`.

So the answer is the larger of "the best ordinary run" and "the total minus the smallest run".

```python
--8<-- "dsa/worked/l09_1.py:lc918"
```

**There is one trap.** If every number is negative, the smallest run is the whole list. Then "total minus smallest run" is 0. That would mean taking no items at all,
which is not allowed. In that case, the answer is the best ordinary run: the single least negative number.

The check `best_max < 0` catches exactly this case. The best ordinary run is negative only when every number is negative.

**Cost.** O(n) time and O(1) extra memory.

The tests compare it with trying every start position and every length around the circle.

## Mistakes people make

1. **Starting `best` at 0.** It returns 0 for an input where every number is negative.
2. **Dropping a run when its sum becomes negative, but not starting the new run at the current number.** That allows an empty subarray.
3. **Tracking only the maximum for products.** That misses cases like `[-2, 3, -4]`.
4. **Updating `hi` and then using the new `hi` to calculate `lo`.** That uses the wrong value.
5. **In the circular version, forgetting the all-negative case.** It returns 0.

## Practice

--8<-- "practice-9.1.md"

## Check yourself

??? question "What does Kadane's algorithm return for [-3, -1, -2], and why must `best` start at nums[0]?"
    −1. The subarray cannot be empty, and starting at 0 would report 0, which is not the sum of any subarray.

??? question "How is lesson 0.2's stock problem the same idea?"
    The profit of selling on day i is price[i] minus the cheapest price before i. The running minimum is the state that is carried forward. Said another way, it is the
    maximum-sum run of the day-to-day price changes.

??? question "In the circular problem, why does the all-negative case need special handling?"
    Then the smallest run is the whole list. So "total minus smallest run" means taking nothing, which gives 0 and is not allowed.

## Follow-ups interviewers ask

??? question "Return the subarray itself, not just the sum."
    Track where the current run started. When the best sum improves, record that start and the current index as the best range.

??? question "Why does Maximum Product Subarray keep both a maximum and a minimum?"
    A negative number changes the smallest product into the largest. So at each step, the new best can come from the old maximum or from the old minimum, times the
    current value.

??? question "What if the array is circular?"
    The best circular subarray either does not wrap (normal Kadane), or it wraps, which equals the total minus the minimum subarray. Take the larger, except when every
    number is negative.
<div class="done-box" data-lesson="9.1"></div>
