# DSA Handbook

This is a course in data structures and algorithms (DSA). It starts from zero and adds one idea at a time, in Python. At the end, you can
take a problem that you have never seen, find a solution, and explain why the solution is correct.

## How it works

There is one path. The lessons have numbers, and each lesson uses only what came before it. So the first time, read them in order.

Each technique starts as the fix for a problem. First you see the obvious solution. Then you find where it wastes work. Then the
technique removes that waste. This way you learn *why* a technique exists, not only what it is.

Each lesson gives you the full picture of its topic:

- the idea, worked through by hand on a small example;
- the kinds of problems that the idea solves;
- the signs in a problem statement that point to the idea;
- the argument for why it is correct, and how much time and memory it needs.

Then the lesson solves several real LeetCode problems in full. It often shows the first idea that most people try, and why that idea fails.
Each lesson ends with a practice list, ordered from easy to interview level.

All the solutions are tested. The code in the lessons comes from files that a test suite checks automatically, and the short `>>>` examples
run as tests too. (A few very small fragments, which show only one line of an idea, are not run.) The worked LeetCode solutions must give the
answers printed in each problem statement. Where possible, they must also agree with a slow but clearly correct version on hundreds of random
inputs. The graph algorithms are also compared with NetworkX, an independent graph library. Many classic algorithms are compared with
TheAlgorithms, an open-source collection of algorithms.

## The path

| Part | What you will be able to do |
| --- | --- |
| 0. Start here | Study well, and start on a problem that you have never seen |
| I. Foundations | Understand how Python stores data, estimate how fast code is, and use the small amount of maths that algorithms need |
| II. Core patterns | Arrays, hashing, two pointers, sliding windows, prefix sums, stacks, queues, linked lists, binary search, intervals |
| III. Recursion and sorting | Recursion, sorting algorithms, trying every option with backtracking |
| IV. Trees and heaps | Binary trees, search trees, heaps, tries |
| V. Graphs | BFS, DFS, ordering tasks, grouping with Union-Find, shortest routes |
| VI. Greedy and DP | When the best local choice is safe, and dynamic programming step by step |
| VIII. Interview layer | Solve a problem against the clock, and explain and defend your approach |
| VII. Extended topics | Harder material for harder rounds: bits, string matching, range queries, advanced graphs, caches, games, geometry |
| IX. Recognising patterns | Read a problem for clues, connect it to one of a few dozen patterns, and match it to problems that you already solved |
| X. Remember it | Keep what you learn: a daily revision method based on hifz (sabaq, sabqi, manzil), 32 templates to recite, and a tracker that tells you what to revise each day |

Do Part VIII before Part VII. The interview lessons need only Parts II to VI, and Part VII is for later.

You can read Part IX at any time after Part II. Read it again when you finish Part VI. Its [pattern catalogue](patterns/catalogue.md) and
[pattern drill](patterns/pattern-drill.md) are the quickest way to practise one skill: seeing which technique a problem needs.

Start Part X in your first week, not at the end. Its [revision tracker](memory/revision.md) only helps if you add each problem on the day you solve it.

The lessons come in three tiers:

- *Core* lessons cover what most coding interviews expect.
- *Extended* lessons are for harder rounds. Start them when you are comfortable with Core.
- *Reference* notes give short descriptions of topics that rarely come up.

## Where to start

Are you new to algorithms? Start with [How to study with this handbook](start/how-to-study.md).

Are you already comfortable with Python? Still read [How to solve a problem you have never seen](start/solving-unseen-problems.md), because every
later lesson uses it.

For a quick reminder of everything, use the printable [cheat sheet](reference/cheat-sheet.md).

The "I've finished this lesson" ticks are saved only in your own browser.
