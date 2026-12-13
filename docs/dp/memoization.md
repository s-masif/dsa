# 27.1 From recursion to memoization

*Core · about 60 minutes · builds on [14.2](../recursion/recursion-trees.md), [16.1](../recursion/backtracking-subsets.md), [26.1](greedy.md)*

Dynamic programming has a reputation as the hardest topic in interviews. It is easy to see why: the finished solutions often look like a mysterious table, filled in by
an even more mysterious formula.

But dynamic programming is not a bag of tricks. It is one way of thinking, used again and again. And it starts with something that you already know how to do:

1. write a recursive function that tries every choice;
2. then remember the answers, so that no question is answered twice.

This lesson builds that way of thinking slowly, on one problem. We:

1. define the *state*;
2. write the *choice* as a recursive formula;
3. add a *cache*.

The next lesson changes the cached recursion into a table. The lessons after that apply the same three steps to a long series of problems. If you take only one thing from
Part VI, make it the three steps of this lesson.

## The problem

Houses in a row hold amounts of money. You want to take as much as possible, but you cannot take from two neighbouring houses. What is the most that you can take?

**Greedy does not work.**

- For `[2, 7, 9, 3, 1]`, taking the largest amount first, 9, rules out the 7 next to it. The best that you can then do is 2 + 9 + 1 = 12. That happens to be correct.
- But for `[2, 9, 10, 9]`, taking 10 first gives 10 + 2 = 12, while 9 + 9 = 18 is better.

The decisions interact: what you take here changes what you are allowed to take later. That is the sign of a dynamic programming problem.

## Step 1: define a state

A *state* is a short description of "the rest of the problem". It should contain exactly what you need to know to finish optimally, and nothing else.

Here, when you have decided about the houses before position i, all that matters is where you are. So the state is just the index:

> `best(i)` is the most money that you can take from houses i, i + 1, …, n − 1.

## Step 2: write the choice as a recurrence

At house i, there are only two choices:

- **Skip it,** and you get `best(i + 1)`.
- **Take it,** and you get `houses[i] + best(i + 2)`, because house i + 1 is then forbidden.

The best answer is the better of the two:

\[
best(i) = \max\big(best(i+1),\; houses[i] + best(i+2)\big), \qquad best(i) = 0 \text{ for } i \ge n .
\]

Written as code, that is a direct translation:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-brute"
```

It is correct. But its recursion tree has the same shape as naive Fibonacci (lesson 14.2), so it is exponential.

## Step 3: memoize

There are only n + 2 different states, `best(0)` to `best(n + 1)`. Yet the tree asks for them again and again. So cache each answer the first time that it is calculated:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-memo"
```

Now each state is calculated once.

**The cost of any dynamic programming solution is the number of states times the work done for each state.** Here, that is O(n) × O(1) = **O(n)**. "States × work for each state" is how you
will analyse every DP from now on.

## When does dynamic programming apply?

Two properties must be true:

- ***Optimal substructure*:** the best answer for a state is built from the best answers for smaller states. For example, the `max` above is built from `best(i + 1)` and `best(i + 2)`.
- ***Overlapping subproblems*:** the same states are reached many times. Otherwise, a cache does not help.

Merge sort has the first property but not the second. That is why it is divide and conquer, not dynamic programming.

Problems that need dynamic programming usually ask for a **maximum** or **minimum**, a **number of ways**, or whether something **is possible**, where the choice made at each step affects the
choices allowed later.

## Defining good states: the key skill

Everything depends on the state. So it is worth having a question to ask yourself:

> *What do I need to know about the past to decide the rest optimally?*

Put exactly that into the state. Examples:

| Problem | State |
| --- | --- |
| house robber | the index is enough, because the "no neighbours" rule is handled by jumping to i + 2 |
| a stock problem with a cooldown | the index is not enough: you also need to know whether you currently hold a share (lesson 29.1) |
| problems about two strings | a position in each (lesson 28.1) |
| knapsack problems | the position in the item list, and the capacity left (lesson 28.2) |

- **Too little information in the state:** the recurrence gives wrong answers, because two situations that need different decisions look the same.
- **Too much:** there are too many states, and the solution is slow.

Getting it just right is the skill. The rest of Part VI is practice at it.

## The kinds of dynamic programming

It helps to see the whole map before you walk through it:

| Kind | State | Examples |
| --- | --- | --- |
| *one-dimensional* DP | a single index or amount | house robber, climbing stairs, coin change, word break (lesson 27.3) |
| *two-dimensional* DP | two indices, usually into two strings or a grid | longest common subsequence, edit distance, unique paths (lesson 28.1) |
| *knapsack* DP | choosing items under a capacity | lesson 28.2 |
| *subsequence* DP | looks back over all earlier positions | the longest increasing subsequence (lesson 28.3) |
| unusual states | intervals, trees, bitmasks and state machines | lesson 29.1 |

All of them follow the same three steps:

1. Define the state.
2. Write the choice as a recurrence.
3. Cache it, or change it into a table.

## Spotting it in a problem

**Look for** "**maximum**", "**minimum**", "**longest**", "**fewest**", "**number of ways**", "**can you**", together with:

- **choices** that affect later choices;
- limits too large for trying everything (n up to 1,000 or 10⁵), but with a small number of distinct states.

**A good test:** if you wrote the brute-force recursion, would it ask the same question many times? If so, memoize.

## Worked problems

### LeetCode 198 · House Robber (Medium)

This is the lesson's problem, solved above. Practise the explanation, in three sentences:

1. The state is "the most money from house i onwards".
2. The choice is "skip house i, or take it and skip the next".
3. Caching the n + 2 states makes it O(n).

The tests compare the memoized version with the plain recursion, on random rows of houses.

### LeetCode 746 · Min Cost Climbing Stairs (Easy)

Each step of a staircase has a cost. When you pay a step's cost, you can climb one or two steps. You can start on step 0 or step 1. What is the least that you can pay to reach the top, which is
just past the last step?

- **State:** `fewest(i)` is the least cost to get from step i to the top.
- **Choice:** you are on step i, so you pay `cost[i]`. Then you climb one step or two. Choose whichever leaves the cheaper rest of the climb.
- **Base case:** from any position at or past the top, the remaining cost is 0.
- **The answer:** you can start on either of the first two steps. So the answer is the cheaper of `fewest(0)` and `fewest(1)`.

```python
--8<-- "dsa/worked/l27_1.py:lc746"
```

**Cost.** There are n + 2 states, with O(1) work each. So the time is O(n). The cached recursion uses O(n) memory. The next lesson shows how to reduce that to O(1), by keeping only the last two
values.

The tests compare it with trying every sequence of one- and two-step moves from both starting steps.

## Mistakes people make

1. **Trying greedy first, and not checking it.** That is the usual way to a wrong answer.
2. **Putting too little in the state.** It merges situations that need different decisions.
3. **Forgetting the base cases, or getting them off by one** (is the top at n or n − 1?). That breaks everything that depends on them.
4. **Caching a function whose answer depends on something outside its arguments,** such as a list that changes. It returns old, wrong answers.
5. **Very deep memoized recursion.** It can hit Python's recursion limit for n around 1,000 or more. The table form of the next lesson avoids that.

## Practice

--8<-- "practice-27.1.md"

## Check yourself

??? question "How many states and how much work per state does `best(i)` have, and what's the total cost?"
    n + 2 states, O(1) work each (two lookups and a max): O(n).

??? question "Why does greedy fail for the house robber?"
    Taking the largest amount can rule out two neighbours whose sum is larger. In [2, 9, 10, 9], 9 + 9 is better than 10 + 2.

??? question "What should a state contain?"
    Exactly what you need to know about the past to decide the rest optimally, and nothing more.

## Follow-ups interviewers ask

??? question "How do you choose the state for a DP?"
    Ask what you need to know to finish the problem from this point on, and nothing more. If two situations with the same state can need different answers, the state is
    missing something.

??? question "Memoization or a table?"
    Memoization is quicker to write, and it calculates only the states that you need. A table avoids recursion limits, and makes it possible to keep only the last row or two,
    which saves memory.

??? question "What's the cost of a memoized solution?"
    The number of states times the work for each state (not counting the recursive calls themselves). For House Robber, n states with O(1) work each: O(n).
<div class="done-box" data-lesson="27.1"></div>
