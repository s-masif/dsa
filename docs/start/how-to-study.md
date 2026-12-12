# 0.1 How to study with this handbook

*Core · about 15 minutes · no earlier lessons needed*

Read this handbook in order, one lesson at a time, with a pencil near you. Each lesson takes one idea. It shows where the idea comes from,
explains why it works, and then uses it on real interview problems.

The ideas build on each other. A lesson near the end uses many lessons before it. The links at the top of each lesson tell you which ones.

This first lesson is short. It explains how the lessons are built and how to get the most from them. *How* you study is at least as important
as *how much* you read.

## What a lesson looks like

Every lesson has the same shape. After a few lessons, you will know where to look for each part.

**The opening.** The lesson starts without a heading. It gives a situation and the obvious way to handle it. Then it shows what goes wrong with
the obvious way: it is too slow, it uses too much memory, or it gives wrong answers.

**The idea.** Next comes *the idea*. Usually the lesson first works through it by hand on a small example, and only then states the general rule.
A rule is much easier to remember when you have seen it happen. Many lessons have a small step-through visual: press *Step* and watch every
variable change.

**The code, and two questions.** After the idea comes the tested code. Then come the two questions that every interviewer asks:

- *Why does it work?*
- *What does it cost?* (How much time and memory does it need?)

The lesson gives an argument for each answer, not only the answer. You need the argument when a problem does not quite match anything that you
have seen.

**The kinds of problems.** Next, the lesson shows *the kinds* of problems that the idea solves. Techniques come in families. Often the hardest
part of a problem is to see which family it belongs to. A section called *spotting it in a problem* lists:

- the words and limits in a problem that point to the technique;
- the look-alikes, which seem similar but point away from it.

**Worked problems.** Then come the *worked problems*: two to five real LeetCode problems, each solved in full. For each one you see:

1. what the problem asks, in plain words;
2. the first idea that most people try, and why it fails;
3. the idea that works;
4. the code;
5. its cost;
6. the edge cases to test.

Each of these solutions is checked automatically. It must give the answers printed in the problem statement. Where possible, it must also agree
with a *brute force* (a slow but clearly correct solution that tries everything) on hundreds of random inputs.

**The end of the lesson.** Finally:

- *Mistakes people make* lists the bugs that really happen.
- *Practice* gives more problems in a planned order. Problems that the lesson solves are marked.
- *Check yourself* asks a few questions with hidden answers. If you can answer them without looking back, you are ready to continue.

## How to read a lesson

Read the opening problem. Then stop and think for two minutes about how you would solve it. A wrong guess is fine. Even a wrong guess makes the
explanation stay in your memory much better than if you only read.

Use the worked problems in the same way:

1. Read what the problem asks.
2. Close the page.
3. Try for ten minutes.
4. Then read the solution.

When a lesson has a step-through visual, say out loud what you expect the next step to be. Then press the button and compare.

When a lesson has code, type it. Do not copy it. Then change one thing, for example a `<` to a `<=`, and predict what breaks. These small habits
change reading into understanding.

## How to use a practice list

Each problem in a practice list has a purpose. The purposes come in this order:

- **Foundation**: uses the technique in its simplest form. Solve this one first.
- **Practice**: adds a small change.
- **Variation**: changes one assumption, so you must adapt the idea.
- **Combine**: needs this lesson's idea plus an idea from an earlier lesson.
- **Stretch**: needs harder reasoning or must meet a tighter limit.
- **Interview**: is typical of a real interview round.

For each problem, use about 25 minutes:

1. First, write down the brute-force idea and its cost. Do this even if the idea is clearly too slow. It gives you something to improve.
2. If you are stuck, read the lesson's *spotting it* section again, and try for ten more minutes.
3. If you are still stuck, read one hint or the start of a published solution. Close it, and finish on your own.
4. After you solve the problem, write *one sentence* about what made the solution work. You will review that sentence later.

You do not need to finish every problem before you continue. A good minimum is the worked problems plus the first two or three practice problems.
Come back for the rest when you review.

## How to review

Forgetting is normal. Planned review is the fix:

- **The day after a lesson**: solve one of its worked problems again from memory, with the lesson closed.
- **A week later**: solve a practice or variation problem again.
- **At the end of each part**: do the part review. Its problems do not tell you which technique to use. That is exactly the skill that interviews
  test: to see the idea when nobody names it.

Part IX trains that skill directly. It has a [pattern drill](../patterns/pattern-drill.md), where you can do one round at any time, and a simple
[pattern journal](../patterns/matching.md#how-to-practise-so-matching-gets-easier) that makes each review faster.

Part X makes sure that you keep what you learn. Lesson [38.1](../memory/how-to-remember.md) explains the daily method, and the
[revision tracker](../memory/revision.md) tells you what to solve again each day.

## A realistic pace

At one lesson every day or two, plus practice, the core path takes a few months. Going faster rarely helps. The goal is not to see every technique.
The goal is to *work out* a solution while someone watches you. That skill comes from repetition and from explaining things to yourself, not from
speed.

## Check yourself

??? question "What should you do before reading a worked problem's solution?"
    Read what it asks, close the page, and try it yourself for about ten minutes. Start with a brute-force idea and its cost.

??? question "What's the point of writing one sentence after solving a problem?"
    The sentence records what made the solution work. You review it later, and that is much faster than reading the whole solution again.

<div class="done-box" data-lesson="0.1"></div>
