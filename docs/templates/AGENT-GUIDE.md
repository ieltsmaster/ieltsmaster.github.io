# Test templates – rules for the AI agent

Files: `reading.html`, `listening.html` (templates + 1 sample each), `reading-sample-2.html`, `listening-sample-2.html` (2nd reference sample).
To make a new test: copy the template, replace ONLY the value of `const DATA=...`. Never touch the CODE part (CSS, JS, layout). Keep one self-contained HTML file < 40 KB, no external files/libraries, no `speechSynthesis`.

## DATA – common
- `title`, `minutes` (reading 20, listening 30), `groups` = list of question groups. Each question: `n` (global number), `text`, `answer` (string or array of accepted spellings), `evidence` (EXACT text copied from the passage/script, or `null` for NOT GIVEN), `explain` (short; Bengali or English).
- Answer check ignores case, punctuation and hyphens. Reading: accept only the passage wording. Listening: put both spellings/forms in the `answer` array (e.g. `["7","seven"]`, `["9.30","half past nine"]`).
- `evidence` is highlighted in red after Submit; it MUST be a verbatim substring of ONE passage paragraph (reading) or ONE script line (listening).

## Group types
- `tfng`: options are fixed (TRUE / FALSE / NOT GIVEN). Answer = one of those words.
- `mcq`: `options:[...]` (A, B, C, D by order), `answer:"B"`.
- `headings` (reading): group has `headings:[{k:"i",t:"..."}]`; question `text:"Paragraph B"`, `answer:"ii"`.
- `gap`: put `____` (4 underscores) in `text` where the input goes; `answer` = word(s) from the passage.
- `match` (listening): group has `options:[...]` (letters A.. by order) and optional `boxTitle`; `answer:"C"`.

## Reading
`passage:[{id:"A",text:"..."}]`, one passage, 13–14 questions in total (tfng + mcq + headings + gap).

## Listening
`audio:"listening.mp3"` (file name next to the HTML), `context`, `speakers` (max TWO names), `script:[{s:"Speaker",t:"line"}]` (hidden until Submit), 10 questions.

### AUDIO RULE (important)
The agent must NOT create, synthesize or download audio and must NOT use speechSynthesis. The owner uploads the ORIGINAL recording (MP3) into the repo, e.g. `audio/<test-name>.mp3`. The agent only sets `DATA.audio` to that path and writes the questions/script that match that recording. If the MP3 is not in the repo, the agent must stop and ask for it (do not publish a listening test without its audio). The page already shows a warning if the file is missing.
