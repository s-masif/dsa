"""Plant small bugs one at a time and confirm the test suite notices each one. Run from the repository root."""
import subprocess, sys
from pathlib import Path
MUTANTS = [
    ("src/dsa/u21_graphs.py", "                dist[v] = d + w\n                heapq.heappush(heap, (dist[v], v))", "                dist[v] = d + 1\n                heapq.heappush(heap, (dist[v], v))"),
    ("src/dsa/u12_binary_search.py", "    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == target:\n            return mid", "    while lo < hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == target:\n            return mid"),
    ("src/dsa/u07_sliding_window.py", "        while ch in in_window:", "        if ch in in_window:"),
    ("src/dsa/u26_greedy_dp.py", "for c in range(capacity, w - 1, -1):  # downwards", "for c in range(w, capacity + 1):  # downwards"),
    ("src/dsa/u10_stacks.py", "while stack and nums[stack[-1]] < x:\n            answer[stack.pop()] = x", "while stack and nums[stack[-1]] <= x:\n            answer[stack.pop()] = x"),
    ("src/dsa/u30_extended.py", "if low[v] > disc[u]:", "if low[v] >= disc[u]:"),
    ("src/dsa/u05_hashing.py", "        if need in index_of:\n            return [index_of[need], j]\n        index_of[x] = j", "        index_of[x] = j\n        if need in index_of:\n            return [index_of[need], j]"),
    ("src/dsa/u08_prefix.py", "    seen[0] = 1  # the empty prefix", "    seen[0] = 0  # the empty prefix"),
    ("src/dsa/u30_extended.py", "            k = pi[k - 1]  # keep going: matches may overlap", "            k = 0  # keep going: matches may overlap"),
    ("src/dsa/u21_graphs.py", "        if self.size[ra] < self.size[rb]:", "        if self.size[ra] > self.size[rb]:"),
]
caught = 0
for i, (f, old, new) in enumerate(MUTANTS, 1):
    p = Path(f); orig = p.read_text()
    assert old in orig, (f, old[:40])
    p.write_text(orig.replace(old, new, 1))
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"], capture_output=True, text=True)
    finally:
        p.write_text(orig)
    ok = r.returncode != 0
    caught += ok
    print(f"{i:2}. {'caught ' if ok else 'MISSED '} {f}: {new.strip().splitlines()[0][:60]}")
print(f"{caught}/{len(MUTANTS)} planted bugs caught")
