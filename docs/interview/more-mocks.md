# 36.5 Twelve more timed mock interviews

*Core · about 35 minutes per mock · builds on Parts II to VI and lessons [36.1](routine.md) to [36.4](mock-interviews.md)*

Lesson 36.4 played the interview routine out slowly on three problems. This lesson gives you twelve more, spread across the patterns that interviews use most. With
them, you can practise under realistic conditions.

Several of them come from the part reviews. If you have not done those reviews yet, do them first, because the walkthroughs here give the answers away.

## How to use these

Treat each one as a real interview:

1. Set a timer for 35 minutes.
2. Read only the problem. Then talk aloud (or write) through the routine from lesson 36.1: clarify, examples, brute force, find the waste, improve, code, test, state
   the cost.
3. Write the code without running it.
4. When the timer ends, open the walkthrough and compare. Compare not only the code, but also the order of your thinking.
5. Then run your code on LeetCode.

A rough scoring guide for yourself:

- a working, optimal solution with clear explanations in 35 minutes is a strong result;
- a correct brute force, with the correct idea for the improvement, is a reasonable one;
- silence for ten minutes is the thing to practise away.

All twelve solutions are tested like the handbook's other worked problems: against the problem statement's examples, and against a slow, plainly correct version on
hundreds of random inputs.

## Mock 1: Longest Substring Without Repeating Characters (Medium)

*Given a string, return the length of the longest substring with no repeated characters.* ([LeetCode 3](https://leetcode.com/problems/longest-substring-without-repeating-characters/), lesson 7.2.)

??? note "Walkthrough"
    **Clarify.** Which characters? (Letters, digits, symbols and spaces.) Empty string? (Answer 0.) Substring means contiguous.

    **Examples.** "abcabcbb" → 3 ("abc"). "bbbbb" → 1. "" → 0. "abba" → 2, a good awkward case, as you will see.

    **Brute force.** Check every substring for repeats: O(n²) substrings, each checked in O(n), so O(n³). Mention it and move on.

    **Find the waste.** When a substring from i to j has a repeat, every longer one starting at i has it too. And when we move the start forward, we recheck
    characters we already know about. That is the variable sliding window (lesson 7.2): grow the right end, and when the new character repeats, move the left
    end just past its earlier copy.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc3"
    ```

    **The awkward case.** In "abba", when the second "a" arrives, its earlier copy (index 0) is already *outside* the window, which starts at 2. The check
    `last_seen.get(ch, -1) >= left` ignores copies outside the window; without it, `left` would jump backwards to 1.

    **Cost.** One pass, O(n) time; O(size of the alphabet) memory for the dictionary.

    **Follow-up.** *"At most two distinct characters instead?"* Same window, with a Counter of the window's characters, shrinking while it has more than two keys.

## Mock 2: Car Fleet (Medium)

*Cars drive towards a target along one lane. A car cannot pass another; if it catches up, it slows down and they continue as one fleet. Given the target, each car's
starting position and speed, how many fleets arrive?* ([LeetCode 853](https://leetcode.com/problems/car-fleet/), Part II review.)

??? note "Walkthrough"
    **Clarify.** Positions are distinct. Catching up exactly at the target counts as one fleet.

    **Reduce.** Simulating the cars is messy. Each car has a *solo* arrival time, (target − position) / speed. A car joins the fleet ahead of it if it would arrive no
    later than that fleet when driving alone, because it must catch up somewhere before the target.

    **Order.** Process cars from the one closest to the target backwards. Keep the arrival time of the fleet directly ahead (the slowest so far). A car with a later
    solo time cannot catch it, so it starts a new fleet, which becomes the new one ahead.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc853"
    ```

    **Precision.** The times are fractions. Python's `Fraction` compares them exactly, which matters when two cars arrive at exactly the same moment. (Floats usually
    work here too, but exact arithmetic means you never have to argue about rounding.)

    **Cost.** Sorting, O(n log n), then one pass.

    **Follow-up.** *"Return the size of each fleet."* Count the cars that joined between new fleets.

## Mock 3: Median of Two Sorted Arrays (Hard)

*Given two sorted arrays of sizes m and n, return the median of all their values together, in O(log(m + n)) time.* ([LeetCode 4](https://leetcode.com/problems/median-of-two-sorted-arrays/), Part II review.)

??? note "Walkthrough"
    **Brute force.** Merge them (lesson 15.1), O(m + n), and take the middle. Say it: it is correct and the interviewer will want the faster version next.

    **The idea.** The median splits all the values into a left half and a right half of equal size (the left gets the extra one when the total is odd). Suppose the left
    half takes i values from the first array and half − i from the second. The split is right exactly when the largest value on the left is no bigger than the
    smallest value on the right, and since each array is sorted on its own, that is just two comparisons. If the first array's left part is too big, take fewer from it;
    otherwise take more. That is a binary search on i.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc4"
    ```

    **Details to say out loud.** Search the *shorter* array, so that j = half − i is always a valid count for the longer one. Use −∞ and +∞ for "no value on that side",
    which handles taking nothing or everything from one array.

    **Cost.** O(log min(m, n)) time, O(1) memory.

    **Follow-up.** *"Find the k-th smallest instead."* The same split idea with half replaced by k, or the 'discard k/2 items' recursion.

## Mock 4: Design Twitter (Medium)

*Design a simplified Twitter: `postTweet(userId, tweetId)`, `follow(a, b)`, `unfollow(a, b)`, and `getNewsFeed(userId)`, which returns the 10 most recent tweet ids
from the user and the people they follow, newest first.* ([LeetCode 355](https://leetcode.com/problems/design-twitter/), Part IV review.)

??? note "Walkthrough"
    **Clarify.** Tweet ids are unique. Unfollowing someone you do not follow does nothing. A user never follows themselves.

    **Structures.** Each operation and the speed it needs: posting and following should be O(1); the feed should avoid looking at every tweet ever posted. So: a list
    of (time, tweet) per user, a set of followees per user, and a global clock for the times.

    **The feed.** Each followed user's tweets are already sorted by time. Taking the 10 newest from several sorted lists is a k-way merge with a heap (lesson 19.2):
    start with each user's newest tweet, pop the newest overall, push that user's next one, stop after 10.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc355"
    ```

    **Cost.** For a user following f people, the feed is O(f + 10 log f). Posting, following and unfollowing are O(1).

    **Follow-up.** *"Millions of users?"* This is now system design: precompute feeds when a tweet is posted (fan-out on write) for ordinary users, and merge at read
    time for accounts with huge followings.

## Mock 5: Is Graph Bipartite? (Medium)

*An undirected graph is given as adjacency lists. Can its nodes be split into two groups so that every edge goes between the groups?* ([LeetCode 785](https://leetcode.com/problems/is-graph-bipartite/), Part V review.)

??? note "Walkthrough"
    **Clarify.** The graph may not be connected. No self-loops.

    **Idea.** Try to colour the nodes with two colours so that neighbours differ. Start anywhere with colour 0; its neighbours must be 1, their neighbours 0, and so on.
    Nothing is a guess, so if an edge ever joins two nodes of the same colour, it is impossible. BFS or DFS both work (lesson 21.2).

    ```python
    --8<-- "dsa/worked/l36_5.py:lc785"
    ```

    **Do not forget** the outer loop over every node, for graphs in several pieces.

    **Cost.** O(V + E). The tests compare it with NetworkX's `is_bipartite`.

    **Follow-up.** *"Why does an odd cycle make it impossible?"* Colours must alternate around a cycle, which needs an even length.

## Mock 6: Shortest Path in a Grid with Obstacles Elimination (Hard)

*In a grid of 0s (empty) and 1s (obstacles), move up, down, left or right. You may remove at most k obstacles. Return the fewest steps from the top-left to the
bottom-right corner, or −1.* ([LeetCode 1293](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/), Part V review.)

??? note "Walkthrough"
    **Recognise.** Fewest steps, each costing 1: BFS. But plain BFS over cells is wrong, because reaching a cell with more removals left is better than reaching it
    with fewer, even if it took longer.

    **State.** Make the removals left part of the state: (row, column, removals left). Each state is a node, and BFS over states finds the fewest steps. Moving onto a
    1 uses one removal.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc1293"
    ```

    **A shortcut worth mentioning.** Any path needs at least rows + cols − 2 steps. If k is at least the number of cells strictly between the corners on a staircase
    path (rows + cols − 3), you can clear that path, so that is the answer straight away.

    **Cost.** O(rows × cols × k) states, each with four moves.

    **Follow-up.** *"What if removing an obstacle cost a different amount?"* Then steps and removals are two separate costs; you would use Dijkstra on a combined cost, or
    keep the best removals-left per cell.

## Mock 7: Maximal Square (Medium)

*In a grid of '0' and '1' characters, find the area of the largest square containing only '1's.* ([LeetCode 221](https://leetcode.com/problems/maximal-square/), Part VI review.)

??? note "Walkthrough"
    **Brute force.** For every cell and every size, check the whole square cell by cell. With up to rows × cols corners, min(rows, cols) sizes and up to
    min(rows, cols)² cells per check, that is far too slow for a 300 × 300 grid.

    **State.** Let side[r][c] be the largest square of '1's whose bottom-right corner is (r, c). If (r, c) is '1', the square can extend only as far as the squares ending
    just above, just to the left, and diagonally up-left all allow, so side = 1 + the smallest of those three. Lesson 28.1's grid DP.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc221"
    ```

    **Why the minimum?** A square of side s at (r, c) needs squares of side s − 1 at all three neighbours. If any of them is smaller, so is this one.

    **Cost.** O(rows × cols) time; memory can be cut to one row.

    **Follow-up.** *"Largest rectangle instead?"* Build histograms row by row and use the monotonic-stack histogram solution (lesson 10.3, Largest Rectangle in Histogram).

## Mock 8: Candy (Hard)

*Children stand in a row with ratings. Each gets at least one candy, and a child with a higher rating than a neighbour must get more than that neighbour. What is the
fewest candies in total?* ([LeetCode 135](https://leetcode.com/problems/candy/), Part VI review.)

??? note "Walkthrough"
    **Examples.** [1, 0, 2] → 5 (2, 1, 2). [1, 2, 2] → 4 (1, 2, 1): equal ratings have no rule between them.

    **Split the rule in two.** The rule talks about the left neighbour and the right neighbour. Satisfy each on its own with a greedy pass: left to right, give one more
    than the left neighbour if rated higher; right to left, make sure each child also beats the right neighbour, keeping the larger of the two requirements.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc135"
    ```

    **Why it is the fewest.** Each child's amount is the larger of two lower bounds (the length of the increasing run ending at it from the left, and from the right), and
    any valid assignment must meet both. So nobody gets more than necessary.

    **Cost.** Two passes, O(n). The tests compare it with repeatedly raising any child who breaks the rule until nothing changes.

## Mock 9: Partition to K Equal Sum Subsets (Medium)

*Can the numbers be divided into k non-empty groups with equal sums?* ([LeetCode 698](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/), Part III review. n ≤ 16.)

??? note "Walkthrough"
    **Constraints.** n ≤ 16: exponential search is intended (lesson 37.2).

    **First checks.** The total must divide by k, and no number may exceed total / k.

    **Search.** Place numbers one at a time into k buckets, never letting a bucket go over the goal (backtracking, lesson 16.2). Two kinds of pruning make it fast:
    place the large numbers first, so dead ends appear early; and if two buckets currently hold the same sum, trying the number in both is the same search twice, so
    try only one.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc698"
    ```

    **Cost.** Exponential in the worst case, but the pruning makes it fast at n ≤ 16. A bitmask DP over subsets (lesson 29.1) gives a guaranteed O(n · 2ⁿ).

## Mock 10: Maximum Width of Binary Tree (Medium)

*The width of a level is the distance between its leftmost and rightmost nodes, counting the empty positions between them as if the tree were full. Return the
largest width.* ([LeetCode 662](https://leetcode.com/problems/maximum-width-of-binary-tree/), Part IV review.)

??? note "Walkthrough"
    **Idea.** Number the positions as in a heap: a node at position p has children at 2p and 2p + 1. Then a level's width is (last position − first position + 1). Walk the
    tree level by level (lesson 17.2).

    ```python
    --8<-- "dsa/worked/l36_5.py:lc662"
    ```

    **A detail worth saying.** Positions double on every level, so on a deep, thin tree they would grow to huge numbers. Python copes, but in Java they would overflow.
    Renumbering each level from 0 keeps them small without changing any differences.

    **Cost.** O(n) time, O(width) memory for one level.

## Mock 11: Continuous Subarray Sum (Medium)

*Is there a subarray of length at least 2 whose sum is a multiple of k?* ([LeetCode 523](https://leetcode.com/problems/continuous-subarray-sum/), Part II review.)

??? note "Walkthrough"
    **Reduce.** A subarray's sum is a difference of two prefix sums. It is a multiple of k exactly when the two prefix sums have the *same remainder* mod k. So look for a
    repeated remainder (lesson 8.2), with the two positions at least 2 apart.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc523"
    ```

    **Details.** Store remainder 0 at index −1, so a prefix that is itself a multiple counts. Keep only the *earliest* index for each remainder, to make the subarray as
    long as possible; overwriting it would miss answers like [0, 0]
    with k = 1, where the two zeros only qualify because the remainder 0 was first seen before the list started.

    **Cost.** O(n) time, O(min(n, k)) memory.

## Mock 12: Longest String Chain (Medium)

*Word a is a predecessor of word b if inserting exactly one letter into a gives b. Return the length of the longest chain of words, each a predecessor of the next.*
([LeetCode 1048](https://leetcode.com/problems/longest-string-chain/), Part VI review.)

??? note "Walkthrough"
    **Recognise.** It is a longest path in a graph where every edge goes from a shorter word to a longer one, so there are no cycles: DP in order of length (lesson 28.3
    has the same shape as LIS).

    **Going backwards is cheaper.** Checking every pair of words is O(n² · L). Instead, for each word, delete one letter at a time to produce its possible predecessors and
    look them up in a dictionary: O(n · L²) for words of length up to L.

    ```python
    --8<-- "dsa/worked/l36_5.py:lc1048"
    ```

    **Cost.** Sorting plus O(n · L²). With L ≤ 16, that is small.

## After the mocks

Keep a list of where you got stuck: clarifying, finding the brute force, naming the waste, coding, or explaining the cost. The pattern of those notes tells you what to
practise next. It does that much better than the number of problems solved.

<div class="done-box" data-lesson="36.5"></div>
