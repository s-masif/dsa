# 27.2 From memoization to tables

*Core · about 50 minutes · builds on [27.1](memoization.md)*

A memoized recursion is often the quickest way to a correct dynamic programming solution. So that is where you should start.

But there is a second way to write the same calculation, and in interviews you will often be asked for it. Instead of recursing from the top and caching on the way back,
**fill a table from the bottom up**: start with the base cases, and work towards the answer.

The two forms calculate exactly the same values. The table form has these advantages:

- it avoids Python's recursion limit;
- it removes the overhead of function calls;
- it makes the running time obvious immediately;
- most usefully, it often shows that you only need the last few entries of the table. Then the memory can shrink from O(n) to O(1).

This lesson shows the conversion step by step. Then it uses it on two problems that are the house robber in disguise.

## The recipe

The conversion always follows four steps:

1. Make an array with one entry for each state.
2. Fill in the base cases.
3. Fill in the rest *in an order where every entry's dependencies are already filled*.
4. Read the answer from the entry for the starting state.

**The third step is the only one that needs thought.** In the house robber, `best(i)` depends on `best(i + 1)` and `best(i + 2)`. Those are to its *right*. So the table must be filled from right
to left:

<div class="stepper" data-trace="rob-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:rob-table"
```

**Two extra entries at the end,** `best[n]` and `best[n + 1]`, hold the base case 0. So the formula works for the last two houses without any special cases.

**Cost.** The loop is clearly O(n).

## Saving space

Look at what each step reads: only the two entries just after the current one. Everything further right is never looked at again.

So instead of a whole table, keep just two variables, the "next" and "next but one" values, and slide them along:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-o1"
```

That is **O(1) memory**.

This step, "keep only what the recurrence still needs", works whenever each entry depends on a fixed number of nearby entries. It is the reason why the table form is worth knowing.

All four versions of the house robber (the brute force, the memoized recursion, the table and the two variables) are checked against trying every allowed set of houses.

## Top-down or bottom-up?

| | Memoization (top-down) | Tabulation (bottom-up) |
| --- | --- | --- |
| writing it | straight from the recurrence, with no thought about order | needs a fill order |
| which states | only states that are actually reachable from the start, which can be far fewer than all of them | every state, whether needed or not |
| drawbacks | Python's recursion limit for deep chains; saving memory is difficult | none of those |
| memory savings | difficult | easy, when each entry depends only on nearby ones |

**In an interview, a strong approach is:**

1. write the recurrence first;
2. then the memoized version;
3. change to a table if asked, or if the recursion would be too deep.

Saying which order the table must be filled in, and why, shows that you understand the dependencies. That is the heart of DP.

## The kinds of conversions

**One-dimensional, nearby dependencies.** Each entry depends on the previous one or two: house robber, climbing stairs, Fibonacci. Fill in one direction, and shrink to a couple of variables.

**One-dimensional, far dependencies.** Each entry depends on many earlier entries. Examples: coin change (all amounts minus a coin), word break (all earlier cut points). Fill in order, but keep
the whole table (lesson 27.3).

**Two-dimensional.** Each entry depends on its neighbours above, left, and above-left: strings and grids. Fill row by row, and often shrink to one or two rows (lesson 28.1).

**Reducing a new problem to an old table.** Sometimes the most clever step happens *before* any table: you notice that a new problem is an old one in disguise. Both worked problems below are the
house robber again.

## Spotting it in a problem

You will change to a table when:

- a memoized solution would recurse too deeply (n in the tens of thousands);
- the interviewer asks for an iterative solution, or for less memory;
- the dependencies are simple enough that the loop is clearer than the recursion.

## Worked problems

### LeetCode 213 · House Robber II (Medium)

Now the houses stand in a *circle*. So the first and last houses are neighbours. What is the most that you can take?

**The circle adds one new constraint:** you cannot rob both the first and the last house. That splits all valid choices into two groups:

- **The last house is left alone.** Then the problem is an ordinary row of houses, without it.
- **The first house is left alone.** Then it is an ordinary row, without that one.

(Choices that skip both are in both groups. That is fine.) So solve the straight-row problem twice, and take the larger answer.

```python
--8<-- "dsa/worked/l27_2.py:lc213"
```

**Cost.** Two O(n) passes, with O(1) memory each.

**The one-house case needs its own line.** Removing the first or last house would leave nothing.

Breaking a circle by trying "without the first" and "without the last" is a method that comes up in other circular problems too.

The tests compare it with trying every allowed set of houses around the circle.

### LeetCode 740 · Delete and Earn (Medium)

You get a list of numbers. Each move, you choose a number x, earn x points, and must delete every copy of x − 1 and x + 1. What is the most that you can earn?

At first, this does not look like the house robber at all. But notice two things:

1. **When you take one copy of x, you might as well take every copy,** because x − 1 and x + 1 are already gone. So taking value x earns `x × (number of copies of x)`.
2. **Taking x forbids exactly its two "neighbours" on the number line,** x − 1 and x + 1.

So lay the values out in order, 0, 1, 2, …, up to the largest, with the points that each would earn. The question becomes: choose values with no two neighbours, to make the total as large as
possible. That is the house robber over the number line.

```python
--8<-- "dsa/worked/l27_2.py:lc740"
```

**Cost.** Building `points` is O(n). The robber pass is O(m) for the largest value m. So the total is O(n + m).

The values are at most 10⁴ here, so the list is small. If they could be huge, you would sort the distinct values instead, and only treat neighbours that differ by exactly 1 as conflicting.

The tests compare it with trying every set of distinct values that contains no two consecutive numbers.

## Mistakes people make

1. **Filling the table in the wrong order.** It reads entries that have not been calculated yet. That gives wrong answers without any warning, because they are still 0.
2. **Making the table without room for the base cases.** It leads to index errors or special cases.
3. **Shrinking to variables when an entry depends on far-away entries.** It breaks the recurrence.
4. **In circular problems, forgetting the single-house case.** It returns 0 from two empty rows.

## Practice

--8<-- "practice-27.2.md"

## Check yourself

??? question "If `best(i)` depended on `best(i − 1)` and `best(i − 2)`, in which direction would you fill the table?"
    From small i to large i, so that the smaller indices are ready first.

??? question "Why does House Robber II solve two straight rows?"
    The first and last houses cannot both be robbed. So every valid choice leaves out at least one of them, and each case is an ordinary row.

??? question "How does Delete and Earn become the house robber?"
    Taking a value takes all its copies, and forbids the values one above and one below. So the values 0..max are houses with the "no neighbours" rule.

## Follow-ups interviewers ask

??? question "How do you decide the order to fill the table?"
    Every entry must be filled after the entries that it reads. Look at the recurrence: if f[i] uses f[i − 1] and f[i − 2], go up in i. If it uses f[i + 1], go down.

??? question "Can you always shrink the table to a few variables?"
    When each entry depends only on a fixed number of previous ones, yes. If the answer needs the whole table (for rebuilding a path), keep it, or store the decisions.

??? question "How would you return the actual choices, not just the best value?"
    Store which option won at each state, or calculate it again from the finished table. Then walk back from the final state.
<div class="done-box" data-lesson="27.2"></div>
