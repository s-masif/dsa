# 36.1 The interview routine

*Core · about 30 minutes · builds on [0.2](../start/solving-unseen-problems.md) and practice from Parts II to VI*

By now you know the six-step routine of lesson 0.2 and many techniques. A coding round asks for something more: running the routine *aloud*, against a
clock, while someone watches. That's a separate skill, and like any skill it improves with deliberate practice. This lesson describes how a typical
45-minute round goes, what to do in each part of it, and a plan for practising.

## What the interviewer is scoring

Rubrics differ between companies, but they almost always cover the same four things:

| Area | What it looks like |
| --- | --- |
| Problem solving | You clarify, find an approach, improve it, and reason about correctness |
| Coding | Working, readable code at a reasonable pace, without the interviewer's help |
| Verification | You test your own code, find your own bugs, and state complexity correctly |
| Communication | The interviewer can follow your thinking the whole time |

A correct, optimal solution written in silence scores worse than you expect. A clearly explained, slightly slower
solution that you test yourself often scores well.

## The routine with a time budget

For a typical round with one main problem (about 35 to 40 minutes of problem time):

| Minutes | Step | Say out loud |
| --- | --- | --- |
| 0–4 | **Understand** | Restate the task; ask about input size, value ranges, duplicates, empty input, what to return |
| 4–8 | **Examples** | Work one normal and one awkward example by hand, and agree on the expected outputs |
| 8–12 | **Brute force** | Describe it and its cost: "This is O(n²), which is too slow for n = 10⁵" |
| 12–18 | **Find the waste → improve** | Name the repeated work, the technique that removes it, the new cost |
| 18–30 | **Code** | Write the agreed approach; narrate the plan, not every keystroke |
| 30–38 | **Test** | Trace your awkward example line by line; fix bugs you find; state final time and space |
| 38– | **Follow-ups** | Discuss trade-offs and variations (lesson 36.3) |

Two rules matter most:

1. **Agree on the approach before coding.** Ask "Does this approach sound reasonable before I code it?" Coding the
   wrong idea is the most expensive mistake in an interview.
2. **If no better idea comes by about minute 15, code the brute force.** A working simple solution beats an
   unfinished clever one, and improving working code is easier.

## Clarifying questions worth asking

- How large can the input be? (This tells you the target complexity, lesson 2.2.)
- Can values be negative, zero, duplicated? Is the input sorted?
- What should happen on empty input, or if no answer exists?
- Is there exactly one answer, or should I return all / any?
- Can I modify the input? Is extra memory a concern?

## How to practise

- Timed sessions: pick a problem from a part review, set a 35-minute timer, talk aloud (record yourself, or practise
  with a friend).
- Afterwards, write down: where did the time go, what did you say that was unclear, which bug did you miss in
  testing?
- Spread topics: mixed sets from the reviews are closer to real interviews than finishing one topic at a time.
- Re-solve, don't re-read. A problem you solved two weeks ago is excellent practice; solve it again from scratch.

## Check yourself

??? question "You're 15 minutes in with no optimal idea. What do you do?"
    Say so briefly, then code the brute force cleanly and test it. Then look for the waste in the working code, or ask
    for a hint (lesson 36.3).

<div class="done-box" data-lesson="36.1"></div>
