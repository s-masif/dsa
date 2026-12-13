# Implementation status

Last updated: 8 Dec 2026. All 82 pages are written, plus a printable cheat sheet.

Depth and voice rewrite (8 Dec 2026): every lesson was rewritten by hand in the book-like voice of `STYLE.md`
(paragraphs instead of form labels, an opening that sets up the problem, the idea worked by hand, the families or
"kinds" of the technique, how to spot it, and its mistakes). Every lesson with a practice list now also solves
2 to 11 of its LeetCode problems in full, in `src/dsa/worked/` (241 problems in total). The site grew from about
46,000 to about 124,000 words.

## How the code is verified

1. **Brute-force comparisons** (written for this project): every solution against a slow, obvious version on
   thousands of random inputs.
2. **Independent implementations** (not written for this project): NetworkX for all graph algorithms and
   TheAlgorithms/Python for strings, DP, sorting, data structures, number theory and bits
   (`tests/test_independent_references.py`).
3. **Official worked examples**: 598 examples from 252 problem statements (`tests/test_official_examples.py` and
   `tests/test_worked.py`), which checks that each problem was understood the way LeetCode means it. Design problems
   replay LeetCode's call sequences; problems with several right answers use a checker instead of one fixed answer.
4. **Worked solutions** (`tests/test_worked.py`): each of the 241 registered solutions must use a verified, free
   problem number, reproduce the statement's examples, and agree with a brute force on random inputs (fixed seeds).
   Four problems whose answers are random (380, 382, 398, 528) are checked by their frequencies instead.
5. **Planted bugs**: `tools/mutation_check.py` plants 10 typical bugs one at a time; the suite catches all 10.
6. **Every `>>>` example in the lessons** runs as a test.

Total: 1,107 tests (5 skipped by design). Numbers quoted in the lesson text that no other test covers are
checked in `tests/test_lesson_claims.py`. Not done: submitting solutions to LeetCode's own judge.

## Lessons

| Lesson | Status | Notes |
| --- | --- | --- |
| 0.1, 0.2 | code-tested | 0.2 code compared with brute force on 3,000 random inputs |
| 1.1, 1.2 | code-tested | All `>>>` examples executed by tests |
| 2.1, 2.2, 2.3 | code-tested | Every stated step count checked exactly; CPython list growth measured |
| 3.1 to 3.5 | code-tested | Examples executed; two operator-precedence mistakes caught and fixed by the tests |
| 4.1, 4.2 | code-tested | Insert/delete checked against `list` on 2,000 random cases |
| 5.1, 5.2 | code-tested | Hash map checked against `dict`; Two Sum and Top-K against brute force |
| 6.1, 6.2 | code-tested | Pair sum, 3Sum, container, compaction rules against brute force |
| 7.1, 7.2 | code-tested | All window solutions against brute force on random inputs |
| 8.1, 8.2, 8.3 | code-tested | Prefix sums, subarray-sum counting (with negatives), difference and 2D prefix arrays against brute force |
| 9.1 | code-tested | Kadane and maximum product against brute force on 3,000 lists |
| 10.1 to 10.4 | code-tested | Brackets, RPN, MinStack, two-stack queue, next greater, histogram, window maximum against brute force |
| 11.1, 11.2 | code-tested | Reversal, merge, middle, removal, every cycle position up to 11 nodes |
| 12.1 to 12.3 | code-tested | Matches `bisect` on 5,000 cases; iteration bound checked for every n < 300; rotated arrays |
| 13.1, 13.2 | code-tested | Merge, insert, sweep-line rooms against brute force |
| II.R | drafted | Review page with clue table; hints hidden until opened |
| 14.1, 14.2 | code-tested | Call counts of naive Fibonacci checked against the stated formula 2F(n+1) - 1 |
| 15.1 to 15.4 | code-tested | Sorts against `sorted`; stability; inversions; partition property; quickselect |
| 16.1, 16.2 | code-tested | Generators against `itertools`; duplicate rules; N-Queens counts for n = 1..8 |
| III.R | drafted | Review page with clue table |
| 17.1 to 17.3 | code-tested | Traversals (recursive = iterative), height, diameter, balance, path sum, LCA on 800 random trees vs brute force |
| 18.1 | code-tested | BST insert/search/kth/validate, including the ancestor-bounds trap |
| 19.1, 19.2 | code-tested | Hand-written heap keeps the heap rule after every operation; top-k, k-way merge, running median vs `statistics.median` |
| 20.1 | code-tested | Trie vs set and `startswith` |
| IV.R | drafted | Review page with clue table |
| 21.1 to 25.1 | code-tested | BFS/DFS, components, islands, multi-source BFS, topological order, cycle checks, Union-Find, Dijkstra, 0-1 BFS, Bellman-Ford (with k-edge limit), Floyd-Warshall, Kruskal, Prim: each against an independent brute force on random graphs |
| V.R | drafted | Review page with clue table |
| 26.1 | code-tested | Greedy solutions vs brute force; every counterexample in the lesson is itself tested |
| 27.1 to 28.3 | code-tested | House robber in four forms, coin change (min and ways), word break, decode ways, grid paths, LCS, edit distance, knapsack (2D, 1D, unbounded), subset sum, LIS (both): each vs brute force or an independent recursion |
| 29.1 | code-tested | Stock with cooldown, burst balloons, tree DP, bitmask assignment vs brute force |
| VI.R | drafted | Review page with clue table |
| 36.1 to 36.3 | drafted | Guidance lessons (no algorithm code) |
| 36.4 | code-tested | Three mock walkthroughs; every solution against brute force |
| 30.1 to 35.1 | code-tested | Bits (vs 32-bit wrap-around), KMP / rolling hash / Z (vs direct search and definitions), Fenwick / segment tree / sparse table (vs direct computation with updates), SCC / bridges / Euler / matching (vs brute force), number theory (vs built-ins), samplers (frequency checks), LRU / LFU (vs reference models) |
| Reference notes | drafted | Short descriptions, no code |

No lesson is marked `reviewed` yet: that needs a human read-through.

## Problems

295 distinct practice problems across 65 lessons, each verified against two independent indexes (number, title, URL slug,
difficulty, and whether it needs LeetCode Premium). See `data/problem_checks.json`.

## Not verified here

- The first GitHub Actions run of this repository and the Pages setting (Source: GitHub Actions).

- The main site with the new navbar page (Ruby gems could not be downloaded here). It's one page copied from the
  existing paper-feed pattern.

## Next steps

1. A human read-through of each lesson, marking it `reviewed` here (nothing is marked reviewed yet).
2. After deploying: confirm the GitHub Actions run, the `/dsa/` pages and the navbar link on the live site.
3. Optional later additions: lazy segment trees, more mock interviews.
4. Submitting the worked solutions to LeetCode's own judge (not possible from here).
