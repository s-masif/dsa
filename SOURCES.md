# Sources

All explanations are original. No text or code is copied from the sources below; they were used to check facts.

| Source | Used for | Licence |
| --- | --- | --- |
| Python documentation, "Time complexity of operations on built-in types" (https://docs.python.org/3/library/time-complexity.html) | Costs in lesson 1.2 | PSF documentation licence |
| doocs/leetcode (https://github.com/doocs/leetcode) | Independent check of LeetCode numbers, titles, URL slugs, difficulty; the examples printed in each problem statement (`data/official_examples.json`); and, read-only, its published Python solutions as a check on our approach before writing each worked solution (`tools/ref_solution.py`) | Metadata and examples; solutions read, not copied (repository licence CC BY-SA 4.0) |
| NeetCode public site data (https://github.com/neetcode-gh/leetcode) | Second check of numbers and difficulty; list membership research | Metadata only |
| LeetCode (https://leetcode.com) | Problem links | Links only |
| Measured in CPython 3.13 with `sys.getsizeof` | List growth factor of about 1.125 (lesson 2.3) | Checked by a test |
| leetcode.com problem page for 785 (via web search, 7 Dec 2026) | Exact title "Is Graph Bipartite?", where the reference index omits the question mark | Title only |
| leetcode.com problem pages for 981 and 1235 (via web search, 7 Dec 2026) | Input limits quoted in lesson 36.4 (at most 2 x 10^5 calls; up to 5 x 10^4 jobs with times up to 10^9) | Constraints only |

## Independent references used only for testing

No code from these is used in the lessons; they are what our code is compared against.

| Reference | Compared with | Licence |
| --- | --- | --- |
| NetworkX 3.7 | Every graph algorithm (BFS, components, cycles, topological order, Dijkstra, Bellman-Ford, Floyd-Warshall, MST, SCC, bridges, bipartite matching, Eulerian paths) | BSD-3-Clause |
| TheAlgorithms/Python, commit 30507bb | KMP, Rabin-Karp, Z-function, edit distance, LCS, LIS, max subarray/product, coin change, word break, 0/1 and unbounded knapsack, merge sort, quickselect, Fenwick tree, LRU cache, sieve, bit counting, missing number, N-Queens | MIT |
| Problem statements' worked examples (doocs/leetcode mirror) | 69 problems solved in the lessons, 169 examples (`data/official_examples.json`) | Examples only |

Two references were unusable at that commit: TheAlgorithms' LFU cache raises an AssertionError on valid input
(capacity 2: put 1, put 2, get 0, get 1, put 3, put 0, put 2), and its gcd file needs Python 3.14 syntax.

## Research before writing worked solutions

Before each worked LeetCode solution in `src/dsa/worked/` was written, the published Python solutions in doocs/leetcode
were read with `python tools/ref_solution.py <number>` to check the intended approach. Our code was then written
independently, in our own style and with our own variable names, and is tested against the problem's examples and a
brute force. Where our method differs from the published one (for example a two-pointer Trapping Rain Water instead of
prefix arrays, Kahn's algorithm for Find Eventual Safe States, a deque simulation for Task Scheduler, or the
(sessions, load) bitmask state for Minimum Work Sessions), the published method is mentioned in the lesson as an
alternative where it helps. No published solution text was copied into the handbook.
