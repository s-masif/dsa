# Judge-ready solutions

One file per worked problem in the handbook (287 problems). Each file is complete: open the problem on LeetCode,
choose Python 3, paste the whole file, and submit. The link at the top of each file goes to the lesson that explains it.

These files are generated, not written by hand. `tools/make_judge_ready.py` takes the solution that the lesson shows,
adds every handbook function or class it uses and the standard-library imports it needs, and ends with the small
`class Solution` (or design class) that LeetCode calls. `tests/test_judge_ready.py` then runs every file the way LeetCode
calls it, against the examples printed in the problem statement and against a slow, plainly correct version on random
inputs, and fails if any file is out of date.

What hasn't been checked: these files have not been submitted to LeetCode's judge from here, so its hidden tests and time
limits are untested. A few notes:

- `ListNode`, `TreeNode` and `Node` are not defined in the files, because LeetCode defines them itself.
- First Bad Version (278) and Guess Number Higher or Lower (374) use the `isBadVersion` and `guess` functions that LeetCode
  provides.
- The files use Python 3.10 features (such as `X | None` in type hints and `int.bit_count`), which LeetCode's Python 3 supports.

To regenerate after changing a solution:

```
python tools/leetcode_signatures.py   # only when a new problem is added (needs the network)
python tools/make_judge_ready.py
```
