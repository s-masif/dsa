# 0.1 How to study with this handbook

*Core · about 15 minutes · no earlier lessons needed*

This handbook is meant to be read in order, a lesson at a time, with a pencil nearby. Each lesson takes one idea, shows where it comes
from, explains why it works, and then puts it to use on real interview problems. The ideas build on each other, so a lesson near the end
leans on many before it, and the links at the top of every lesson tell you which ones. This short first lesson explains how the lessons are
put together and how to get the most out of them, because the way you study matters at least as much as how much you read.

## What a lesson looks like

Every lesson follows the same shape, so after a few you'll know where to look for what.

It opens without a heading, with a situation and the obvious way to handle it, and shows what goes wrong with the obvious way: too slow, too
much memory, or simply incorrect. Then comes *the idea*, usually worked through by hand on a small example before any general rule is stated,
because a rule is much easier to remember once you've seen it happen. Many lessons include a small step-through visual: press *Step* and watch
every variable change.

After the idea comes the tested code, and then the two questions every interviewer will ask: *why does it work?* and *what does it cost?* The
answers are argued, not just stated, because the argument is what you'll need when a problem doesn't quite match anything you've seen.

Next, the lesson maps out *the kinds* of problems the idea solves. Techniques come in families, and recognising which family a problem belongs to is
often the whole difficulty. A section called *spotting it in a problem* lists the words and constraints that point to the technique, and the
look-alikes that point away from it.

Then come the *worked problems*: two to five real LeetCode problems, each solved in full. You'll see what the problem asks, in plain words; the first
idea most people try and why it fails; the idea that works; the code; its cost; and the edge cases worth testing. Every one of these solutions is
checked automatically against the examples printed in the problem statement and, wherever possible, against a slow but obviously correct brute force on
hundreds of random inputs.

Finally, *mistakes people make* lists the bugs that really happen, the *practice* list gives more problems in a deliberate order (problems solved in the
lesson are marked), and *check yourself* asks a few questions with hidden answers. If you can answer them without looking back, you're ready to move on.

## How to read a lesson

Read the opening problem, then stop and spend two minutes thinking about how you'd solve it. Even a wrong guess makes the explanation stick far better
than reading straight through. Treat the worked problems the same way: read what the problem asks, close the page, and try for ten minutes before reading
the solution.

When a lesson has a step-through visual, say out loud what you expect the next step to be before you press the button. When it has code, type it rather
than copying it, then change one thing, a `<` to a `<=`, say, and predict what breaks. These small habits turn reading into understanding.

## How to use a practice list

Each lesson's practice problems are ordered by purpose. A *foundation* problem uses the technique in its plainest form, and it's the one to solve first.
*Practice* problems add a small twist. A *variation* changes one assumption, so you have to adapt the idea. *Combine* problems need this lesson's idea plus
an earlier one. *Stretch* problems need harder reasoning or meet a tighter limit, and *interview* problems are typical of a real interview round.

For each problem, give yourself about 25 minutes. Start by writing down the brute-force idea and its cost, even if it's obviously too slow, because it gives
you something to improve. If you're stuck, reread the lesson's *spotting it* section and try for ten more minutes. If you're still stuck, read one hint or the
start of a published solution, close it, and finish on your own. After solving, write *one sentence* about what made it work. That sentence is what you'll
review later.

You don't have to finish every problem before moving on. The worked problems plus the first two or three practice problems are a good minimum; come back for
the rest during review.

## How to review

Forgetting is normal, and planned review is the fix. The day after a lesson, re-solve one of its worked problems from memory, without the lesson open. A week
later, re-solve a practice or variation problem. At the end of each part, do the part review. Its problems don't say which technique to use, which is exactly
the skill interviews test: recognising the idea when nobody names it. Part IX trains that skill directly, with a
[pattern drill](../patterns/pattern-drill.md) you can do a round of at any time, and a simple [pattern journal](../patterns/matching.md#how-to-practise-so-matching-gets-easier)
that makes each review faster.

## A realistic pace

At one lesson every day or two, plus practice, the core path takes a few months. Going faster rarely helps. The goal isn't to have seen every technique, but to
be able to *work out* a solution in front of someone, and that comes from repetition and from explaining things to yourself, not from speed.

## Check yourself

??? question "What should you do before reading a worked problem's solution?"
    Read what it asks, close the page, and try it yourself for about ten minutes, starting with a brute-force idea and its cost.

??? question "What's the point of writing one sentence after solving a problem?"
    It captures what made the solution work, and it's what you review later, much faster than re-reading the whole solution.

<div class="done-box" data-lesson="0.1"></div>
