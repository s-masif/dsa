# Writing style

**Since 12 Dec 2026 the handbook follows Simplified Technical English (ASD-STE100) at about 80%, in a clear but warm
voice.** Where the older rules below disagree with this section, this section wins. Technical accuracy always wins over
STE.

## Simplified Technical English rules

1. **Short sentences, one idea each.** Aim for 20 words or fewer in instructions and 25 in explanations.
2. **Active voice and simple verbs.** "The loop stops", not "the loop is stopped". "Calculate", not "compute" in prose.
3. **No contractions in prose** ("do not", "it is"). Headings and `???` question titles keep their old wording, so that
   links and anchors do not change.
4. **Define each term at first use**, in italics, and use the same word for it every time after that.
5. **Why before how.** Say what the problem with the obvious method is before the better method.
6. **Steps as numbered lists**, choices and kinds as tables, short bold run-in labels (**Cost.**, **Why it works.**,
   **The trap.**) for the parts of a worked problem. This replaces the old rule against bold labels.
7. **Cost after the code**, intuition first, then the O(...) notation.
8. **Connect to earlier lessons** by number ("the stack of lesson 10.1").
9. Keep every code include, stepper, maths block, problem link and follow-up exactly as they were.

The handbook is written like a good book: a patient author explaining one idea at a time, in plain words, in
paragraphs that follow on from each other. It should never read like a form, a slide deck or a list of notes.

## Voice

1. **Write in paragraphs.** A paragraph carries one thought and leads into the next. Use a list only when the reader
   will genuinely scan or compare (the kinds of a technique, a table of costs), never to chop up an explanation.
2. **Talk to the reader.** "You" for the reader, "we" when working through something together.
3. **Everyday words, short sentences, but not clipped ones.** "use", not "utilise"; "so", not "therefore". Vary the
   length of sentences so the text breathes.
4. **Example first, rule second.** Show the numbers on paper, then name the pattern.
5. **Say why.** Every step in an explanation has a reason in the sentence next to it.
6. **Name the difficulty.** "This looks wrong at first", "this is the step most people get stuck on".
7. **Explain each technical word the first time** (invariant, amortized, O(n)) and link back to that lesson later.

## Avoid (these make text sound machine-written)

- Bold labels in front of sentences ("**Key idea:**", "**Note:**", "**Start:**"), and bold scattered through a paragraph.
- Headings that read like a form ("You already know", "After this lesson you'll be able to").
- Openers and fillers: "Let's dive in", "It is important to note", "In this section we will", "Here's the thing".
- Colons used as drumrolls ("The answer: ..."), and lists of exactly three adjectives.
- Repeating the same sentence shape paragraph after paragraph.

## Shape of a lesson

1. Meta line: `*Core · about N minutes · builds on ...*`
2. An opening of two or three paragraphs, with no heading: a concrete situation, what you already know that helps,
   and what goes wrong with the obvious approach.
3. **The idea**, told with a small example worked by hand.
4. **Kinds** of the technique: the families or variants a reader will meet, each with its own small example. This is
   the map of the topic.
5. The tested code, then **why it works** (the invariant or the argument) and **what it costs**.
6. **Spotting it in a problem**: the wording and constraints that point to this topic, and the look-alikes that don't.
7. **Worked problems**: two or three LeetCode problems from this lesson's list, each solved in full: what it asks in
   our own words, the first idea and where it breaks, the idea that works, the code, its cost, and the edge cases.
8. **Mistakes people make**, **Practice** (generated list) and **Check yourself** (questions with hidden answers).
9. **Follow-ups interviewers ask**: two or three likely next questions, with short answers hidden until opened.

## Rules that never bend

- Every line of code shown comes from `src/` through `--8<--` and is tested. Worked LeetCode solutions live in
  `src/dsa/worked/` and are checked against the problem's own examples and, where possible, a brute force.
- Problem numbers come only from `data/problems.yaml`, which is verified against two independent sources. In prose, link a
  problem as `[Title (number)](../lesson-page.md)`; `tests/test_problem_refs.py` checks every such link.
- Before writing a solution, read an established one (`python tools/ref_solution.py <id>`), then write our own and
  note the check in SOURCES.md. Never copy.
