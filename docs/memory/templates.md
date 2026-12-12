# 38.2 Templates to recite

*Remember it · 10 minutes a day · builds on [38.1](how-to-remember.md)*

Most interview solutions are built from a small set of code shapes: a binary search, a window that grows and shrinks, a BFS, a Union-Find, a DP table. When
these shapes come out of your fingers without thought, your attention is free for the part of the problem that is new.

This page lists 32 of them:

- **28 core templates.** Recite these in rotation until each one takes under five minutes, without errors.
- **4 advanced templates.** Start these when the core set is solid.

## How to use this page

1. Read the template's name and its **memory cue**.
2. In your own editor, write the template from memory. Use a timer.
3. Open **Reveal the template**, and compare line by line. Look hardest at the line named in **The trap**.
4. In the [revision tracker](revision.md), mark the template "Solved from memory" or "Needed help". The tracker then decides when you see it again.

Do two templates a day, as step 3 of the daily session in lesson 38.1. After about three weeks, you will have recited every core template several times.

## How these templates were checked

Every template is the same tested code that its lesson uses. In addition:

- **At least two published implementations were read for each one** (not run): mostly from doocs/leetcode, TheAlgorithms/Python, NetworkX and the
  Python standard library. Each template lists them, with any difference.
- **Each template's behaviour is compared with an independent reference** in `tests/test_templates.py`: Python's `bisect`, `heapq`, `itertools` and
  `OrderedDict`, NetworkX, or a brute force, on random inputs.
- **Two of the traps are shown to be real bugs** by a test: the exact binary search with `while lo < hi`, and prefix sums that store before counting.

--8<-- "templates-list.md"

<div class="done-box" data-lesson="38.2"></div>
