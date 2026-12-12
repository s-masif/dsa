# 36.3 Hints, changed constraints, getting unstuck

*Core · about 30 minutes · builds on [36.2](explaining.md)*

Interviews rarely go in a straight line:

- you get stuck;
- or the interviewer gives you a hint;
- or, just as you finish, they change the problem. What if the input were sorted? What if it did not fit in memory? What if there were negative numbers?

This lesson is about handling all of that calmly:

- a short list of prompts for getting unstuck;
- how to use a hint well;
- how to adapt when the problem changes.

## When you're stuck: prompts to try, in order

1. **Solve a tiny case by hand,** and watch what *you* do. Your hands often find the algorithm first.
2. **Ask what the brute force repeats** (lesson 0.2).
    - Repeated searches → hashing or sorting.
    - Repeated sums → prefix sums or a window.
    - Repeated subproblems → DP.
3. **Ask what sorting would give you.** Pairs, neighbours and intervals often become easy after sorting.
4. **Ask what the limits suggest.** n ≤ 20: try all subsets. n ≤ 10⁵: O(n log n). Small values: count them.
5. **Think about the answer instead of the input.** "Smallest value that works" → binary search on the answer (lesson 12.3).
6. **Change the representation.** Is it secretly a graph? Can 0s become −1s? Can you work backwards?

Saying which of these you are trying is itself good communication.

## Using a hint

Hints are normal, and they do not end your chances. Ignoring them often does.

- **Take it seriously.** Repeat it in your own words, and connect it to your approach: "So if I sort first, equal values are next to each other, which means…"
- **Do not ask for the full solution.** Ask a narrow question: "Is there a property of the input that I am not using?"
- **Move faster after a hint.** Show that a small push is enough for you to finish.

## Follow-ups and changed constraints

After a working solution, interviewers often change one condition. Here are common ones, and the usual responses:

| Change | Usual direction |
| --- | --- |
| "The input is very large / does not fit in memory" | Stream it; keep O(1) or O(k) state; heaps of size k (19.2) |
| "Now there are many queries" | Precompute: prefix sums, sorting plus binary search, hash maps |
| "The input is sorted" | Two pointers or binary search instead of hashing |
| "Values can be negative" | Sliding window may break; prefix sums with a hash map (8.2) |
| "Return all answers, not one" | Backtracking (16.1), or collect while scanning |
| "Can you do it in O(1) extra space?" | In-place pointers (6.2), reuse the input, bit tricks |
| "The data changes between queries" | Balanced structures, heaps, Fenwick/segment trees (32.1) |
| "Do it in a distributed / concurrent setting" | Discuss partitioning and merging results; usually a conversation, not code |

Before you answer, say how the change affects the **reason why your solution works**. That shows understanding, not memorisation.

## Recovering from a bug

If testing shows a bug:

1. Say so.
2. Explain the cause.
3. Fix the smallest thing.
4. Run the example again.

Finding your own bug calmly scores better than code that only looked correct.

## Check yourself

??? question "Your sliding-window solution works for positive numbers. The interviewer allows negatives. What do you say?"
    The window relied on the sum growing as the window grows. With negatives, that fails, so shrinking could skip answers. Change to prefix sums with a hash map,
    which does not need that property: O(n) time and O(n) space.

<div class="done-box" data-lesson="36.3"></div>
