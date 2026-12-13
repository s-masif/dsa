# 36.3 Hints, changed constraints, getting unstuck

*Core · about 30 minutes · builds on [36.2](explaining.md)*

Interviews rarely go in a straight line. You get stuck, or the interviewer gives you a hint, or, just as you finish, they change the problem: what
if the input were sorted, what if it didn't fit in memory, what if there were negative numbers? This lesson is about handling all of that calmly: how
to use a hint well, a short list of prompts for getting unstuck, and how to adapt when the problem changes.

## When you're stuck: prompts to try, in order

1. **Solve a tiny case by hand** and watch what *you* do. Your hands often find the algorithm first.
2. **Ask what the brute force repeats** (lesson 0.2). Repeated searches → hashing or sorting; repeated sums → prefix
   sums or a window; repeated subproblems → DP.
3. **Ask what sorting would give you.** Pairs, neighbours, intervals often become easy after sorting.
4. **Ask what the constraints suggest.** n ≤ 20: try all subsets. n ≤ 10⁵: O(n log n). Values small: count them.
5. **Think about the answer instead of the input.** "Smallest value that works" → binary search on the answer
   (lesson 12.3).
6. **Change the representation.** Is it secretly a graph? Can 0s become −1s? Can you work backwards?

Saying which of these you're trying is itself good communication.

## Using a hint

Hints are normal and don't end your chances; ignoring them often does.

- Take it seriously: repeat it in your own words and connect it to your approach. "So if I sort first, equal
  values are adjacent, which means…"
- Don't ask for the full solution. Ask a narrow question: "Is there a property of the input I'm not using?"
- Move faster after a hint: show that a small nudge is enough for you to finish.

## Follow-ups and changed constraints

After a working solution, interviewers often change one condition. Common ones and the usual responses:

| Change | Usual direction |
| --- | --- |
| "The input is very large / doesn't fit in memory" | Stream it; keep O(1) or O(k) state; heaps of size k (19.2) |
| "Now there are many queries" | Precompute: prefix sums, sorting plus binary search, hash maps |
| "The input is sorted" | Two pointers or binary search instead of hashing |
| "Values can be negative" | Sliding window may break; prefix sums with a hash map (8.2) |
| "Return all answers, not one" | Backtracking (16.1), or collect while scanning |
| "Can you do it in O(1) extra space?" | In-place pointers (6.2), reuse the input, bit tricks |
| "The data changes between queries" | Balanced structures, heaps, Fenwick/segment trees (32.1) |
| "Do it in a distributed / concurrent setting" | Discuss partitioning and merging results; usually a conversation, not code |

Before answering, say how the change affects the **reason your solution works**. That shows understanding rather than
memorisation.

## Recovering from a bug

If testing reveals a bug: say so, explain the cause, fix the smallest thing, and re-run the example. Finding your own
bug calmly scores better than code that only looked right.

## Check yourself

??? question "Your sliding-window solution works for positive numbers. The interviewer allows negatives. What do you say?"
    The window relied on sums growing as it grows; with negatives that fails, so shrinking could skip answers. Switch
    to prefix sums with a hash map, which doesn't need that property, at O(n) time and O(n) space.

<div class="done-box" data-lesson="36.3"></div>
