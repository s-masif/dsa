# 37.6 Matching a new problem to one you've seen

*Patterns · about 45 minutes · builds on [37.1](../patterns/reading-clues.md) to [37.5](../patterns/look-alikes.md)*

The last five lessons were about recognising a pattern from clues. This one is about a slightly different skill, and strong solvers rely on it most: looking at a
problem that you have never seen, and thinking "this is really *that* problem that I solved before, in disguise".

It is not magic memory. It is two things:

- a small set of moves that change an unfamiliar problem into a familiar one;
- a way of practising that stores problems in your head by their skeleton, not their story.

## Why matching works

Interview problems are written by people, and people use ideas again. There are thousands of LeetCode problems, but only a few dozen skeletons (lesson
[37.3](../patterns/catalogue.md) lists them). A new problem is almost always an old skeleton with a new story, sometimes with one twist added.

So the question to ask is not "how do I solve this?", but "**which problem that I know does this become?**"

## Step 1: say the skeleton in one sentence

Remove the story, as in lesson [37.1](../patterns/reading-clues.md). Write what is left in one plain sentence, using only words like *list*, *number*, *pair*, *count*,
*smallest*, *steps*, *contiguous*.

If you cannot, you do not understand the problem yet. That is the first thing to fix, with small examples.

- "Koko eats bananas at speed k" → *the smallest k for which a yes/no test passes.*
- "A ball bounces between walls in a maze" → *fewest steps in a grid* (maybe with special moves).
- "Merge accounts that share an email" → *group items that are connected through shared keys.*

## Step 2: try the standard reductions

Most disguises are one of these eight transformations. Go through them and ask "does this one apply?"

**1. Turn an optimisation into a yes/no question.** "Find the smallest x such that ..." often becomes "for a given x, is it possible?", which is easier, followed by binary
search over x if the answer only flips once ([12.3](../core/binary-search-answer.md)). [Koko Eating Bananas (875)](../core/binary-search-answer.md), [Capacity To Ship Packages Within D Days (1011)](../core/binary-search-answer.md), [Split Array Largest Sum (410)](../core/binary-search-answer.md).

**2. Turn subarray sums into pairs of prefix sums.** "A subarray with sum k" is the same as "two prefix sums that differ by k", which is Two Sum on prefix sums ([8.2](../core/prefix-sums-hash-map.md)).
[Subarray Sum Equals K (560)](../core/prefix-sums-hash-map.md), [Subarray Sums Divisible by K (974)](../core/prefix-sums-hash-map.md), [Contiguous Array (525)](../core/prefix-sums-hash-map.md) (replace each 0 by −1 first).

**3. Turn the problem into a graph.** If you move between *states* (positions, words, lock combinations, arrangements) with simple moves, the states are nodes and the
moves are edges. "Fewest moves" becomes BFS ([21.2](../graphs/bfs-dfs.md)). [Word Ladder (127)](../graphs/bfs-dfs.md): words are nodes, one-letter changes are edges. [Happy Number (202)](../core/linked-list-techniques.md): each number points to the next, so it is a
linked list, and "does it loop?" is cycle detection ([11.2](../core/linked-list-techniques.md)). [Find the Duplicate Number (287)](../core/linked-list-techniques.md) is the same idea.

**4. Sort first.** If the order of the input does not matter, sorting often turns a hard search into one pass or two pointers ([13.1](../core/sorting-as-a-tool.md), [6.1](../core/two-pointers-ends.md)). [3Sum (15)](../core/two-pointers-ends.md) becomes "for each
number, Two Sum II on the rest". [Car Fleet (853)](../core/part-2-review.md) becomes one pass from the front of the road.

**5. Look at it from the other side (the complement).** "Longest subarray to *keep*" can be "shortest to *remove*", and vice versa. [Minimum Operations to Reduce X to Zero (1658)](../core/part-2-review.md): removing items from both ends
with total x is the same as keeping the longest middle subarray with sum total − x, a sliding window ([7.2](../core/sliding-window-variable.md)). Counting what you *do not* want and subtracting is the same move.

**6. Change what you are looking at.** Instead of the value, look at the index; instead of the element, look at the gaps or the differences; instead of the people, look at the
seats. [Corporate Flight Bookings (1109)](../core/difference-arrays.md): many range additions become two changes each in a difference array ([8.3](../core/difference-arrays.md)). [Find All Numbers Disappeared in an Array (448)](../core/cyclic-sort.md): values become seat numbers ([6.3](../core/cyclic-sort.md)).

**7. Fix one thing and solve the rest.** With several unknowns, fix one in an outer loop and see whether the remaining problem is one you know. 3Sum fixes the first number.
[Detect Squares (2013)](../extended/geometry.md) fixes the point in the same column. [Max Points on a Line (149)](../extended/geometry.md) fixes the anchor point and groups the rest by slope ([34.2](../extended/geometry.md)).

**8. Shrink the problem and look for the step.** Ask what the answer is for the first i items, and how adding item i + 1 changes it. If it depends only on a few earlier
answers, you have found a DP ([27.1](../dp/memoization.md)). [House Robber (198)](../dp/memoization.md) is "take this house plus the best two houses back, or skip it". [Decode Ways (91)](../dp/dp-1d.md) is Climbing Stairs with a validity check on each step.

## Step 3: compare with the closest problem you know, then check the differences

Once a reduction lands on a problem you know, list what is *different*. Each difference either changes nothing, or tells you exactly what to adapt. For example,
[House Robber II (213)](../dp/tabulation.md) is House Robber with the houses in a circle. The difference is "the first and last houses are neighbours". The adaptation: solve House Robber twice, once without
the first house and once without the last, and take the better. This "same as X, except Y" sentence is also exactly what interviewers want to hear you say.

Lesson [37.5](../patterns/look-alikes.md) is the reminder to check the differences carefully: sometimes the difference is precisely the deciding detail that rules out the old method.

## How to practise so matching gets easier

Recognition is a memory skill, and memory follows how you store things. If you remember "the bananas one", you will never connect it to the ship packages problem. If you
remember "smallest x where a one-way yes/no test passes", you will.

**Keep a pattern journal.** After solving each problem, write three lines, no more:

> *Skeleton:* the one-sentence version.  
> *Pattern:* the name from lesson 37.3, and the lesson.  
> *Key insight:* the one idea that made it work (for example, "the window only works because all numbers are positive").

Then, when a new problem appears, you are searching a list of skeletons and insights, which is what recognition needs.

**Group, do not just collect.** Every week, read your journal grouped by pattern. Seeing five different stories next to the same skeleton is what makes the next disguise
obvious.

**Review with spacing.** Come back to a problem 1 day, 1 week and 1 month after first solving it. Do not re-solve it fully: read the statement, say the skeleton and the
pattern, sketch the key step, and only code it if you got stuck. Spaced review of this kind is a well-established way to make things stick, and it costs a few minutes per
problem.

**Drill recognition on its own.** Recognition is a separate skill from implementation, so practise it separately: read a statement, name the pattern within two minutes,
and check. The [pattern drill](pattern-drill.md) gives you sixty problems from this handbook for exactly that. Aim to get eight out of ten right in each round before
moving on.

**When you are stuck, name three candidates.** Do not stare. Say three patterns that could fit and why each might fail. Ruling candidates out is often how the right one appears.

## Check yourself

??? question "'Find the minimum number of days needed to make m bouquets.' Which reduction comes first?"
    Turn the optimisation into a yes/no test: 'can we make m bouquets by day d?'. If yes for some d, it is yes for every later day, so binary search on d.

??? question "A puzzle has 10,000 possible board positions and you want the fewest moves to solve it. Which reduction?"
    Turn it into a graph: positions are nodes, moves are edges, and 'fewest moves' is BFS from the starting position.

??? question "How is Contiguous Array (525) the same as Subarray Sum Equals K (560)?"
    Replace every 0 with −1. 'Equal numbers of 0s and 1s' becomes 'sum 0', which is Subarray Sum Equals K with k = 0, asking for the longest instead of a count.

<div class="done-box" data-lesson="37.6"></div>
