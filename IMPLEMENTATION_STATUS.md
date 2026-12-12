# Implementation status

Last updated: 12 Dec 2026. All 106 pages are written, plus a printable cheat sheet.

Part X, Remember it (12 Dec 2026): three new pages. 38.1 explains a daily revision method based on hifz (sabaq, sabqi,
manzil) and on memory research (retrieval practice, spacing, interleaving). 38.2 lists 32 templates to recite, generated
from `data/templates.yaml`; each shows tested code from `src/`, a memory cue and its most common trap. For every template,
at least two published implementations were read (not run): doocs/leetcode, TheAlgorithms/Python, NetworkX and the
CPython standard library; the differences found are recorded in the data file (for example, TheAlgorithms' 'diameter'
counts nodes through the root only). `tests/test_templates.py` compares each template's behaviour with an independent
reference (bisect, heapq, itertools, OrderedDict, NetworkX or a brute force) and shows that two of the listed traps are
real bugs. 38.3 is a revision tracker (`docs/assets/revision.js`) that stores progress only in the browser and can export
and merge backups between computers; its scheduling rules are tested under Node (`tests/test_revision_js.py`), and the
page was clicked through in headless Chrome (add, review, export, merge into a second profile, reject a bad backup).

Simplified Technical English rewrite (12 Dec 2026): all 103 pages were rewritten by hand to follow ASD-STE100 principles
at about 80% (short sentences, one idea at a time, active voice, terms defined at first use, no contractions in prose,
numbered steps, tables for kinds and choices, "why" before "how"), in the "clear but warm" voice the user chose. No
content was removed: `ste_check.py` (kept outside the repository) compared every page with the pre-rewrite version and
confirmed that every code include, stepper, done-box, problem link and code block is unchanged, that no heading was
renamed and no maths or `???` block was lost. Pages grew by 0 to 26% (about 172,000 words in total). Ten errors or
ambiguities found in the original text were corrected and listed for the user (see the round-4 errata in the delivery
notes); two of them now have tests in `tests/test_lesson_claims.py`.

Round 3 (10 Dec 2026): seven new lessons (6.3 cyclic sort, 16.3 meet in the middle, 29.2 games and minimax, 29.3 digit DP,
32.2 lazy propagation, 33.2 binary lifting, 34.2 geometry), a new Part IX on recognising patterns (37.1 to 37.6 and a
generated pattern drill), 1.3 The Python toolkit, 36.5 with twelve more timed mock interviews, a glossary, study plans,
a 'Follow-ups interviewers ask' section in every topic lesson, five more step-through traces, Blind 75 / NeetCode 150
tags on every practice list, and a `leetcode/` folder of judge-ready files for all 287 worked problems. The site is now
about 160,000 words.

Depth and voice rewrite (8 Dec 2026): every lesson was rewritten by hand in the book-like voice of `STYLE.md`
(paragraphs instead of form labels, an opening that sets up the problem, the idea worked by hand, the families or
"kinds" of the technique, how to spot it, and its mistakes). Every lesson with a practice list now also solves
2 to 12 of its LeetCode problems in full, in `src/dsa/worked/` (241 problems after round 2, 287 after round 3). The site
grew from about 46,000 to about 124,000 words in round 2.

## How the code is verified

1. **Brute-force comparisons** (written for this project): every solution against a slow, obvious version on
   thousands of random inputs.
2. **Independent implementations** (not written for this project): NetworkX for all graph algorithms and
   TheAlgorithms/Python for strings, DP, sorting, data structures, number theory and bits
   (`tests/test_independent_references.py`).
3. **Official worked examples**: 702 examples from 297 problem statements (`tests/test_official_examples.py` and
   `tests/test_worked.py`), which checks that each problem was understood the way LeetCode means it. Design problems
   replay LeetCode's call sequences; problems with several right answers use a checker instead of one fixed answer.
4. **Worked solutions** (`tests/test_worked.py`): each of the 287 registered solutions must use a verified, free
   problem number, reproduce the statement's examples, and agree with a brute force on random inputs (fixed seeds).
   Four problems whose answers are random (380, 382, 398, 528) are checked by their frequencies instead.
5. **Planted bugs**: `tools/mutation_check.py` plants 14 typical bugs one at a time; the suite catches all 14. (In round 3 it
   first missed one, a lazy segment tree that forgot to clear an older 'add' when a 'set' arrived, because no LeetCode
   problem mixes the two; `tests/test_lazy_tree.py` now checks mixed sequences against a plain list.)
6. **Every `>>>` example in the lessons** runs as a test.
7. **Judge-ready files** (`tests/test_judge_ready.py`): each file in `leetcode/` is regenerated and compared with the folder,
   then executed in a fresh namespace and called the way LeetCode calls it, against the statement's examples and the same
   random brute-force checks.
8. **Problem references** (`tests/test_problem_refs.py`): every '[Title (number)](lesson)' link in the lessons must match
   `data/problems.yaml` exactly and point at a lesson that lists that problem.
9. **Traces** (`tests/test_traces_extra.py`): the new step-through traces must end with the tested solution's answer.

Total: 1,612 tests (5 skipped by design; the Node test skips if Node.js is not installed). Numbers quoted in the lesson text that no other test covers are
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
| 6.3 | code-tested | Cyclic sort and sign marking (448, 645, 442, 41) against sets and counting; the one-line swap bug is itself tested |
| 1.3 | code-tested | All 64 `>>>` examples executed by tests |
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
| 16.3 | code-tested | 1755 and 2035 against trying every subset; timed on 40 and 30 items |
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
| 29.2 | code-tested | Nim against the winning/losing table; interval games against a plain two-score search; Can I Win against a game-tree search |
| 29.3 | code-tested | 233, 902, 357, 600 against checking every number up to a few thousand |
| VI.R | drafted | Review page with clue table |
| 36.1 to 36.3 | drafted | Guidance lessons (no algorithm code) |
| 36.4 | code-tested | Three mock walkthroughs; every solution against brute force |
| 36.5 | code-tested | Twelve mocks; each solution against the statement's examples and a brute force (785 against NetworkX) |
| 37.1 to 37.6, drill | drafted | Guidance lessons; every problem reference checked against the problem list; drill generated from it |
| 30.1 to 35.1 | code-tested | Bits (vs 32-bit wrap-around), KMP / rolling hash / Z (vs direct search and definitions), Fenwick / segment tree / sparse table (vs direct computation with updates), SCC / bridges / Euler / matching (vs brute force), number theory (vs built-ins), samplers (frequency checks), LRU / LFU (vs reference models) |
| 32.2, 33.2, 34.2 | code-tested | Lazy tree (732, 699, 715) against direct models; binary lifting (1483, 1123, 2846) against walking and BFS paths; geometry against cell counting, `Fraction` slopes and permutations |
| Reference notes, glossary, study plans | drafted | Short descriptions, no code; glossary and plan links checked by the strict build |

No lesson is marked `reviewed` yet: that needs a human read-through.

## Problems

333 distinct practice problems across 72 lessons, each verified against two independent indexes (number, title, URL slug,
difficulty, and whether it needs LeetCode Premium). See `data/problem_checks.json`. All 75 Blind 75 and all 150
NeetCode 150 problems are included; `data/public_lists.json` records which problems are on those lists.

## Not verified here

- The first GitHub Actions run of this repository and the Pages setting (Source: GitHub Actions).

- The main site with the new navbar page (Ruby gems could not be downloaded here). It's one page copied from the
  existing paper-feed pattern.

## Next steps

1. A human read-through of each lesson, marking it `reviewed` here (nothing is marked reviewed yet).
2. After deploying: confirm the GitHub Actions run, the `/dsa/` pages and the navbar link on the live site.
3. Submitting the files in `leetcode/` to LeetCode's own judge (not possible from here).
4. Checking the new step-through traces visually in a browser after deploying.
