# DSA Handbook

A gradual, Python-first course in data structures and algorithms, published at https://s-masif.github.io/dsa/.

## Publishing

This repository must be named **`dsa`**: GitHub serves a project repository of user `s-masif` at
`https://s-masif.github.io/<repository name>/`, the same way the paper feed is served at `/paper-feed/`.

1. Create the repository `s-masif/dsa` and push these files to its `main` branch.
2. In the repository: Settings → Pages → Build and deployment → Source: **GitHub Actions**.
3. Every push to `main` runs `.github/workflows/deploy.yml`: tests, checks, builds, and publishes.

If you choose another name, change `site_url` in `zensical.toml` to match.

## Work on it locally

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
bash tools/fetch_references.sh       # independent implementations used by the tests
python -m pytest -q                 # all algorithm code + every >>> example in the lessons
python tools/problems.py check      # problem data matches its recorded verification
python tools/problems.py generate   # practice lists + problem index -> generated/
python tools/gen_traces.py          # step-through visuals -> docs/traces/
python -m zensical serve            # preview at http://localhost:8000
```

Planted-bug check (slow, optional): `python tools/mutation_check.py`.

Worked solutions: `src/dsa/worked/lUU_L.py` holds the LeetCode problems solved in lesson UU.L, each registered with
`@lc(...)` (or `lc(...)(fn)`). After adding one, run `python tools/official_examples.py` (needs network) to store the
problem statement's examples, then `python -m pytest tests/test_worked.py`. Read an established solution first with
`python tools/ref_solution.py <number>`. Then refresh the judge-ready folder: `python tools/leetcode_signatures.py`
(needs network) and `python tools/make_judge_ready.py`.

Adding problems: edit `data/problems.yaml`, then `bash tools/fetch_index.sh && python tools/problems.py verify`
(needs network) and commit `data/problem_checks.json` and `data/public_lists.json`.

## Layout

| Path | What it holds |
| --- | --- |
| `docs/` | Lessons (Markdown). Code is included from `src/` with `--8<--` markers, never pasted. |
| `src/dsa/` | Tested Python for every lesson, plus `TRACES` used by the step-through visuals |
| `src/dsa/worked/` | The LeetCode problems solved in full in each lesson, registered for `tests/test_worked.py` |
| `tests/` | pytest suite, including a runner for every `>>>` example in `docs/` |
| `data/problems.yaml` | Practice problems: number, title, difficulty, ladder step, our own summary |
| `data/public_lists.json` | Which problems are on the Blind 75 and NeetCode 150 lists (from NeetCode's public data) |
| `leetcode/` | Generated, self-contained files for every worked problem, ready to paste into LeetCode |
| `tools/` | Problem verification, list generation, trace generation, statement examples, reading reference solutions |
| `CURRICULUM.md` | The learning order (source of truth) |

Fallback: if Zensical causes trouble, `pip install mkdocs-material` and convert `zensical.toml` to `mkdocs.yml`
(same keys); the content needs no change.
