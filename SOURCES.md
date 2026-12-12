# Sources

All explanations are original. No text or code is copied from the sources below; they were used to check facts.

| Source | Used for | Licence |
| --- | --- | --- |
| Python documentation, "Time complexity of operations on built-in types" (https://docs.python.org/3/library/time-complexity.html) | Costs in lesson 1.2 | PSF documentation licence |
| doocs/leetcode (https://github.com/doocs/leetcode) | Independent check of LeetCode numbers, titles, URL slugs, difficulty; the examples printed in each problem statement (`data/official_examples.json`); LeetCode's method and parameter names, read as text from the starter code (`data/leetcode_signatures.json`, used to generate `leetcode/`); and, read-only, its published Python solutions as a check on our approach before writing each worked solution (`tools/ref_solution.py`) | Metadata, names and examples; solutions read, not copied or run (repository licence CC BY-SA 4.0) |
| NeetCode public site data (https://github.com/neetcode-gh/leetcode, `.problemSiteData.json`) | Second check of numbers and difficulty; which problems are on the Blind 75 and NeetCode 150 lists (`data/public_lists.json`, shown as tags in the practice lists and problem index) | Metadata only |
| LeetCode (https://leetcode.com) | Problem links | Links only |
| Measured in CPython 3.13 with `sys.getsizeof` | List growth factor of about 1.125 (lesson 2.3) | Checked by a test |
| leetcode.com problem page for 785 (via web search, 7 Dec 2026) | Exact title "Is Graph Bipartite?", where the reference index omits the question mark | Title only |
| Joshua Bloch, "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research blog, 2 June 2006 (https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/), checked 12 Dec 2026 | Historical claims in lesson 12.1: the overflow bug in Java's binary search went unnoticed for about nine years; Bentley's account that most programmers he asked wrote a broken binary search | Facts only, paraphrased |
| leetcode.com problem pages for 981 and 1235 (via web search, 7 Dec 2026) | Input limits quoted in lesson 36.4 (at most 2 x 10^5 calls; up to 5 x 10^4 jobs with times up to 10^9) | Constraints only |

## Part X: memory research and template cross-checks

| Source | Used for |
| --- | --- |
| Dunlosky et al. (2013), *Psychological Science in the Public Interest* 14(1); summaries at kent.edu and pubmed.gov/26173288 | Lesson 38.1: practice testing and distributed practice rated highest; rereading and highlighting weak |
| Roediger and Karpicke (2006), *Psychological Science* 17(3), 249-255 (pubmed.ncbi.nlm.nih.gov/16507066) | Lesson 38.1: restudy better after 5 minutes, testing better after 2 days and 1 week |
| Roediger and Karpicke (2006), *Perspectives on Psychological Science* 1(3) | Lesson 38.1: evidence on growing versus equal gaps is mixed |
| Cepeda et al. (2006), *Psychological Bulletin* 132(3), 354-380 (pubmed.ncbi.nlm.nih.gov/16719566) | Lesson 38.1: spacing meta-analysis (317 experiments) |
| Rohrer and Taylor (2007), *Instructional Science*; Rohrer, Dedrick and Burgess (2014), *Psychonomic Bulletin & Review* 21(5) | Lesson 38.1: interleaved practice (72% against 38% in the 2014 study) |
| Chase and Simon (1973), *Cognitive Psychology* 4(1) | Lesson 38.1: chunking in chess experts (cited from general knowledge, not re-checked online) |
| Hifz teaching articles (Medium "How to memorise the Qur'an"; Quran Sheikh Institute revision schedule; My Tijarah daily routine) | Lesson 38.1: sabaq, sabqi and manzil, and revising before new material |
| doocs/leetcode, TheAlgorithms/Python, NetworkX 3.7 source, CPython 3.13 `bisect.py` and `heapq.py` | Lesson 38.2: at least two published implementations read (not run) per template; listed per template in `data/templates.yaml` |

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

Round 3 (10 Dec 2026) followed the same rule for the 64 new worked solutions. Where our method differs from the
published one: Copy List with Random Pointer interleaves copies instead of using a dictionary; Car Fleet compares exact
fractions instead of floats; the lazy segment tree is one class with both 'set' and 'add' tags, shared by 732, 699 and
715; Valid Square sorts the six squared distances; Max Points on a Line normalises the sign of each direction explicitly;
Reverse Integer checks for overflow before each step rather than after. Rules of thumb in lesson 37.2 (roughly 10⁷ to 10⁸
simple steps per second) are stated as approximations, not measured facts.
