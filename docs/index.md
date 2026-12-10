# DSA Handbook

This is a course in data structures and algorithms that starts from zero. It adds one idea at a time, in Python,
until you can sit down with a problem you've never seen, work out a solution, and explain why it works.

## How it works

There's one path. The lessons are numbered, and each one uses only what came before it, so the first time through, read them in order.
Every technique appears as the fix for something wasteful in the obvious solution, so you see *why* it exists, not just what it is.

Each lesson gives you the full picture of its topic: the idea worked through by hand, the families of problems it solves, the signs that
point to it in a problem statement, and the argument for why it's correct and what it costs. Then it solves several real LeetCode problems
in full, including the first idea most people try and why it fails, and ends with a practice list ordered from easy to interview level.

All the code is tested. Every piece of Python on these pages is included from a file that's checked automatically. The worked LeetCode
solutions are run against the examples printed in each problem statement, and, wherever possible, against a slow but plainly correct
version on hundreds of random inputs. Graph algorithms are also compared with the independent NetworkX library, and many classic algorithms
with the open-source TheAlgorithms collection.

## The path

| Part | What you'll be able to do |
| --- | --- |
| 0. Start here | Study well, and tackle a problem you've never seen |
| I. Foundations | Understand how Python stores data, judge how fast code is, and use the bit of maths algorithms need |
| II. Core patterns | Arrays, hashing, two pointers, sliding windows, prefix sums, stacks, queues, linked lists, binary search, intervals |
| III. Recursion and sorting | Recursion, sorting algorithms, trying every option with backtracking |
| IV. Trees and heaps | Binary trees, search trees, heaps, tries |
| V. Graphs | BFS, DFS, ordering tasks, grouping with Union-Find, shortest routes |
| VI. Greedy and DP | When the locally best choice is safe, and dynamic programming step by step |
| VIII. Interview layer | Run your approach against the clock, and explain and defend it |
| VII. Extended topics | Harder material for tougher rounds: bits, string matching, range queries, advanced graphs, caches, games, geometry |
| IX. Recognising patterns | Read a problem for clues, map it to one of a few dozen patterns, and match it to problems you've already solved |

Do Part VIII before Part VII: the interview lessons only need Parts II to VI, and Part VII is for later. Part IX can be read any time after Part II,
and it's worth reading again once you've finished Part VI: its [pattern catalogue](patterns/catalogue.md) and [pattern drill](patterns/pattern-drill.md)
are the quickest way to train recognising which technique a problem needs.

The lessons come in tiers. *Core* lessons cover what most coding interviews expect. *Extended* lessons are for harder rounds, once
you're comfortable with Core. *Reference* notes briefly describe topics that rarely come up.

## Where to start

New to algorithms? Begin with [How to study with this handbook](start/how-to-study.md). Already comfortable with
Python? Still read [How to solve a problem you've never seen](start/solving-unseen-problems.md), because every later
lesson leans on it.

When you want a quick reminder of everything, there's a printable [cheat sheet](reference/cheat-sheet.md).

The "I've finished this lesson" ticks are saved only in your own browser.
