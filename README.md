# Russian grammar drills

Mobile-friendly static site for Russian grammar and vocabulary practice, with Lessons and Numbers tabs. Lessons 1–9, Review 1, and the который, -то/-нибудь, negative-pronoun (ни-), and verbs-of-motion lessons are ready; the rest of the course is on the roadmap. Numbers has its own lesson, drills (including listening), and a counting vocabulary theme. Phrase practice is on [islands.html](https://tancred99.github.io/islands.html): 197 ready-made phrases with shadowing, spaced-repetition recall, and speak-to-check. It is published at the root of <https://tancred99.github.io>.

`index.html` is the app. The Today panel at the top tracks Language Islands, vocabulary review, and a grammar drill. Vocabulary flashcards use spaced repetition (Again, Hard, Good, Easy). Served over HTTP, it loads `lessons.json`, `exercises.json`, and `vocab.json` from the same directory. Opened as a local file, it uses the copy of that data built into the page. Signing in (Firebase project `russian-drills`) saves lesson progress, drill scores, My words, and Language Islands progress to the account; without an account they stay in the browser.

## Rebuild `index.html`

After editing the JSON, rebuild the page from the repo root:

```bash
python3 build.py
```

Grammar items live in `exercises.json`. `build.py` regenerates `vocab.json` from `src/vocab_source.txt` and `lessons.json` from `src/lessons_src.py`, then inlines those JSON files plus `src/stress.json`, `src/speech.js`, `src/engine.js`, `src/numbers.js` (with `src/numbers_data.json`), `src/app.js`, `src/firebase-config.js`, and `src/cloud.js` into `template.html` and writes `index.html`. The same command also writes `islands.html` from `islands_template.html`, `src/islands_data.py`, and `src/islands.js`. Put lasting starter-vocabulary edits in `src/vocab_source.txt` and lasting lesson edits in `src/lessons_src.py` so the rebuild keeps them.
