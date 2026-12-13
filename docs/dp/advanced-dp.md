# 29.1 Advanced DP families

*Extended · about 100 minutes · builds on [3.4](../foundations/binary-and-bits.md), [17.3](../trees/tree-recursion.md), [21.2](../graphs/bfs-dfs.md), [28.1](dp-2d.md)*

Every dynamic programming problem so far had a state that was an index, two indices, or an amount. The hardest DP problems in interviews are hard mostly because their state is
something else:

- a *mode* that you are in;
- a *stretch* of the input;
- a *subtree*;
- a *set* of things already used.

When you see the correct state, the recurrence is usually short. Finding the state is the skill that this lesson practises.

We go through four state shapes, each with its classic problem: state machines, intervals, trees and bitmasks. Then the worked problems apply them, including two of the best-known
Hard problems on LeetCode.

The method never changes:

1. Ask what you need to know about the past to decide the rest.
2. Put exactly that in the state.
3. Write the choice as a recurrence.

## State machines: stock trading with a cooldown

You can buy and sell a stock as many times as you like, holding at most one share at a time. But after selling, you must rest for one day before you buy again.

**The day alone is not enough as a state.** What you may do today depends on whether you hold a share, or have just sold and must rest. So the state is (day, *mode*), and there are three
modes:

- holding a share;
- just sold;
- resting (free to buy).

For each day, track the best profit in each mode, and the moves allowed between modes:

```mermaid
flowchart LR
  R["resting"] -->|buy| H["holding"]
  H -->|keep| H
  H -->|sell| S["just sold"]
  S -->|rest| R
  R -->|rest| R
```

```python
--8<-- "dsa/u26_greedy_dp.py:stock-cooldown"
```

**All three new values are calculated from yesterday's three, in one line.** So none of them accidentally uses a value already updated today.

**Cost.** O(n) time, O(1) memory.

Every stock-trading variant (a fee for each sale, at most k transactions, a cooldown) is this idea with different modes and arrows. Draw the diagram first, and the code follows.

## Intervals: burst balloons

Balloons in a row have numbers. Bursting balloon k earns `left × k × right`, where left and right are its *current* neighbours. Then those neighbours become adjacent. What is the most that
you can earn by bursting them all?

**Thinking forwards is hopeless,** because each burst changes everyone's neighbours.

**The trick is to think about the *last* balloon to burst between two boundaries i and j.** Suppose that k is the last balloon burst strictly between i and j:

- At the moment when it bursts, its neighbours are exactly i and j, because everything between has gone.
- The balloons left of k and right of k never interact, because k stands between them until the end.

So the stretch splits into two independent smaller stretches.

```python
--8<-- "dsa/u26_greedy_dp.py:burst-balloons"
```

**This is an *interval DP*.** The state is a stretch `[i, j]` of the input. The table is filled by increasing length, so that every shorter stretch is ready when a longer one needs it.

**Cost.** There are O(n²) stretches and O(n) choices of k for each. So O(n³).

Choosing "what happens last", not "what happens first", is the key move in many interval problems, such as cutting a stick or merging stones.

## Trees: house robber on a tree

The houses now form a binary tree. You cannot rob both a house and its parent.

Each subtree is a natural subproblem. But one number for each subtree is not enough, because the parent needs to know whether the child was robbed. So return *two* numbers from each subtree:

- the best if this node is robbed;
- the best if it is not.

That is the "return more than one thing" idea of lesson 17.3.

```python
--8<-- "dsa/u26_greedy_dp.py:tree-dp"
```

- **If a node is robbed,** its children must not be. So take their "not robbed" values.
- **If it is not robbed,** each child may or may not be. So take the better of each child's two values.

**Cost.** One postorder pass: O(n).

This shape, a pair of values for each subtree for "with" and "without" the node, solves many tree problems, such as the smallest set of cameras to watch every node.

## Sets as bitmasks: assignment

Assign n workers to n jobs, one job each, at minimum total cost. Trying all n! orders works only up to about n = 10.

**The useful state is *which jobs are already taken*,** stored as a bitmask (lesson 3.4): bit j is 1 if job j has been assigned. Workers are assigned in order, so the number of 1 bits says which
worker is next.

```python
--8<-- "dsa/u26_greedy_dp.py:bitmask"
```

**Cost.** There are 2ⁿ masks, and n choices from each. So about 20 million steps for n = 20, against 20! (about 2.4 × 10¹⁸) orders.

**Bitmask DP is the tool whenever a problem must remember a *set* of up to about 20 things:** which nodes have been visited, which tasks are done, which people are seated.

Every function in this part of the lesson is checked against brute force: recursion over choices, all subsets, or all permutations.

## The kinds of states, as a map

| State | What it is | Method |
| --- | --- | --- |
| **Mode** | a small extra coordinate for the situation that you are in: holding or not, used a skip or not, which of k transactions you are on | draw the modes as a diagram, with arrows for allowed moves |
| **Interval** | a stretch `[i, j]` of a sequence | fill by length; often "choose what happens last" or "choose the split point" |
| **Subtree** | a small tuple returned from each subtree | combine in postorder |
| **Bitmask** | a set of up to ~20 items; 2ⁿ states | often combined with a position, as in "visit every node" problems, where the state is (node, set visited) |
| **Memoized search on a DAG** | the moves can never form a cycle (because values strictly increase, for example) | memoized depth-first search calculates the best path from every start in linear time. Longest Increasing Path in a Matrix, below. |
| **Two pointers into a pattern** | matching problems, like regular expressions or wildcards | a position in the text and a position in the pattern, with special rules for the pattern's special characters. Regular Expression Matching, below. |

## Spotting it in a problem

| What you see | State |
| --- | --- |
| **rules about what you may do next** that depend on what you just did (cooldowns, fees, limits) | a mode |
| **merging, bursting or cutting** where order matters | an interval, often thinking about the last step |
| **trees** with "no two adjacent" or "cover every node" | a tuple for each subtree |
| **small n** (up to about 20), with a need to remember which items are used | a bitmask |
| **patterns** with `*` or `?` | a two-index match |

## Worked problems

### LeetCode 309, 312 and 337 · the shapes on their own

Best Time to Buy and Sell Stock with Cooldown (309), Burst Balloons (312) and House Robber III (337) are the code above. For each, practise the state:

- three modes for each day;
- a stretch with its last balloon;
- a pair for each subtree.

The tests compare them with trying every sequence of actions, every bursting order, and every allowed set of nodes.

### LeetCode 714 · Best Time to Buy and Sell Stock with Transaction Fee (Medium)

As many buys and sells as you like, one share at a time, but each sale costs a fixed fee. Make the profit as large as possible.

**Two modes this time,** holding a share or not, and no cooldown. Each day:

- "holding" is the better of keeping yesterday's share, or buying today from the not-holding mode;
- "free" is the better of staying free, or selling today and paying the fee.

```python
--8<-- "dsa/worked/l29_1.py:lc714"
```

**Cost.** O(n) time and O(1) memory.

**The tuple assignment uses yesterday's values for both updates.** That is the same discipline as in the cooldown problem.

**Charging the fee** on the sale (or on the purchase; either works, as long as it is charged once for each trade) is the only change from the unlimited-trades problem.

The tests compare it with trying every sequence of buy, sell and wait actions.

### LeetCode 329 · Longest Increasing Path in a Matrix (Hard)

From any cell of a matrix, you may move up, down, left or right, but only to a cell with a strictly larger value. What is the length of the longest such path?

**A path can start anywhere.** So it looks like a search from every cell, which would repeat a lot of work.

**But the moves always go to a strictly larger value.** So a path can never come back to a cell: the moves form a directed graph with no cycles. That means that "the longest path starting at this
cell" is a well-defined value. It depends only on the longest paths starting at its larger neighbours. That is a recurrence, and memoized depth-first search calculates it for every cell once.

```python
--8<-- "dsa/worked/l29_1.py:lc329"
```

**Cost.** There are rows × cols states, each with four neighbours to check. So O(rows × cols) time.

**No visited set is needed,** because the strictly-increasing rule rules out cycles.

A topological-sort solution (lesson 22.1), which removes cells with no larger neighbours layer by layer, also works, and avoids recursion.

The tests compare the function with NetworkX's longest path in the same directed graph.

### LeetCode 1986 · Minimum Number of Work Sessions to Finish the Tasks (Medium)

Tasks have durations, and a work session lasts at most `sessionTime`. A task must be finished within one session. Tasks can be done in any order. What is the smallest number of sessions needed?
There are at most 14 tasks.

**Fourteen tasks is a bitmask sign.** The state is the set of tasks already done.

**For each set, remember the best situation that it can leave you in:**

- the fewest sessions used;
- among those, the least time already used in the current session.

That pair is all that matters for the future. Fewer sessions is always better. With equal sessions, more time left in the current one is always better.

**From each set, try doing each remaining task next.** If it fits in the current session, add it there. Otherwise, start a new session.

```python
--8<-- "dsa/worked/l29_1.py:lc1986"
```

**Cost.** 2ⁿ states times n tasks each: about 230,000 steps for n = 14.

**Python compares tuples element by element.** So `min` chooses fewer sessions first, and less time second. That is exactly the order of preference.

Another common solution checks, for each set, every subset that fits in one session. That costs O(3ⁿ).

The tests compare this function with trying every assignment of tasks to sessions.

### LeetCode 847 · Shortest Path Visiting All Nodes (Hard)

Given a connected undirected graph with up to 12 nodes, return the length of the shortest walk that visits every node. You can start and end anywhere, and you can visit nodes and edges again.

**Visiting again is allowed.** So the walk is not a simple path, and plain BFS over nodes does not capture "which nodes have I seen?".

**Put that into the state:** (current node, set of visited nodes), with the set as a bitmask.

- Every move costs 1, so BFS over these states finds the shortest walk.
- Starting from all n single-node states at once (multi-source BFS, lesson 21.2) handles "start anywhere".
- The first time a state with every bit set comes out of the queue, its distance is the answer.

```python
--8<-- "dsa/worked/l29_1.py:lc847"
```

**Cost.** There are n × 2ⁿ states, about 49,000 for n = 12, each with up to n neighbours.

This is the travelling salesman problem's little brother. It shows that bitmasks combine well with graph searches.

The tests compare it with trying every order of visiting the nodes, using NetworkX for the shortest distance between consecutive nodes.

### LeetCode 10 · Regular Expression Matching (Hard)

Implement matching of a pattern `p` against a whole string `s`. `.` matches any single character, and `*` means "zero or more of the preceding element".

**The state is a position in each:** can `s[i:]` be matched by `p[j:]`? Look at the next pattern element:

- **It is followed by `*`:** there are two choices.
    - Use it zero times: skip both characters of the pattern.
    - If the current character matches, use it once, and stay on the same pattern position, so that it can be used again.
- **Otherwise:** the current character must match, and both positions move on.

**The base case:** an empty pattern matches only an empty string.

```python
--8<-- "dsa/worked/l29_1.py:lc10"
```

**Cost.** There are (len(s) + 1) × (len(p) + 1) states with O(1) work each. So O(m·n) time, with memoization.

**The subtle part is the `*` choice "use once and stay".** It lets a single pattern element use any number of characters, one at a time, without a loop.

The tests compare the function with Python's own `re.fullmatch`, on random strings and patterns made of `a`, `b`, `.` and `*`.

## Mistakes people make

1. **Updating one mode with a value already updated today.** It mixes up days. Calculate all modes from yesterday's values at once.
2. **In interval DPs, filling by starting point instead of by length.** It reads stretches that are not ready yet.
3. **In tree DPs, returning one number when the parent needs two.** It loses the information that makes the recurrence work.
4. **Using a bitmask when n is much larger than 20.** The state count explodes.
5. **In regular expressions, forgetting that `x*` can match zero characters, or treating `*` as matching anything on its own.** It gives wrong answers on patterns like `a*b*` or `.*`.

## Practice

--8<-- "practice-29.1.md"

## Check yourself

??? question "Why does burst balloons choose the last balloon instead of the first?"
    If k bursts last between i and j, its neighbours at that moment are known (i and j). And the balloons on each side never interact again. So the subproblems are
    independent.

??? question "Why does Longest Increasing Path in a Matrix need no visited set?"
    Moves only go to strictly larger values. So a path can never return to a cell.

??? question "What is the state in Shortest Path Visiting All Nodes, and how many are there?"
    (current node, set of visited nodes). So there are n × 2ⁿ states.

## Follow-ups interviewers ask

??? question "How do you recognise a bitmask DP?"
    The state must remember which items from a small set (up to about 20) are used or visited. Then 2ⁿ subsets times n is small enough.

??? question "Interval DP: what order do you fill it in?"
    By interval length, from short to long, because each interval's answer depends on shorter intervals inside it.

??? question "House Robber III: why return two values from each node?"
    The parent needs both the best total if this node is robbed, and the best total if it is not, because robbing the parent forbids robbing its children.
<div class="done-box" data-lesson="29.1"></div>
