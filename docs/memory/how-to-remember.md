# 38.1 How to remember what you learn

*Remember it · about 30 minutes · builds on [0.1](../start/how-to-study.md), [37.6](../patterns/matching.md)*

Understanding a technique once is not the same as being able to use it. In an interview, you have a blank editor, a clock and no notes. What you need then
is *recall*: the ability to bring a pattern and its code out of your own memory, quickly and correctly.

This part of the handbook is about recall. It has three lessons:

1. This lesson: what research says about remembering, and a daily method based on how the Qur'an is memorised (hifz).
2. Lesson [38.2](templates.md): 32 templates to recite, each with a memory cue and the one trap that breaks it.
3. Lesson [38.3](revision.md): a revision tracker that tells you each day what to revise.

## Why rereading does not work

Most people study by reading a solution again until it feels familiar. That feeling is misleading. Familiarity is not recall: you recognise the code when you
see it, but you cannot produce it from nothing.

Research on learning agrees with this:

- **Rereading and highlighting are weak.** A large review of ten study techniques (Dunlosky and colleagues, 2013) found that they do not reliably improve
  results.
- **Testing yourself and spacing your practice are strong.** The same review gave its highest rating to only two techniques: *practice testing* (trying to
  recall the material) and *distributed practice* (spreading study over time).
- **The benefit of testing yourself shows up later, not at once.** In a classic experiment (Roediger and Karpicke, 2006), students who restudied a text did
  better on a test five minutes later. But students who tested themselves did better two days later and one week later. So the method that feels better today
  is often the worse one.
- **Mixing problem types helps you choose the method.** In classroom studies of mathematics (Rohrer and Taylor, 2007; Rohrer, Dedrick and Burgess, 2014),
  practice with mixed problem types gave much higher scores weeks later than practice in blocks of one type. In the 2014 study, the scores were 72% against
  38%. The reason matters for interviews: when the types are mixed, you must decide *which* method fits from the problem itself.

## The hifz method, applied to DSA

People who memorise the whole Qur'an (*huffaz*) use a structure that has worked for centuries. It has three parts, and every day contains all three:

| Hifz | What it means | The DSA version | Each day |
| --- | --- | --- | --- |
| **Sabaq** | the new lesson | a new problem or template | 1 to 2 problems |
| **Sabqi** | revision of recent lessons | problems from the last week or so, solved again from memory | the items the tracker shows as sabqi |
| **Manzil** | revision of everything older, in rotation | older problems and templates, solved again from memory | the items the tracker shows as manzil |

Two rules from hifz teaching carry over directly:

1. **Revision comes before new material.** Teachers commonly put sabqi and manzil first in the session, while the mind is fresh, and the new lesson last.
2. **A portion counts as memorised only when you can recite it without looking.** For DSA: a problem is learned only when you can solve it again, from a
   blank file, at least a week later, in under 20 minutes.

The hifz structure and the research say the same thing in different words. Sabqi and manzil are *practice testing*: you recite from memory, not from the page.
They are also *distributed practice*: each portion comes back after a gap.

## Eight techniques for DSA

### 1. Write from a blank file

Never reread a solution to "refresh" it. First try to write it from memory. Only then look, and compare line by line. The effort of recalling is what makes it
stick.

### 2. Space it out

Do not solve the same problem three times in one evening. Solve it today, again in a few days, again in a week, again in a month. The tracker in lesson 38.3
does the counting for you.

**One honest note.** The tracker makes each gap longer than the one before (1, 3, 7, 14, 30, 60, 120 days). That is a convenient rule, and it is widely used.
But research is mixed on whether growing gaps are better than equal gaps. What is clearly supported is the combination of spacing and recalling.

### 3. Mix the problem types

Do not revise five sliding-window problems in a row. Mix them with heaps, graphs and DP. The tracker's manzil list mixes topics on its own. The weekly
[pattern drill](../patterns/pattern-drill.md) mixes them on purpose.

### 4. Learn each template in beats

Experts do not remember more single facts. They remember bigger, meaningful pieces (*chunks*). Studies of chess players (Chase and Simon, 1973) found that
masters remembered real game positions far better than beginners, but not random positions.

So learn each template as a few beats, not as many separate lines. For example, reversing a linked list is four beats: *save next, point back, move prev, move
current*. Every template in lesson 38.2 has a cue like this.

### 5. Learn the trap together with the template

Each template has one mistake that breaks it most often, such as `while lo < hi` in an exact binary search. Lesson 38.2 gives it next to the template.
Reciting the trap with the cue protects you from the bug that you would otherwise make under pressure.

### 6. Rebuild from the reason, not from the shape

If you forget a line, do not guess. Go back to *why* the code works: the invariant (lesson 3.3), or the one-sentence argument from lesson 36.2. For example: "the
answer is always inside `[lo, hi)`, so when `mid` might be the answer, I keep it with `hi = mid`." Understanding is your safety net when memory fails.

### 7. Explain it aloud

After you solve a problem, explain the solution aloud in three sentences: the observation, the method and the cost (lesson 36.2). Explaining shows you at once
which part you do not really understand.

### 8. Keep a pattern journal

After every problem, write one line: *the skeleton was X; the clue was Y* (lesson 37.6). Reading the journal is not the point. Writing it forces you to name the
pattern, and that is the skill that lets you recognise problems from their wording.

## A daily session

| Step | Time | What you do |
| --- | --- | --- |
| 1. Sabqi | 15 to 20 minutes | the recent items that the tracker shows, each from a blank file |
| 2. Manzil | 15 to 20 minutes | the older items that the tracker shows |
| 3. Templates | 10 minutes | two templates from lesson 38.2, written from memory, then compared |
| 4. Sabaq | 30 to 45 minutes | one new problem, with the six-step routine of lesson 0.2 |
| 5. Journal | 2 minutes | one line for each problem |

Once a week, add one round of the pattern drill and one timed mock interview (lesson 36.5).

If you have less time, keep the order and shorten each step. If you miss a day, do the revision first the next day, and skip the new problem. The revision is
what protects what you already know.

## Using AI without losing the benefit

AI can make you feel productive while you learn very little, because it does the recalling for you. These rules keep the benefit:

1. **Try for 30 to 45 minutes before you ask.** Struggling to recall is the learning.
2. **Ask for one hint, not the solution.** For example: "Which pattern fits? Do not show code."
3. **Ask AI to test you, not to teach you.** For example: "Give me a problem that needs a monotonic stack, without naming the pattern."
4. **After any help, mark the item "Needed help" in the tracker.** It comes back the next day, and you solve it again on your own.

## Check yourself

??? question "Why does rereading a solution feel effective when it is not?"
    It makes the code familiar, so you recognise it. But recognising is not recalling: in an interview, you must produce the code from nothing. Self-testing
    builds recall, even though it feels harder.

??? question "What do sabqi and manzil correspond to in memory research?"
    Both are practice testing (reciting from memory) and distributed practice (coming back after a gap). Those are the two techniques that the 2013 review rated
    most useful.

??? question "When does a problem count as memorised?"
    When you can solve it again from a blank file, at least a week later, in under 20 minutes.

## Sources

- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., and Willingham, D. T. (2013). Improving students' learning with effective learning techniques.
  *Psychological Science in the Public Interest*, 14(1).
- Roediger, H. L., and Karpicke, J. D. (2006). Test-enhanced learning: taking memory tests improves long-term retention. *Psychological Science*, 17(3),
  249–255.
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., and Rohrer, D. (2006). Distributed practice in verbal recall tasks: a review and quantitative synthesis.
  *Psychological Bulletin*, 132(3), 354–380.
- Roediger, H. L., and Karpicke, J. D. (2006). The power of testing memory. *Perspectives on Psychological Science*, 1(3), 181–210 (on growing versus equal
  gaps).
- Rohrer, D., and Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science*, 35.
- Rohrer, D., Dedrick, R. F., and Burgess, K. (2014). The benefit of interleaved mathematics practice is not limited to superficially similar kinds of problems.
  *Psychonomic Bulletin & Review*, 21(5), 1323–1330.
- Chase, W. G., and Simon, H. A. (1973). Perception in chess. *Cognitive Psychology*, 4(1), 55–81.
- The sabaq, sabqi and manzil structure, as described by hifz teachers (for example the "How to memorise the Qur'an" articles on Medium, and the Quran Sheikh
  Institute's hifz revision schedule).

<div class="done-box" data-lesson="38.1"></div>
