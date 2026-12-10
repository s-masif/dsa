# 27.1 From recursion to memoization

*Core · about 60 minutes · builds on [14.2](../recursion/recursion-trees.md), [16.1](../recursion/backtracking-subsets.md), [26.1](greedy.md)*

Dynamic programming has a reputation for being the hardest topic in interviews, and it's easy to see why: the finished solutions often
look like a mysterious table filled in by an even more mysterious formula. But dynamic programming is not a bag of tricks. It's one way of
thinking, applied again and again, and it starts with something you already know how to do: write a recursive function that tries every
choice, and then remember the answers so that no question is answered twice.

This lesson builds that way of thinking slowly, on one problem. We define the *state*, write the *choice* as a recursive formula, and add a
*cache*. The next lesson turns the cached recursion into a table, and the lessons after that apply the same three steps to a long series of
problems. If you take only one thing from Part VI, make it the three steps of this lesson.

## The problem

Houses in a row hold amounts of money. You want to take as much as possible, but you can't take from two neighbouring houses. What's the most
you can take?

Greedy doesn't work. For `[2, 7, 9, 3, 1]`, taking the largest amount first, 9, rules out the 7 next to it, and the best you can then do is
2 + 9 + 1 = 12, which happens to be right, but for `[2, 9, 10, 9]` taking 10 first gives 10 + 2 = 12, while 9 + 9 = 18 is better. The
decisions interact: what you take here changes what you're allowed to take later. That's the signature of a dynamic programming problem.

## Step 1: define a state

A *state* is a short description of "the rest of the problem". It should contain exactly what you need to know to finish optimally, and nothing
else. Here, once you've decided about the houses before position i, all that matters is where you are, so the state is just the index:
`best(i)` is the most money you can take from houses i, i + 1, …, n − 1.

## Step 2: write the choice as a recurrence

At house i there are only two choices. Skip it, and you get `best(i + 1)`. Take it, and you get `houses[i] + best(i + 2)`, because house i + 1
is then forbidden. The best answer is the better of the two:

\[
best(i) = \max\big(best(i+1),\; houses[i] + best(i+2)\big), \qquad best(i) = 0 \text{ for } i \ge n .
\]

Written as code, that's a direct translation:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-brute"
```

It's correct, but its recursion tree has the same shape as naive Fibonacci (lesson 14.2), so it's exponential.

## Step 3: memoize

There are only n + 2 different states, `best(0)` to `best(n + 1)`, yet the tree asks for them over and over. Cache each answer the first time
it's computed:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-memo"
```

Now each state is computed once. The cost of any dynamic programming solution is the number of states times the work done per state, here
O(n) × O(1) = **O(n)**. That "states × work per state" formula is how you'll analyse every DP from now on.

## When does dynamic programming apply?

Two properties have to hold. *Optimal substructure*: the best answer for a state is built from the best answers for smaller states, as the
`max` above is built from `best(i + 1)` and `best(i + 2)`. And *overlapping subproblems*: the same states are reached many times, otherwise a
cache doesn't help. Merge sort has the first property but not the second, which is why it's divide and conquer rather than dynamic programming.

Problems that need dynamic programming usually ask for a **maximum** or **minimum**, a **number of ways**, or whether something **is
possible**, where the choice made at each step affects the choices allowed later.

## Defining good states: the key skill

Everything depends on the state, so it's worth having a question to ask yourself: *what do I need to know about the past to decide the rest
optimally?* Put exactly that into the state.

For the house robber, the index is enough, because the "no neighbours" rule is handled by jumping to i + 2. For a stock problem with a cooldown,
the index isn't enough: you also need to know whether you currently hold a share (lesson 29.1). For problems about two strings, you need a position
in each (lesson 28.1). For knapsack problems, the position in the item list and the capacity left (lesson 28.2).

With too little information in the state, the recurrence gives wrong answers, because two situations that need different decisions look the same.
With too much, there are too many states and the solution is slow. Getting it just right is the skill, and the rest of Part VI is practice at it.

## The kinds of dynamic programming

It helps to see the whole map before walking through it. *One-dimensional* DP has a state that's a single index or amount: house robber, climbing
stairs, coin change, word break (lesson 27.3). *Two-dimensional* DP has two indices, usually into two strings or a grid: longest common subsequence,
edit distance, unique paths (lesson 28.1). *Knapsack* DP chooses items under a capacity (lesson 28.2). *Subsequence* DP, like the longest increasing
subsequence, looks back over all earlier positions (lesson 28.3). And there are families with unusual states: intervals, trees, bitmasks and state
machines (lesson 29.1).

All of them follow the same three steps. Define the state. Write the choice as a recurrence. Cache it, or turn it into a table.

## Spotting it in a problem

Look for "**maximum**", "**minimum**", "**longest**", "**fewest**", "**number of ways**", "**can you**", together with **choices** that affect later
choices, and constraints too large for trying everything (n up to 1,000 or 10⁵) but with a small number of distinct states. A good test: if you wrote the
brute-force recursion, would it ask the same question many times? If so, memoize.

## Worked problems

### LeetCode 198 · House Robber (Medium)

This is the lesson's problem, solved above. The thing to rehearse is the explanation in three sentences: the state is "the most money from house i
onwards"; the choice is "skip house i, or take it and skip the next"; and caching the n + 2 states makes it O(n). The tests compare the memoized version
with the plain recursion on random rows of houses.

### LeetCode 746 · Min Cost Climbing Stairs (Easy)

Each step of a staircase has a cost. Once you pay a step's cost, you can climb one or two steps. You can start on step 0 or step 1. What's the least you
can pay to reach the top, which is just past the last step?

State: `fewest(i)` is the least cost to get from step i to the top. Choice: you're on step i, so you pay `cost[i]`, then climb one step or two, and you'd
choose whichever leaves the cheaper rest of the climb. Base case: from any position at or past the top, the remaining cost is 0. And since you may start on
either of the first two steps, the answer is the cheaper of `fewest(0)` and `fewest(1)`.

```python
--8<-- "dsa/worked/l27_1.py:lc746"
```

There are n + 2 states with O(1) work each, so the time is O(n). The cached recursion uses O(n) memory, and the next lesson shows how to cut that to O(1)
by keeping only the last two values. The tests compare it with trying every sequence of one- and two-step moves from both starting steps.

## Mistakes people make

Trying greedy first and not checking it is the usual way into a wrong answer. Putting too little in the state merges situations that need different
decisions. Forgetting the base cases, or getting them off by one (is the top at n or n − 1?), breaks everything downstream. Caching a function whose answer
depends on something outside its arguments, such as a list that changes, returns stale answers. And very deep memoized recursion can hit Python's recursion
limit for n around 1,000 or more; the table form of the next lesson avoids that.

## Practice

--8<-- "practice-27.1.md"

## Check yourself

??? question "How many states and how much work per state does `best(i)` have, and what's the total cost?"
    n + 2 states, O(1) work each (two lookups and a max): O(n).

??? question "Why does greedy fail for the house robber?"
    Taking the largest amount can rule out two neighbours whose sum is larger, as in [2, 9, 10, 9], where 9 + 9 beats 10 + 2.

??? question "What should a state contain?"
    Exactly what you need to know about the past to decide the rest optimally, and nothing more.

## Follow-ups interviewers ask

??? question "How do you choose the state for a DP?"
    Ask what you need to know to finish the problem from this point on, and nothing more. If two situations with the same state can need different
    answers, the state is missing something.

??? question "Memoization or a table?"
    Memoization is quicker to write and computes only the states you need. A table avoids recursion limits and makes it possible to keep only the last row
    or two, saving memory.

??? question "What's the cost of a memoized solution?"
    Number of states times the work per state (not counting the recursive calls themselves). For House Robber, n states with O(1) work each: O(n).
<div class="done-box" data-lesson="27.1"></div>
