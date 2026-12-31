# Agent guide — IELTS Master test templates (REAL website design)

These templates ARE copies of the live site's own Reading / Listening pages (same design, same Start screen, timer, Submit, score, Detailed Report, red evidence highlight, 💡 explanations). Never restyle them. Never edit engine code. Only replace the test DATA.

## Reading  (`reading.html`, `reading-sample-2.html`)
- Place the new file in `www/reading/` as `test-NNN.html` (it is now fully self-contained (theme.css+theme.js inlined)).
- Change ONLY: (1) `const TESTS = [ {...} ]` (one test object), (2) `window.EXPLAIN_DATA = {...}` (optional, Bengali 💡), (3) the `<title>` and the id in the last line `chooseTestTime("<id>")` (must equal `TESTS[0].id`).
- Test object: `id, source, title, durationMinutes, passage[] (paragraph strings; headings/paragraph tests start paragraphs with "A. ", "B. "...), questions[], groups[]`.
- Question: `number, text, options, type, answer, ngNote, evidence`. `evidence` = a sentence copied VERBATIM from the passage (NOT GIVEN → `null`, `ngNote:true`). Reading answers use passage wording.
- Group: `start, end, title:"Questions 1–4", questionType, instructionSource:"source-pdf" (always), instruction`. `questionType` values: true_false_not_given, yes_no_not_given, multiple_choice, matching_headings, matching_information, matching_features, matching_sentence_endings, sentence_completion, summary_completion, note_completion, table_completion, flow_chart_completion, diagram_label_completion, short_answer. Question `type` values: tfng, yesno, mcq, matching_headings, matching_paragraphs, matching_features, completion … Copy the shape from an existing `www/reading/test-*.html` of the same question type.
- Options: tfng/yesno/mcq = `[{letter,text}]`; matching_headings = `[["i","heading"],...]`.
- Then register: `tools/add_single.py N "Title" "date"`, `tools/make_cards.py`, check: `python3 tools/check_reading_test.py N` (needs `cd www && python3 -m http.server 8765`).

## Listening  (`listening.html`, `listening-sample-2.html`)
- Place in `www/listening/` as `test-NNN.html` (self-contained + `tests.js` list).
- It is a 40-question, 4-part test (the real format). Edit ONLY: the 4 `part-panel` blocks (question markup), `const ANSWERS`, `const TRANSCRIPTS` (script lines with `t` = seconds in the audio), `const AUDIO_URLS` (4 files, one per part), and the title strings (`IELTS Listening · …`, `file:'listening/…'`).
- Markup patterns (copy exactly): gap fill = `<span class="q-box">N</span><input class="blank" data-q="N" …>`; MCQ = `.mcq-block` + `selectMCQ`; choose-two = `.multi-block` + `toggleMulti`; matching = `.match-block` with `.opt-chip` + `.drop-zone`. `ANSWERS` allows several accepted spellings: `3:["cafe","café"]`.
- `docs/templates/build_listening_samples.py` shows how the markup is generated.

### AUDIO RULE (important)
The agent must NOT create, synthesize or download audio and must NOT use speechSynthesis. The owner uploads the ORIGINAL MP3s into the repo (e.g. `www/listening/audio/<name>-part1.mp3` … part4). The agent only sets `AUDIO_URLS` to those paths and writes the questions/answers/script to match the recording. If the MP3 is not in the repo, stop and ask. Never invent Listening content.

## General
Never put API keys in the repo. After any change to the site shell run `python3 tools/bake.py` and bump the cache in `www/sw.js`.
