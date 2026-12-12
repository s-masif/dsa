# 36.2 Explaining and defending a solution

*Core · about 30 minutes · builds on [36.1](routine.md)*

Finding a solution is half of a coding interview. The other half is explaining it, so that the interviewer:

- can follow it;
- believes that it is correct;
- agrees with your cost analysis, including the parts that look more expensive than they are.

This lesson is about that explanation: what to say, in what order, and how to defend it when questioned.

## Explain the idea before the code

A good explanation has three sentences:

1. **The observation:** what property of the problem makes it easier. *"If I know the cheapest earlier price, today's
   best sale is just the difference."*
2. **The method:** what you keep and how you update it. *"I scan once, keeping the minimum so far and the best
   profit."*
3. **The cost:** *"That is O(n) time and O(1) extra space."*

Then write the code. If the interviewer can predict your code from those three sentences, you explained it well.

## Justify correctness in one breath

Interviewers often ask "why does this work?" or "can you be sure that it never misses an answer?". Each technique in this handbook has a one-sentence reason.
Memorise them as reasoning, not as words:

| Technique | Why it is correct |
| --- | --- |
| Two pointers on sorted input | The discarded value cannot pair with anything left, because of the sort order (6.1) |
| Sliding window | The rule is monotonic, so start positions we pass can never become valid again (7.2) |
| Binary search | The answer always stays inside `lo..hi` (12.1) |
| Monotonic stack | An item is popped exactly when its answer arrives (10.3) |
| Greedy | Exchange argument: the greedy choice can replace any optimal first choice (26.1) |
| DP | Every case of the last decision is considered, and smaller states are already correct (27.1) |
| BFS shortest path | Nodes are discovered in order of distance (21.2) |
| Dijkstra | The closest unsettled node cannot be improved with non-negative weights (24.1) |

## Defend the complexity

State time and **extra** space separately. Say which variable is which ("n is the number of words, L the longest word").

Expect challenges on three things:

1. **A nested loop that is actually linear.** Explain with the total count: "left only moves forward, so across the whole run the inner loop runs at most n times"
   (lessons 7.2, 10.3).
2. **Hidden costs.** Slicing, `in` on a list, string `+=`, sorting inside a loop. Mention them before you are asked.
3. **Average versus worst case.** "Hash lookups are O(1) on average; in the worst case O(n)" (lesson 5.1). "Quickselect is O(n) expected with a random pivot"
   (lesson 15.3).

## Talking while coding

- Say **what** a block does, not every character: "Now I shrink the window while it has a repeat."
- Name variables so that the code explains itself: `lowest_so_far`, not `m`.
- When you write something subtle, point it out: "Checking before storing, so that an item does not pair with itself."
- If you go quiet to think, say so: "Let me think about the edge case for a moment."

## Check yourself

??? question "Give the three-sentence explanation for Two Sum with a hash map."
    Observation: for each number, the partner that it needs is target − number. Method: walk the list; for each number, look up its partner among the earlier
    numbers in a dict, then store the number. Cost: O(n) time and O(n) space.

<div class="done-box" data-lesson="36.2"></div>
