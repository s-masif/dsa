# Project plan

Decisions (7 Dec 2026, by the site owner):

1. Source lives in its own repository, `s-masif/dsa`, published by GitHub Pages at `/dsa/` (changed on 7 Dec 2026
   from a folder inside the site repo, following the paper-feed setup). The site repo keeps only a navbar link.
2. Zensical is the generator; Material for MkDocs is the fallback.
3. Plain black-and-white documentation look; no custom design.
6. Plain, everyday language (see `STYLE.md`).
7. A printable cheat sheet (`docs/reference/cheat-sheet.md`).
4. Three tiers (Core, Extended, Reference). The priority is a gentle, gradual learning order.
5. Each practice problem gets a short summary in our own words; statements are never copied.

Order of work: lessons are written strictly in `CURRICULUM.md` order, each one tested before the next starts.
Every Part ends with a mixed review page. The interview layer (Part VIII) comes after Part VI.

## Decision, 8 Dec 2026: deeper lessons in a book voice

The user asked for more depth (the full picture of each topic, its categories, and how it connects to LeetCode
problems) and for language that reads like a book rather than a form. Every lesson was rewritten accordingly, and each
lesson with a practice list now solves several of its problems in full. Worked solutions are tested against the
statements' examples and brute forces (`tests/test_worked.py`). Delivered as one update rather than part by part, at
the user's request.

## Decision, 12 Dec 2026: Part X, Remember it

The user wants to master DSA the way a hafiz memorises the Qur'an, and asked for templates to recite and a revision
tracker, each template checked against two or three open-source implementations, plus every useful memory technique.
Added Part X (38.1 to 38.3). The tracker lives in the site (no account, no server), because the user moves between a
laptop and an office PC: export and merge handle that. Templates are reused from tested lesson code, not rewritten.

## Decision, 12 Dec 2026: Simplified Technical English

The user asked for the whole handbook to be rewritten with about 80% adherence to ASD-STE100: simple vocabulary, short
sentences, one idea at a time, terms defined at first use, why before how, and all technical content kept. After a
sample (lesson 7.2 before and after), the user chose the "clear but warm" voice and asked for the current text to be
replaced. Errors found in the original were corrected and reported separately. Delivered as one update.

## Decision, 10 Dec 2026: from beginner to mastery

The user asked to make the handbook more complete, more in-depth, clearer for beginners and stronger for FAANG-level
interviews, with special attention to recognising patterns and matching new problems to familiar ones. Chosen scope
(all four options): missing topics, judge-ready solutions, a mastery layer, and a beginner on-ramp, plus Blind 75 /
NeetCode 150 tags. Delivered in one update. Part IX (Recognising patterns) comes after the interview layer in the
navigation, but the home page and lesson 0.2 recommend reading it after Part II and again at the end.
