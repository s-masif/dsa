# Quality checklist (per lesson)

- [ ] Uses only ideas from earlier lessons (check `CURRICULUM.md` "Needs").
- [ ] Opens with a short, unlabelled introduction: the situation, what the reader already knows, and what goes wrong
      with the obvious approach.
- [ ] Starts from a concrete problem and its brute force; names the waste.
- [ ] Every code block is included from `src/dsa/` and covered by tests, including empty input, single item,
      duplicates and a randomized comparison with a brute force.
- [ ] Every `>>>` example passes (`tests/test_docs_examples.py`).
- [ ] Complexity is derived, not just stated; extra space stated separately.
- [ ] Correctness argument (invariant or exchange argument) given in plain words.
- [ ] Covers the kinds of the technique, with a small example for each, and a "spotting it in a problem" section.
- [ ] Worked problems come from the lesson's verified list, are free (not Premium), live in `src/dsa/worked/`, and pass
      `tests/test_worked.py` (statement examples plus a brute force where one can be written).
- [ ] Before writing a worked solution, the published approach was read with `tools/ref_solution.py`.
- [ ] Practice ladder: numbers/titles/difficulty verified; summaries in our own words.
- [ ] Builds with `zensical build --strict`; visuals load and step; no broken links (render check).
- [ ] Code lines short enough to read on a phone.
- [ ] Reads in the plain, friendly voice described in `STYLE.md`, following its Simplified Technical English rules
      (short sentences, no contractions in prose, terms defined at first use, numbered steps).
- [ ] Ends with 'Follow-ups interviewers ask', answers hidden until opened.
- [ ] Problem references in prose use `[Title (number)](lesson page)` and pass `tests/test_problem_refs.py`.
- [ ] New worked problems: `python tools/leetcode_signatures.py`, then `python tools/make_judge_ready.py`, and
      `tests/test_judge_ready.py` passes.
