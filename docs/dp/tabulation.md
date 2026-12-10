# 27.2 From memoization to tables

*Core · about 50 minutes · builds on [27.1](memoization.md)*

A memoized recursion is often the quickest way to a correct dynamic programming solution, so it's where you should start. But there's a
second way to write the same computation, and in interviews you'll often be asked for it: instead of recursing from the top and caching on
the way back, fill a table from the bottom up, starting with the base cases and working towards the answer.

The two forms compute exactly the same values. The table form avoids Python's recursion limit, removes the overhead of function calls,
makes the running time obvious at a glance, and, most usefully, often reveals that you only need the last few entries of the table, so that
the memory can shrink from O(n) to O(1). This lesson shows the conversion step by step, and then uses it on two problems that are the house
robber in disguise.

## The recipe

The conversion always follows four steps. Make an array with one entry for each state. Fill in the base cases. Fill in the rest *in an
order where every entry's dependencies are already filled*. And read the answer from the entry for the starting state.

The third step is the only one that needs thought. In the house robber, `best(i)` depends on `best(i + 1)` and `best(i + 2)`, which are to its
*right*, so the table must be filled from right to left:

<div class="stepper" data-trace="rob-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:rob-table"
```

Two extra entries at the end, `best[n]` and `best[n + 1]`, hold the base case 0, so the formula works for the last two houses without any
special cases. The loop is plainly O(n).

## Saving space

Look at what each step reads: only the two entries just after the current one. Everything further right is never looked at again. So instead of
a whole table, keep just two variables, the "next" and "next but one" values, and slide them along:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-o1"
```

That's **O(1) memory**. This "keep only what the recurrence still needs" step works whenever each entry depends on a fixed number of nearby
entries, and it's the reason the table form is worth knowing. All four versions of the house robber, the brute force, the memoized recursion, the
table and the two variables, are checked against trying every allowed set of houses.

## Top-down or bottom-up?

Memoization, the top-down form, is written straight from the recurrence, with no thought about order, and it only visits states that are actually
reachable from the start, which can be much fewer than all of them. Its drawbacks are Python's recursion limit for deep chains and the difficulty of
saving memory. Tabulation, the bottom-up form, needs a fill order, and it visits every state whether needed or not, but it has no recursion limit and
makes memory savings easy when each entry depends only on nearby ones.

In an interview, a strong approach is to write the recurrence first, then the memoized version, and convert to a table if asked or if the recursion
would be too deep. Saying which order the table must be filled in, and why, shows that you understand the dependencies, which is the heart of DP.

## The kinds of conversions

**One-dimensional, nearby dependencies.** Each entry depends on the previous one or two: house robber, climbing stairs, Fibonacci. Fill in one
direction, and shrink to a couple of variables.

**One-dimensional, far dependencies.** Each entry depends on many earlier entries, such as coin change (all amounts minus a coin) or word break (all
earlier cut points). Fill in order, but keep the whole table (lesson 27.3).

**Two-dimensional.** Each entry depends on its neighbours above, left, and above-left: strings and grids. Fill row by row, and often shrink to one or
two rows (lesson 28.1).

**Reducing a new problem to an old table.** Sometimes the cleverest step happens *before* any table: you notice that a new problem is an old one in
disguise. Both worked problems below are the house robber again.

## Spotting it in a problem

You'll convert to a table when a memoized solution would recurse too deeply (n in the tens of thousands), when the interviewer asks for an iterative
solution or less memory, or when the dependencies are simple enough that the loop is clearer than the recursion.

## Worked problems

### LeetCode 213 · House Robber II (Medium)

Now the houses stand in a *circle*, so the first and last houses are neighbours. What's the most you can take?

The circle creates one new constraint: you can't rob both the first and the last house. That splits all valid choices into two groups. Either the
last house is left alone, and the problem is an ordinary row of houses without it. Or the first house is left alone, and it's an ordinary row
without that one. (Choices that skip both are in both groups, which is fine.) So solve the straight-row problem twice and take the larger answer.

```python
--8<-- "dsa/worked/l27_2.py:lc213"
```

Two O(n) passes with O(1) memory each. The one-house case needs its own line, because removing the first or last house would leave nothing. Breaking a
circle by trying "without the first" and "without the last" is a trick that comes up in other circular problems too. The tests compare it with trying every
allowed set of houses around the circle.

### LeetCode 740 · Delete and Earn (Medium)

You get a list of numbers. Each move, you pick a number x, earn x points, and must delete every copy of x − 1 and x + 1. What's the most you can earn?

At first this doesn't look like the house robber at all. But notice two things. Once you take one copy of x, you might as well take every copy, because
x − 1 and x + 1 are already gone, so taking value x earns `x × (number of copies of x)`. And taking x forbids exactly its two "neighbours" on the number line,
x − 1 and x + 1. So lay the values out in order, 0, 1, 2, …, up to the largest, with the points each would earn, and the question becomes: choose values with
no two neighbours, to maximise the total. That's the house robber over the number line.

```python
--8<-- "dsa/worked/l27_2.py:lc740"
```

Building `points` is O(n), and the robber pass is O(m) for the largest value m, so the total is O(n + m). The values are at most 10⁴ here, so the list is
small. If they could be huge, you'd sort the distinct values instead and only treat neighbours that differ by exactly 1 as conflicting. The tests compare it
with trying every set of distinct values that contains no two consecutive numbers.

## Mistakes people make

Filling the table in the wrong order reads entries that haven't been computed yet, which silently gives wrong answers because they're still 0. Sizing the
table without room for the base cases leads to index errors or special cases. Shrinking to variables when an entry depends on far-away entries breaks the
recurrence. And in circular problems, forgetting the single-house case returns 0 from two empty rows.

## Practice

--8<-- "practice-27.2.md"

## Check yourself

??? question "If `best(i)` depended on `best(i − 1)` and `best(i − 2)`, in which direction would you fill the table?"
    From small i to large i, so the smaller indices are ready first.

??? question "Why does House Robber II solve two straight rows?"
    The first and last houses can't both be robbed, so every valid choice leaves out at least one of them, and each case is an ordinary row.

??? question "How does Delete and Earn become the house robber?"
    Taking a value takes all its copies and forbids the values one above and one below, so the values 0..max are houses with the "no neighbours" rule.

## Follow-ups interviewers ask

??? question "How do you decide the order to fill the table?"
    Every entry must be filled after the entries it reads. Look at the recurrence: if f[i] uses f[i − 1] and f[i − 2], go up in i; if it uses f[i + 1], go
    down.

??? question "Can you always shrink the table to a few variables?"
    When each entry depends only on a fixed number of previous ones, yes. If the answer needs the whole table (for reconstructing a path), keep it, or
    store the decisions.

??? question "How would you return the actual choices, not just the best value?"
    Store which option won at each state, or recompute it from the finished table, then walk back from the final state.
<div class="done-box" data-lesson="27.2"></div>
