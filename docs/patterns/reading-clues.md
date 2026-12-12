# 37.1 Reading a problem for clues

*Patterns · about 40 minutes · builds on [0.2](../start/solving-unseen-problems.md) and any lessons you have finished*

Experienced interviewers say that a strong candidate "recognised the pattern quickly". It sounds like a talent, but it is mostly a habit: reading a problem in a
particular way, and looking for a few clues, before you think about code at all.

This part of the handbook teaches that habit. You can read it early, after Part II, and again at the end, when every pattern in it will be familiar.

Here is the core idea in one sentence: **every problem has a story and a skeleton.**

- **The story** is the bananas, the oranges, the meeting rooms, the stock prices.
- **The skeleton** is what is left when you remove the story: "find the smallest number that makes this yes/no test pass", "the fewest steps from these cells to every
  other cell".

Patterns belong to skeletons, not to stories. So the first job is always to remove the story.

## Five questions to ask every problem

Read the statement once for the story. Then read it again, and answer these five questions, preferably aloud or on paper.

**1. What goes in?** The shape of the input narrows things down more than anything else.

| Input | Patterns that usually fit |
| --- | --- |
| an array or string | hashing, two pointers, sliding window, prefix sums, sorting, stacks, binary search, DP |
| a *sorted* array | binary search, two pointers from both ends |
| a grid | BFS/DFS over cells, grid DP |
| a linked list | dummy node, reversal, fast and slow pointers |
| a tree | DFS that returns a value, BFS by levels, BST order |
| pairs like [a, b], edges, prerequisites | a graph: BFS/DFS, topological sort, Union-Find, shortest paths |
| intervals [start, end] | sort by start (or end), sweep, heap of end times |
| one number n | math, DP over 0..n, binary search on the answer, digit DP |
| a sequence of calls (`add`, `get`, ...) | a design problem: pick structures so every call is fast |

**2. What comes out?** The kind of answer narrows it further.

| The answer is ... | It often means ... |
| --- | --- |
| true/false: "is it possible?" | a search, greedy, or a DP over yes/no |
| a count: "how many ways?" | DP (add the ways), or counting with a hash map |
| a minimum or maximum | greedy, DP, binary search on the answer, or a heap |
| "the fewest steps" | BFS (each step costs the same) |
| *all* solutions: every subset, every arrangement | backtracking |
| the k-th something, or the top k | a heap, quickselect, or binary search on the value |
| an index or a position | binary search, hashing, two pointers |

**3. Which words stand out?** Some words in a statement are strong hints. They are listed in full in lesson [37.3](../patterns/catalogue.md); here are the most common:

- **contiguous**, **subarray**, **substring**: a sliding window or prefix sums. **Subsequence** (not contiguous): usually DP.
- **sorted**, or **"in O(log n)"**: binary search.
- **in place**, **O(1) extra memory**: two pointers, or using the input itself (lesson [6.3](../core/cyclic-sort.md)).
- **next greater**, **previous smaller**: a monotonic stack.
- **depends on**, **prerequisite**, **order of tasks**: topological sort.
- **connected**, **groups**, **merge if they share**: Union-Find or DFS.
- **number of ways**: DP. **All ways**: backtracking.
- **minimise the maximum**, **maximise the minimum**: binary search on the answer.
- **both players play optimally**: a game DP (lesson [29.2](../dp/game-theory.md)).

**4. How big is it?** The limits at the bottom of the statement tell you how fast your solution must be. So they rule whole families in or out. This is important
enough to have its own lesson, [37.2](../patterns/constraints.md).

**5. What does it promise?** Read the small print: "exactly one solution", "the array is sorted", "all values are distinct", "values are in the range [1, n]", "all
weights are positive". Each promise is there because some solution needs it. Ask yourself *which* solution would need it:

- "Values in [1, n]" exists for the index-as-a-hash method.
- "Non-negative weights" exists for Dijkstra.
- "Non-negative numbers" is often what makes a sliding window over sums work.

## Practising on three stories

### Koko Eating Bananas

**The story:** Koko has piles of bananas and h hours. Each hour, she chooses one pile and eats up to k bananas from it. What is the smallest k that lets her finish in
time?

**The five questions:**

| Question | Answer |
| --- | --- |
| In | an array and a number |
| Out | a minimum |
| Words | "minimum speed such that she can finish" |
| Limits | piles up to 10⁴ long; pile sizes up to 10⁹ |
| Promise | there is always an answer (h is at least the number of piles) |

**Now remove the story.** *Find the smallest k for which a yes/no test, "can she finish at speed k?", says yes.*

- Is the test easy? Yes: add up ⌈pile / k⌉ over the piles, O(n).
- Does it behave in one direction? Yes: if speed k works, any faster speed works too.

A yes/no test that changes from "no" to "yes" exactly once, over a range of up to 10⁹ values, is the skeleton of *binary search on the answer*, lesson
[12.3](../core/binary-search-answer.md). That is [Koko Eating Bananas (875)](../core/binary-search-answer.md), solved in full there.

### Rotting Oranges

**The story:** in a grid, 2 is a rotten orange, 1 a fresh one, and 0 empty. Each minute, rotten oranges rot their fresh neighbours. How many minutes until no fresh
orange is left (or −1 if some never rot)?

**The questions.** In: a grid. Out: the fewest minutes. Words: "each minute", "neighbours".

**Remove the story:** *from several starting cells at once, how many steps until every reachable cell is reached?*

- "Fewest steps, where every step costs the same" is BFS.
- "From several starts at once" means putting all of them in the queue at the beginning.

That is *multi-source BFS*, lesson [21.2](../graphs/bfs-dfs.md): [Rotting Oranges (994)](../graphs/bfs-dfs.md).

### Car Fleet

**The story:** cars on a one-lane road drive towards a target. A faster car that catches up with a slower one must slow down, and join it as a *fleet*. How many
fleets arrive?

**The questions.** In: two arrays (positions and speeds) and a target. Out: a count.

**Remove the story:**

1. Each car has an arrival time if it drove alone: (target − position) / speed.
2. Sort the cars, from the one closest to the target backwards.
3. A car joins the fleet ahead if its time alone is no longer than that fleet's time. Otherwise, it starts a new fleet.

So the skeleton is *sort, then a single pass that keeps the slowest time ahead*. That is sorting as a tool (lesson [13.1](../core/sorting-as-a-tool.md)) plus a running
maximum. It is [Car Fleet (853)](../core/part-2-review.md) in the Part II review.

## Clues are hints, not rules

A word like "subarray" suggests a sliding window. But the window only works when growing it moves the answer in one direction. For sums, that means non-negative
numbers.

[Subarray Sum Equals K (560)](../core/prefix-sums-hash-map.md) has negative numbers. So the window fails, and prefix sums with a hash map are needed instead. Lesson
[37.5](../patterns/look-alikes.md) collects look-alike pairs like this one.

When a clue points one way, quickly check that the pattern's own conditions are true before you commit to it.

## Check yourself

??? question "A problem gives you a list of [course, prerequisite] pairs and asks whether you can finish all courses. Which clues do you see?"
    Input: pairs, so a graph. Words: "prerequisite", "finish all": an order of tasks. Output: true/false. That is topological sort, or cycle detection
    (lesson 22.1), and it is Course Schedule (207).

??? question "Why does a statement say 'all values are distinct' or 'exactly one solution'?"
    Because some solution relies on it. Distinct values allow a value-to-index map; exactly one solution lets you stop at the first one you find. Ask
    which method the promise makes possible.

??? question "What's the skeleton of 'find the minimum capacity of a ship so that all packages are shipped within D days'?"
    The smallest capacity for which a yes/no test ('can we ship within D days?') says yes, with larger capacities always also working: binary search
    on the answer, as in Koko. It is Capacity To Ship Packages Within D Days (1011), lesson 12.3.

<div class="done-box" data-lesson="37.1"></div>
