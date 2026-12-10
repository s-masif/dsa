# 28.2 Knapsack

*Core · about 70 minutes · builds on [26.1](greedy.md), [28.1](dp-2d.md)*

You're packing a bag that can carry a limited weight. Each item has a weight and a value, and you want the most valuable selection that
fits. That's the *knapsack problem*, and it's the ancestor of a whole family: choosing a subset of items under some budget, whether the
budget is weight, money, time, or the number of zeros and ones you're allowed to use. Some members of the family hide their knapsack shape
very well, and finding it is the whole problem.

This lesson builds the knapsack table, shrinks it to one row, and explains the one detail that matters more than any other: the direction
of the inner loop, which decides whether each item can be used once or many times. Then it shows how "split into two equal halves" and "put
plus and minus signs in front of the numbers" both turn into the same subset-sum knapsack.

## Why greedy fails

The natural greedy idea is to take items in order of value per unit of weight. It fails. With capacity 10 and items (weight 6, value 30),
(5, 20) and (5, 20), the first item has the best ratio, 5 per unit, but taking it leaves room for nothing else, for a total of 30. The two
lighter items together fit exactly and give 40. Whether to take an item depends on what else would fit, so the choices interact, and that
means dynamic programming.

## The DP

The state needs two numbers: how many items you've considered, and how much capacity is left. Let `best[i][c]` be the best value using only
the first i items with capacity c. For item i − 1 there are two choices. Leave it, and the answer is `best[i−1][c]`. Or take it, if it fits,
and the answer is its value plus the best you can do with the remaining capacity *using only the earlier items*, `best[i−1][c − w]`.

```python
--8<-- "dsa/u26_greedy_dp.py:knapsack-2d"
```

The cost is **O(n × capacity)** time and memory. That's fast when the capacity is small, but note what it depends on: the capacity's *value*,
not the length of the input. With a capacity of 10⁹, the table is far too big. Knapsack DP is the right tool when the budget is a modest number.

## One row, and the direction that matters

Row i only looks at row i − 1, so a single list can be reused, updated in place for each item. Here's the subtle part. When we update
`best[c]` using `best[c − w]`, we need `best[c − w]` to still hold the value from *before* this item, otherwise the item could be counted twice.
If we go through the capacities *downwards*, from large c to small, then `best[c − w]`, being smaller, hasn't been updated for this item yet. So
each item is used at most once: the *0/1 knapsack*.

Go *upwards* instead, and `best[c − w]` may already include the current item, so the item can be added again and again. That's exactly the
*unbounded knapsack*, where every item can be reused, and it's also the coin-change loop of lesson 27.3.

```python
--8<-- "dsa/u26_greedy_dp.py:knapsack-1d"
```

One line, the direction of a `range`, separates the two problems. It's worth checking on a two-item example by hand until it feels obvious. The tests
compare all three versions with brute force over every subset, with a memoized recursion for the unbounded case, and with TheAlgorithms' knapsack
implementations.

## Subset sum: a yes-or-no knapsack

"Can these numbers be split into two groups with equal sums?" doesn't mention a knapsack. But it's the same as asking "is there a subset whose sum is
exactly half the total?", and that's a knapsack where the weight of each item is the number itself and we only care whether each sum is *reachable*,
not about values.

```python
--8<-- "dsa/u26_greedy_dp.py:subset-sum"
```

If the total is odd, the answer is immediately no. Otherwise, `reachable[s]` records whether some subset of the numbers seen so far adds up to s,
updated downwards so that each number is used once. The cost is O(n × total).

## The kinds of knapsack problems

**0/1 knapsack.** Each item at most once; best value under a capacity. Loop downwards.

**Unbounded knapsack.** Items reusable; coin change is the classic. Loop upwards.

**Subset sum, yes or no.** Can some subset reach a target? Store booleans.

**Counting subsets.** How many subsets reach a target? Store counts and add them instead of or-ing. Target Sum below.

**Closest to a target.** Which reachable sum is closest to half the total? Fill the boolean table and look for the best reachable value. Last Stone
Weight II below.

**Several budgets at once.** Two capacities, such as a number of zeros and a number of ones, give a table with two capacity dimensions, both looped
downwards. Ones and Zeroes below.

## Spotting it in a problem

Look for **choosing a subset** of items under a **budget**, for "**split into two groups**" with equal or closest sums, for "**+ or −**" signs placed in
front of numbers, and for constraints where the budget (the capacity, the target, the total) is at most a few thousand. If each item can be used many
times, think unbounded knapsack. If the budget is huge, knapsack DP won't fit, and you need a different idea.

## Worked problems

### LeetCode 416 · Partition Equal Subset Sum (Medium)

Can `nums` be split into two groups with equal sums? This is the subset-sum code above. In an interview, the key sentence is the reduction: "two equal
halves exist exactly when some subset adds up to half the total". Mention the quick rejection when the total is odd. The tests compare the function with
trying every subset.

### LeetCode 494 · Target Sum (Medium)

Put a `+` or `−` in front of each number in `nums` so that the expression equals `target`. How many ways are there? For `[1,1,1,1,1]` and target 3 there
are 5.

Trying all 2ⁿ sign patterns works for small n but not for 20 numbers with a large range. The trick is a little algebra. Let P be the numbers that get a `+`
and N the ones that get a `−`. Then sum(P) − sum(N) = target and sum(P) + sum(N) = total. Adding the two equations gives 2 × sum(P) = total + target. So the
question becomes: how many subsets have sum (total + target) / 2? That's a counting subset-sum knapsack. If total + target is odd, or the target is larger
than the total in size, there are no ways at all.

```python
--8<-- "dsa/worked/l28_2.py:lc494"
```

O(n × goal) time and O(goal) memory. Zeros need no special handling: for x = 0 the loop includes s itself, so `ways[s]` doubles, which is right, since +0 and
−0 are two different sign choices. The tests compare it with trying every sign pattern.

### LeetCode 1049 · Last Stone Weight II (Medium)

Like Last Stone Weight in lesson 19.1, but now you may choose *any* two stones to smash each turn, and you want the smallest possible weight of the last stone
(or 0 if none is left).

Simulating all smash orders is hopeless. Look at what smashing does to the final result. Each smash replaces y and x with y − x, so the final weight is the
original weights combined with plus and minus signs, some stones on one side and some on the other: the total of one group minus the total of the other. And
every such split can actually be achieved by some smashing order. So the question becomes: split the stones into two groups whose totals are as close as
possible. That's a subset sum: find the reachable sum closest to half the total, and the answer is the total minus twice that sum.

```python
--8<-- "dsa/worked/l28_2.py:lc1049"
```

O(n × total) time. Seeing a "smash" story as a "split into two groups" problem is the whole insight, and it's a good example of how knapsack problems hide. The
tests compare the function with trying every order of smashing on small inputs.

### LeetCode 474 · Ones and Zeroes (Medium)

You have binary strings and a budget of at most m zeros and n ones in total. What's the largest number of strings you can choose?

Each string is an item with *two* weights, its number of zeros and its number of ones, and a value of 1. So it's a 0/1 knapsack with two capacities, and the
table gets a dimension for each. `best[i][j]` is the most strings you can choose using at most i zeros and j ones. For each string, update the table with both
capacities going downwards, so the string is used at most once.

```python
--8<-- "dsa/worked/l28_2.py:lc474"
```

O(len(strs) × m × n) time and O(m × n) memory. Notice that the item dimension has disappeared, just as in the one-row knapsack; the table only holds the two
capacities. The tests compare the function with trying every subset of strings from the largest down.

## Mistakes people make

Looping upwards in a 0/1 knapsack lets items be reused, and looping downwards in an unbounded one forbids reuse; check the direction against the problem. Using
knapsack DP with an enormous capacity runs out of memory. In Target Sum, forgetting to check that total + target is even and not negative gives wrong answers or
index errors. And trying greedy, by value per weight or largest first, gives plausible but wrong totals.

## Practice

--8<-- "practice-28.2.md"

## Check yourself

??? question "In the one-row 0/1 knapsack, what goes wrong if the capacity loop runs upwards?"
    `best[c − w]` may already include the current item, so the item can be counted several times, which gives the unbounded knapsack answer.

??? question "How does Target Sum become a subset sum?"
    If P is the set given plus signs, then 2 × sum(P) = total + target, so you count subsets with sum (total + target) / 2.

??? question "Why does Last Stone Weight II reduce to splitting into two groups?"
    Every smash subtracts one weight from another, so the last stone is one group's total minus the other's, and any split can be reached by some order.

## Follow-ups interviewers ask

??? question "Why does Target Sum turn into a subset-sum count?"
    If P is the set given a plus sign and N the rest, sum(P) − sum(N) = target and sum(P) + sum(N) = total, so sum(P) = (target + total) / 2. Count
    subsets with that sum.

??? question "What if the capacity is huge but the values are small?"
    Swap the roles: DP over value instead of weight, storing the minimum weight that achieves each value.

??? question "Why does the one-row 0/1 knapsack loop capacities downwards?"
    So each item is used at most once. Going upwards lets an item added at a small capacity be added again at a larger one in the same pass, which solves
    the unlimited version instead.
<div class="done-box" data-lesson="28.2"></div>
