# Quality checklist (per lesson)

- [ ] Uses only ideas from earlier lessons (check `CURRICULUM.md` "Needs").
- [ ] Opens with "You already know" and "By the end of this lesson you can".
- [ ] Starts from a concrete problem and its brute force; names the waste.
- [ ] Every code block is included from `src/dsa/` and covered by tests, including empty input, single item,
      duplicates and a randomized comparison with a brute force.
- [ ] Every `>>>` example passes (`tests/test_docs_examples.py`).
- [ ] Complexity is derived, not just stated; extra space stated separately.
- [ ] Correctness argument (invariant or exchange argument) given in plain words.
- [ ] Practice ladder: numbers/titles/difficulty verified; summaries in our own words.
- [ ] Builds with `zensical build --strict`; visuals load and step; no broken links (render check).
- [ ] Code lines short enough to read on a phone.
- [ ] Reads in the plain, friendly voice described in `STYLE.md`.
