# HANDOFF — read this first in a new chat

Project: IELTS Master (static vanilla JS app in `www/`, repo ieltsmaster/ieltsmaster.github.io, site https://ieltsmaster.github.io/, APK via .github/workflows/build-apk.yml). More history: `docs/PROGRESS.md`.

## Rules from the user (Bangla speaker, not technical)
- Reply in SIMPLE, SHORT Bengali. End every work reply with a list of what the user must do.
- Commit + push after every piece (`git -c push.negotiate=true push -q`; if rejected `git pull --rebase -q`). Bump `www/sw.js` cache (`im-vNN`, now im-v59) every release.
- Free solutions only. No API keys/secrets in chat or GitHub. Do exactly what is asked. Don't break existing features/design. No mistakes.
- Never tell user to "Re-run" a failed deploy; push a new commit.
- Commit messages end with: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: <session url>`.
- Run `python3 tools/build_www.py` if `www/index.html` head changes. Local test: `cd www && python3 -m http.server 8765`; test with Playwright (mobile 390 and desktop 1366).

## Done recently
- Mock tests 3-10 Listening, standalone Listening module (10 tests, admin lock/unlock/hide/prime).
- Referral with promo codes (`refCodes` collection, `?ref=CODE`, rules in `firestore.rules`; user must publish rules).
- Vocabulary split into Day sets of 50.
- Speaking (practice + mock): new light UI in `www/data/speaking.html` (examiner photo `www/img/examiner-f-sq.jpg` / `-wide.jpg`, "Examiner asks" card, "You (Live)" camera only in mock, pre-check card in 15-min break in `www/mock.js`). Examiner is a STATIC photo now (user rejected animation/cartoon). Male voice -> female voice forced because no male photo.

## Referral/Google fixes (Dec 14)
- Link is now `?ref=<uid>&code=<CODE>` (works even if `refCodes` rules not published). `enter()` in auth.js keeps `im_ref_pending` when a different user logged in before. Google sign-in: in-app-browser detection (Messenger/FB etc), redirect fallback, clearer errors. Not testable offline; user must verify on real phones.

## Content permissions (Dec 14)
- config/app arrays: `hidden`, `primeOnly`, NEW `adminOnly`. `IMGate.locked/deny` in extras.js (adminOnly = only `IMSync.viewer()`). Admin tab 'Content' → '🛡️ কন্টেন্ট পারমিশন' (permAdmin/lsAdmin/cKeys/cTests in admin.js). Learn Speaking gating keys: `ls:p1`,`ls:p2`,`ls:p3`,`ls:ft`, `ls:p1:t<n>`, `ls:p2:<cat>`, `ls:p2:c<id>`, `ls:p3:c<id>`, `ls:ft:<n>`; enforced inside `www/data/hub.html` via parent.IMGate.

## Open / ideas
- Male examiner photo (user may send); then enable `mkMale` path (`examiner-m-sq.jpg`, `-wide.jpg`).
- Mock audio `www/audio/Test 4.mp3` ... `Test 10.mp3` (user uploads).
- Verify referral on two real accounts after rules are published.

## User must do (repeat at end of replies)
Publish `firestore.rules`; rebuild APK; upload mock audio; refresh site twice after Actions are green.

## Admin permission request flow
- adminOnly item: non-admin sees lock -> "Get Admin Permission" -> Help box prefilled, ticket has `perm` key.
- Admin Inbox: "✅ পারমিশন দিন" / "❌ বাতিল" writes `users/{uid}.perms` (arrayUnion/Remove). `IMUser.perms` unlocks. firestore.rules protects `perms` (republish rules).

## Reading report / My Results redesign (Dec 14)
- Reading result UI = `www/reading/theme.js` buildResult + `theme.css` "result report v2" (bump `theme.css?v=` / `theme.js?v=` in all 105 reading html via sed when changed).
- Evidence highlight `.ans-hl` now light red (#fecaca) in all reading html; badge red. Explanation button 💡 -> 📖.
- My Results: `rHistory()` in app.js; CSS "My Results v2" lives in both www/index.html and tools/build_www.py.

## Mock: per-user unlock + admin permission (Dec 15)
- Admin > Mock tab: per-mock "Admin পারমিশন ON/OFF" (adds `mock:n` to `adminOnly`); non-admin sees 🔒 "Get admin permission" -> permAsk. `users/{uid}/mockbuy/{n}` (written via email search "ইমেইল দিয়ে একটা মক আনলক / বাতিল", `via:'admin'`) or `users.perms` containing `mock:n` unlocks.

## Admin panel reorganised (Dec 15) — 3 separate places
- ⭐ Premium tab -> sub-tab "🔒 কোন কন্টেন্ট Premium" (PM='prime', one toggle per item); 🛡️ Admin পারমিশন tab (PM='admin' + per-user perms by email); 🎓 Mock Test tab (mockAdmin). 📚 কনটেন্ট tab = Hide/Show only (PM='hide').
- `cKeys` is mode-driven (global `PM`); `cTests` just builds groups for it. Prime and Admin are mutually exclusive per item.

## Mock 11–15 (added Dec 2026)
- Reading: `www/reading/full-test-12..16.html` (mock-only, NOT in full.js), built by `tools/build_mock_reading.py` from singles (PLAN dict inside) using full-test-11 engine; per-part `passageBold` supported.
- `www/mock/mocks.js`: mocks 11–15 have `lis:null` (Listening shows "coming soon" until a `lis` path is set), `MOCK_W1` 11–15 are placeholders (q text + empty img) — replace with the real Task 1 question/image; Task 2 = D_wr n 15,41,82,27,63; cue cards 8,36,26,69,61.
- Fixed Part 1 topics per cue card: `MOCKP1` in `www/data/speaking.html` (older mocks 1–10 still random Part 1).
- Default paid list (`mockPaid`) now 2–15 in mock.js/admin.js.
- Reading DnD summaries + submit-freeze fix live in `www/reading/theme.js` (v20) / `theme.css` (v18).

## Mock 11-15 in sections (Dec 17)
- Listening section lists tests 1-15 (`www/listening/test-11..15.html`, built with `STANDALONE=1 python3 tools/make_listening_n.py N cfg raw`; test-11 derived from mock page); unlock = finish Mock N.
- Writing home has "Mock Test Writing" card (`rMockWriting` in app.js): Mock N Task 1 (MOCK_W1) + Task 2 (D_wr) in one editor, unlocked after Mock N done.
- Audio: only Test 1-3 mp3 are in the repo; Test 4-15 still missing.

## Dec 18 status (saved before limit)
- Reading PDFs still to build (10): Herbal Medicines 96, Rebranding Art Museums 97, Urban Regeneration 99, Tasmanian Tiger 100, Good-Enough Mother 101, Roller Coaster 102, African Coins 103, Elephant Communication 104, Boring Buildings 105, How Plants Talk 106 (use tools/build_reading_test.js + tools/new_tests/mk_*.py; agents were launched but died from the usage limit; nothing was built). User said: do these LATER.
- Mock 11 listening replaced with the real Test 11 PDF (Holiday Apartments, Guitar-Making, Foot Injuries, Otago gold) on Dec 18; tools/mock_cfg/cfg11.py.
- Speaking to do: Part 2 flow: cue card -> auto 1-min prep timer -> examiner says "start speaking" -> 2-min timer; no auto-submit before 2 min unless user clicks Finish; bug seen: speaking test showed 'finished' by itself after cue card (Mock 11). Part 3: each question 40 s timer, auto-submit at 40 s, Finish -> next question plays.

## Dec 18 pm: transcript sync work (in progress)
- Task: listening review transcript highlight lags audio; click-to-play offset; Test 1 has no sync system (TRANSCRIPTS there is plain backtick text per part, no data-start/playFromLine/syncTranscriptHighlight).
- Tool `tools/align_transcripts.py N...` re-times TRANSCRIPTS `t` values from real audio (VAD, windows between silences >=6s, snap to speech onsets). Uses threshold max(40dB, p95-30). Chunk<->window matching by transcript pause lines (look at questions / check your answers) being worked on. Run for N with audio present (1-12 now; 13-15 when uploaded).
- After this: Google Drive check (folders "Recent Exam Passage" and "Recent Passage 2") -> list reading passages not yet on the site; user will provide PDFs. Then build the remaining reading PDFs.

## Dec 18 — Listening transcript sync
- `tools/align_transcripts.py N` re-times transcript lines of Test N (tests 2–12; test 8 kept old times: window count mismatch; 13–15 need audio). Sanity check words/voiced-sec 2–6.
- `tools/timed_test1.py <file>` converted Test 1 (standalone+mock) to timed `{t,html}` lines; Test 1 now has click-to-play + active line.
- All listening pages: highlight look-ahead 0.25 s + 120 ms interval sync. sw cache im-v85.

## Dec 19 — Remaining_Reading_Passages.zip
- PDFs saved in `tools/new_pdfs/` (10 pending to build now: 96 Herbal,97 Rebranding,99 Urban,100 Tasmanian,101 Good-Enough,102 Roller Coaster,103 African Coins,104 Elephant,105 Boring Buildings,106 How Plants Talk) and `tools/new_pdfs/_new/` (19 NEW passages not yet on site, to build later after the 10): Agatha Christie, Can Hurricanes be Moderated or Diverted, Children's literature, Dark Chocolate, How Sleep Helps Us Learn, MALARIA, Mystery Drawing, Olive oil, Pollution! In the, Reclaiming the future of Aral Sea, Shadow Puppet Theatre, Should we stop eating meat, The art of deception, The origin and development of applause, Traditional Maori Fishing Hooks, Verbal and non-verbal messages, Voynich Manuscript, What Makes a Musical Expert, Who wrote Shakespeare's plays. (Earlier attachments also had Dark Chocolate/How Sleep/Voynich/Shakespeare PDFs.)
- Dec 19: reading tests 96,97,99–106 built & pushed (single.js entries, sw im-v89). Dates are placeholders (Dec 2026) — user may correct. Diagram questions (102 Q1–4, 104 Q28–31) are text-only (no image). Next: build the 19 `_new` PDFs as tests 107+.
- Dec 20: Reading Single tab now has search + Passage filter + Question-type filter (app.js tbar()/wireFilters(); data `www/reading/data/single-meta.js` generated by `node tools/make_single_meta.js` from each test file — rerun after adding tests; add_single.py does it). Tests 107–118 built (new PDFs). Remaining new PDFs unbuilt: Voynich Manuscript, The art of deception, The origin and development of applause, Traditional Maori Fishing Hooks, Verbal and non-verbal messages, What Makes a Musical Expert, Who wrote Shakespeare's plays (7).
- Dec 20: **Agent tab** (7th bottom tab) = `www/agent.js` (chat, voice in via SpeechRecognition or recorded audio→Gemini, optional spoken replies, image upload; uses IMApp.gem; site knowledge built from SINGLE_TESTS/SINGLE_META). Admin: feature key `f:agent` (hide/lock). **AI reliability**: `worker/gemini-proxy.js` now rotates multiple Gemini keys (GEMINI_API_KEY, _2.._8, GEMINI_API_KEYS) + alt models + Groq/OpenRouter/Cerebras — user must paste new worker code & add extra keys in Cloudflare. Client gem() auto-retries; speaking api() retries other models.
- Dec 20 pm: Listening transcripts of tests 3–15 (standalone+mock) split into parts 1–4 (`tools/split_parts.py`; was all in key "1"). Audio: preload=auto; sw.js no longer intercepts audio/Range requests (was slowing seeks). Reading test 119 (user-built Verbal & Non-verbal) added via builder.

## Dec 20 night – Agent UI redesign (video reference)
- `www/agent.js` rewritten to match reference: hamburger drawer (history, search, New chat, footer gear+Chat), pen = New chat, action bar (Copy/Like/Dislike/Share + Speaker), auto-grow textarea (Enter = newline, only blue button sends), +/mic/send.
- Top logo/notification bar (`#gtop`, `#gsi`) hidden on Agent page ONLY on mobile (<900px) via `body.onagent` class (set in `show()` in app.js). Desktop unchanged.
- Agent voice: mic now records audio and Gemini transcribes (Bengali→Bengali script, English→English) into the text box; NO auto-send (only blue arrow sends). Bold limited (prompt rule + boldCap() unbolds long/extra bold).
- Agent mic UI now like Claude app: X cancel, waveform, stop, arrow (arrow = stop+transcribe into box, never sends).
- Reading tests 120-125 (Voynich, Art of deception, Applause, Maori hooks, Musical expert, Shakespeare) built, checked PASS, added to single.js. All 25 unbuilt PDFs now done.

## Dec 21 – Listening tests 16–20 (PDFs "September 2026 Test 16–20")
- Spec-based builder: `tools/build_listening_spec.py spec.json N` → `www/listening/test-NN.html`; specs in `tools/listening_specs/` (+ `_TEMPLATE.json`), checker `tools/check_listening_test.py N` (40/40). Doc: `docs/LISTENING-TEMPLATE.md`.
- Tests 16–20 built, answer keys verified against PDF keys, PASS. Audio NOT uploaded yet (`www/audio/Test 16..20.mp3` needed). Transcript times are rough until audio exists → run `tools/align_transcripts.py`.
- app.js Listening list now 1..20; tests 16–20 show "Locked for now" (no mock yet); admin lisAdmin + g_lis lists 1..20 (open/prime/hide).

## Dec 21 pm – user-made Listening tests 21–26 + answer-box fix
- User's own HTML (other engine) saved in `tools/new_pdfs/user_html/test-21..26.html` → converted with `tools/convert_user_listening.py` (→ spec `tools/listening_specs/test-N.json` + transcript) → `tools/auto_evidence.py N` → `tools/build_listening_spec.py`. Titles: 21=Sep 2026 Test 6, 22=Sep Test 7, 23=Aug Test 1, 24=Aug Test 2, 25=Aug Test 3, 26=Aug Test 5. All PASS 40/40. Locked like 16–20 (app.js list 1..26, admin lists 1..26).
- Images still PLACEHOLDERS (user will send): 21 greensville-map, 23 aug2026-test1-plan, 26 aug2026-test5-map + courtroom → files `tools/listening_specs/test-N-<name>.png`; replace file then rerun builder.
- `tools/patch_blank_css.py` (idempotent) made all answer boxes 76px fixed width and text after blank stays on same line (listening/ + mock/listening/).
- Audio uploaded by user: Test 13–16, 18–20 (Test 17 MISSING; 21–26 none). Transcript time-align for 13–16,18–20 still to run (`tools/align_transcripts.py`).
- Specs 16–20 title fixed (no "IELTS IELTS" duplication).
- Transcripts time-aligned with real audio for tests 13–16,18–20 (align_transcripts.py; Test 19 shift large—unverified by ear).
- Listening images placed: 21 greensville map (George Avenue), 23 plan A–J, 26 map (car parks) + courtroom.
- Map/diagram/letter questions now exam-style grid table (rows=questions, columns=letters, radio circles) via tools/patch_grid.py (idempotent; hidden original buttons keep scoring). Applied to listening/ + mock/listening/ incl. template test-10.
- Desktop (>=900px) Listening pages: full width, bigger text/options via tools/patch_desktop.py (idempotent).

## RULE (user got angry twice): Listening transcript MUST be split per part
- `TRANSCRIPTS` must have keys "1".."4", each part's lines in its own key (Detailed Report shows Part 1/2/3/4 separately). `tools/make_listening_n.py` now splits automatically at "Part N –" header lines and asserts 4 headers; `tools/check_listening_test.py` FAILS if not 4 parts. Tests 16–26 rebuilt + re-aligned (16,18,19,20). Never ship a listening test without running the checker.
- align_transcripts.py v2 (syllable-rate DP on pause onsets) re-run on tests 1-16,18-20 (tests 1,2,8,9 keep older times: no window match). No offline speech-recognition available, so exact (100%) sync can't be guaranteed or verified without listening; user reports off lines → fix by hand.
- Listening sizes (like Reading): answer blank 7.5em x 1.9em (≈135x34px at 18px text), number badge white with black border + "." (min 1.75em x 1.55em, bold), text 18px mobile / clamp(19px,1.35vw,28px) on desktop; all em-based so they scale. Set in tools/patch_blank_css.py + patch_desktop.py (re-run after rebuilding tests).
- tools/patch_qgroup.py: badge+box stay together (.qgrp), blue glow on focus, answered nav buttons green, review nav/boxes green/red. Re-run after rebuilding tests (with patch_blank_css, patch_grid, patch_desktop).

## Dec 22 – Listening Test 27 + text/badge fix
- Test 27 (July 2026 Test 1, from user HTML) built via convert_user_listening.py (now handles multi-block + grid rows with q-box). Locked, in Admin (lists 1..27). Campsite map image is a PLACEHOLDER (`tools/listening_specs/test-27-jul2026-test1-campsite.png`) – replace with real map and rebuild + re-run all patch_*.py. No audio yet (Test 27.mp3).
- `tools/patch_bold.py` (BOLDFIX): all 4 parts – bigger darker text, true black bold, uniform rounded-square number badge (MCQ/grid/matching too). Re-run after rebuilding any test.
- `tools/patch_layout.py` (LAYOUTFIX): two-answer MCQ = badges row on top + full-width text (`.mq-t`; helper `multi()` emits it); drag&drop matching with more questions than options lets every option be reused. Re-run after rebuilding any test. Test 16 Q11-14 is now a matching block.
- RULE: when user reports a design problem, fix it in ALL tests (patch scripts do this), not only the one named.

## Dec 22 – Listening cards, nav, Agent
- Listening list = card grid (like Reading) with 2 tabs: "Mock Tests 15" (tests 1-15) and "New Tests 12" (16-27, `ltab` in app.js). Dates on cards = month from test title (LDATE in app.js) – exact exam DAYS are not in the sources; edit LDATE if user gives them.
- Bottom nav: Agent before Settings (Settings far right). Done in tools/build_www.py + ORDER in app.js.
- Agent welcome card redesigned + site-specific common-question chips + more site knowledge (agent.js siteKnowledge).
- Writing feedback (app.js ~341/405 prompts + fbHTML): AI lists EVERY mistake (short spans, up to 40); fbHTML marks ALL occurrences in red (merged, whole-word). Model answer = the user's OWN essay improved (same ideas), band 7.0 if overall<=5.5, 7.5 if 6.0, 8.0 if >=6.5 (never <7); heading shows model_band.
- Cards: tools/make_listening_cards.py -> www/listening/cards/test-NN.jpg; tools/make_cards.py now skips existing and has scenes for reading 96-125 (all 125 single cards exist). New reading test -> add reg(...) line + run make_cards.py.

## Dec 22 – "IELTS Recent Actual Tests Academic" (3rd Listening collection)
- Listening home = 3 cards (Recent Exam 16-27 / Mock 1-15 / Actual). Actual tests = files `www/listening/test-101.html`, `test-102.html` (keys lis:101/102, admin lists include them, locked by default).
- Built from PDFs (tools/new_pdfs/actual/a5.pdf,a6.pdf) via specs `tools/listening_specs/test-101.json`,`test-102.json` (+ transcripts, schedule image). Names: "IELTS Recent Actual Test 6 Academic Listening Test 5/6".
- ONE AUDIO FILE PER PART: `www/audio/recent_actual_test_6_academic_listening_test_5_1.mp3 … _4.mp3` (and `..._test_6_1..4`). Done by `tools/patch_perpart.py N PREFIX` (run after rebuilding the spec, AFTER the other patch_*.py). Exam mode plays parts 1→4 automatically.
- "Choose THREE" (3-answer groups, Q33-35 / Q18-20) supported: multi block data-cap, scoring generalized in make_listening_n.py (only when a group spans >2).
- Transcript highlight times for these two are NOT aligned yet (no audio). Needs a per-part version of tools/align_transcripts.py once audio exists.
- New test pipeline for more Actual tests: add spec test-103.json…, build with build_listening_spec.py N, run patch_*.py, patch_perpart.py, add N to NS=[101,102] in app.js (rListening) and admin.js lists, card image in make_listening_cards.py.

## Dec 23 – Audio script look + evidence + alignment
- `tools/patch_script.py` (SCRIPTFIX): Detailed Report script = paragraphs with INLINE sentences; playing sentence highlighted; click sentence plays from it; evidence = light-green answer sentence, word answers: key word darker+bold+underline, green Q pill; no side bar. Re-run after rebuilding any test (order: blank_css, grid, desktop, qgroup, bold, layout, script; then patch_perpart for 101/102).
- Tests 21-27: `tools/fix_user_evidence.py N` rewrites clean transcript (no escaped HTML, 4 parts) + evidence from the user's own HTML marks; then build_listening_spec N.
- `tools/align_voiced.py N`: anchors long silences (check time) to cue lines + voiced-time mapping. Agrees with the older aligner within ~1-2 s median on tests 2,9,16,19,21 -> used for 1,2,8,17,22-27. Not verifiable by ear here.
- All 27 audio files exist (Test 1..27.mp3).

## PAUSED (user asked, remind him!): Audio-script sync
- (1) The green left bar in Detailed Report script still shows on the user's phone (cached old version? verify after refresh; patch_script.py removes it). (2) Highlight drifts: transcript lacks the narrator/instruction speech ("look at the questions…", "you now have one minute…", "now listen") that the audio really contains, but the aligner/highlight treats time as if it were missing -> add those narrator lines to every transcript (or model silent gaps) then re-align. User will give the go-ahead later.
- Listening home cards: no images, progress bar (completed/total) per collection; card names: Recent Exam Listening / Mock Test Listening / IELTS Recent Actual Tests Academic.

## Dec 23: Listening cards
- Mock Test Listening = tests 1-27; Recent Exam Listening card empty (user will upload real recent-exam tests). sw cache im-v138.
- PAUSED: audio-script narrator-line sync + green bar check. Remind user.
- Listening home cards redesigned (white/blue, Open button only, headphone logo). sw im-v139
- Dec 23: 110 Active Listening tests (user zip) in www/listening/active/test-001..110.html (audio via remote URLs inside files, untouched). Keys lis:201..310; names table ACT in app.js; admin list added. Home card 'Active Listening Test' (old Recent Exam). sw im-v140. Verified: 110 load, no dup, 40 answers each. Locked by default; open via Admin.
- Dec 23: Reading/Writing/Listening collection cards (catCards), no chips inside lists, back returns to cards; 'Practice Listening Test' (110); footer 'new tests regularly'; Agent chats saved to Firestore agentchats + admin AI tab viewer (needs firestore.rules publish). sw im-v141
- Dec 23: NEW DESIGN stage 1: www/landing.js (generated by tools/make_landing.py from tools/design/new-design-demo.html) = Website page for logged-out visitors (hidden when signed in / native app / seen this session). Next: stage 2 restyle app (orange theme, illustrated skill cards, tinted per-skill colors). sw im-v142

## Dec 25 — Reading 126-140 + design base
- Reading single tests 126-140 added from AI-made files (test-01,02,04-07,41-49 of the user). Converted by `tools/import_reading.py SRC N` (strips inline template theme, links shared theme.css v18 / theme.js v20), all PASS in `tools/check_reading_test.py`; added to `single.js`, `single-meta.js` (node tools/make_single_meta.js), cards via `tools/make_cards.py`.
- NOTE: `templates/reading/READING_TEMPLATE.html` still embeds the old v14 inline theme; `import_reading.py` is the bridge. Rebuild the template from a current test before giving it out again.
- Base theme in `tools/build_www.py` is now orange (blue vars replaced at build); static shell no longer shows old blue/History/Agent.
- Dec 25: new logo (orange M) replaces old in www/icons (icon-192/512/1024, logo-mark, logo-full, login-logo, logo.svg) and IMArt.logo in art.js; manifest theme orange. APK icon comes from icons/icon-1024.png.
- Dec 26: admin permission: live perms listener (extras.js users/{uid} snapshot -> imperms event, 'Access granted' notice), generic labelOf, ticket status granted/rejected with revoke. Card email: admin Inbox tab -> '🎴 কার্ড ইমেইল' (admin.js cardMail, CARDS presets, EmailJS same template as mock result: to_email/subject/message_html; images from /icons/logo-mark.png and /icons/duck-card.png).
- Dec 26: deep link ?go=mock|tests|learn|results|progress (head script stores im_go, extras.js opens it after login). Card emails use ?go=mock.
- Dec 26: card email also has manual Gmail flow (copy card HTML to clipboard + Gmail compose link with BCC list).
- Card email: single 'চালিয়ে যান' button auto-copies card + opens Gmail with BCC (40/batch) + subject. sw im-v159.

- Reading 141-151 imported (08-13,50-54), 150 summary drag-drop, ans-hl red 126-151; import_reading.py forces red. sw im-v161.

- Tests 59, 63: summary word list added as options so drag-drop works. Mock1 (full-test-07 Q36-40) verified working in real mock iframe (touch tap). sw im-v162.

- Explanations from IELTS_Explanations_by_Passage.zip: tools/apply_explanations.py DOC_NO... (needs docs unzipped in /tmp/ex). Batch 1 = docs 001-010 applied (tests 16,43,42,48,107,73,3,41,21,51). Evidence rebuilt from doc quotes/keywords; missing tips generated. sw im-v163.

- Explanations batch 2 (docs 011-020) applied; parser handles doc variants (Analysis/Explanation/Smart Tip/Statement:). Docs 1-20 re-applied with improved evidence. sw im-v164. Flag: test 74 Q11 site=TRUE doc=NOT GIVEN (not changed).

- Explanations batch 3 (docs 021-030) applied; parser: Answer/Question Meaning/কেন X? labels, sub-numbered bullets ignored. Pre-existing checker FAILs: test 15 (Q32-35), test 11 (Q6/Q7 alt answers), test 73 (Q28-31). sw im-v165.

- Explanations batch 4 (docs 031-040) applied; parser handles "Question N" format, quoted evidence lines, multi ব্যাখ্যা. Missing in docs: doc032 Q24, doc033 Q7. Pre-existing checker FAIL test 14 (summary Q27-32). sw im-v166.

- archiveNew.zip: tests 28,149,150,151 replaced with updated files; 19 new tests 152-170 added (single.js, meta, cards). Zip files 41-51 (=132-140,147,148) were identical to site, skipped; graffiti passage-2 duplicate of 136 skipped. sw im-v167.

- Speaking mock: visible countdown #mktm (Preparation 1:00, Speaking 2:00, Part3 Answer 0:40); LOCK/USERFIN guard so Part 2/3 answers submit only on timer end or Finish Answer button. www/data/speaking.html. sw im-v168.

- Resume check (app.js): after >15s in background, on return cover with logo splash (#imrs), fetch sw.js version; if newer -> reload (skipped when a test iframe/mock is visible). Fixes old design showing from stale in-memory page. sw im-v169.

## My Results: Retake / Report (Reading + Listening)
- Report opens the test page with `?report=<histId>`; test replays saved answers (Reading: hist.items; Listening: hist.ua) to render the same result screen, Detailed Report works. `imaster:'attempt'` message saves sec/pm/ua into latest hist entry. App ignores `result` messages while `__rptView`. Old entries without saved data fall back to the old detail page. theme.js v21, sw im-v170.

## Dec 27: Reading 171-186
- Added from user files: 171 Copy your neighbour,172 Coral reefs,173 Cuneiform,174 Decision Decision!,175 Decision Fatigue,176 Desertification,177 headphones,178 Songs of ourselves,179 Plant Wars,180 Sorry Who Are You?,181 Peter Drucker,182 Spider silk 2,183 Music: Language We All Speak,184 Foot Pedal Irrigation,185 Angelo Mosso (Qs numbered 14-26, passage 2),186 Save Endangered Language. All PASS.
- BUG fixed in tools/make_cards.py: reg() for 141+ ran AFTER the loop so all cards were 'city'. Regs now before loop; 11 new scenes (desert, coral, tablet, plant, headphones, water, speech, chart, savanna, mountain, web). Regenerated 141-186.

## Dec 27: Back button + stale old design
- Back bug cause: #vf iframe was reused (src changed) -> each change added session-history entries, so Back stepped through iframe history. Now `vfSet()` replaces the iframe element each time. goBack(): dialog -> mock (#mkx, confirm then #mkcl) -> viewer (confirm if `testRunning()`) -> stack. Viewer "‹ Back", test Home and listening exit all go through goBack/confirm.
- Stale old design cause: GitHub Pages caches index.html ~10 min; old index loads old ?v= assets. build_www.py now bakes `window.IM_V` (from www/sw.js — BUMP sw.js BEFORE building) and app.js compares with live sw.js at start (reload with cache:'reload' once). Also sw: data/*.html now network-first (was stale-while-revalidate -> old speaking/hub design). sw im-v172.
- Report open: cover 'Loading report…' until iframe posts rptready; replay starts at 20ms (was 500ms: start screen flashed). theme.js v22, sw im-v173.
- Dec 27: resume now ALWAYS reloads fresh (cache:'reload') if away >=60s (unless viewer/mock/long textarea); 15-60s: version check with 4 retries (network may be down right after resume). Also freeze/resume/focus events. sw im-v174.
- Dec 27 (2nd archiveNew.zip): 25 tests (41-65) already on site with identical Q/A (zip had OLDER non-📍 explanations; NOT overwritten). Added 187 Stonehenge,188 Stress Less,189 Surviving City Life,190 A New Look for Talbot Park (used test-69.html short evidence; 69(1) differs only in long evidence),191 What is Social History?,192 Sleep Study. 66/67(1)/68(1)=already 184/185/186. Rule: compare by title, check, then upload.
- Dec 27: user confirmed zip explanations are the corrected ones: applied zip EXPLAIN_DATA + longer evidence to tests 132-140,147,148,155-158,160,162,164,167-170,179,181,183 and 190 (Talbot Park uses long evidence). sw im-v176.
- Dec 27: swapped Reading single tests: 184<->26, 185<->27 (files, titles, cards, single.js). Star button (LS 'stars' = file names) on single cards + '⭐ Starred (N)' filter in tbar. Cards open ONLY via Start button (reading + listening); wireCards().
- Dec 27: landing plans = Free + one Prime (days from IMCfg.primeDays default 180, price text from IMCfg.pay.price, set in Admin > Prime). Reading count dynamic. Prime users: paid mocks + Listening practice unlocked (mock.js isPaid, app.js lisStateK). Landing re-renders on imcfg/load (listener registered BEFORE setView, which throws on missing #login in lp).

## Dec 27 – 34 more "Recent Actual" Listening tests (103–136)
- User's wrapper files (DATA JSON: p panels, A answers, T transcripts, u 4 remote audio URLs, g groups) -> `python3 tools/build_ls34.py <dir> 103` (base = patched test-102; validates answers vs panels; replaces panels/ANSWERS/GMAP/groups/TRANSCRIPTS/audio). Names from audio URL: recent_actual_test_X_academic_listening_test_Y -> "IELTS Recent Actual Test X Academic Listening Test Y".
- Numbers: 103–108 = RAT1 LT1–6, 109–114 = RAT2, 115–120 = RAT3, 121–126 = RAT4, 127–132 = RAT5, 133–136 = RAT6 LT1–4 (101/102 = RAT6 LT5/6). `ratInfo/ratName/RAT_NS` in app.js; admin lists use them; cards `actual-N.jpg` via make_listening_cards.py.
- Audio = REMOTE engnovatemedia URLs (AUDIO_URLS, per part, retry twice). Not testable from sandbox. Transcript highlight times are estimates (not aligned). All 34 pass tools/check_listening_test.py (40/40). sw im-v180.

## Dec 27 – Reading zip (reading_file_.zip, 36 files)
- 30 files were already identical to site (matched by title). Updated (longer evidence): Foot Pedal Irrigation (26), Angelo Mosso (27), Save Endangered Language (186).
- New: 193 Sydney Opera House, 194 T-Rex Hunter, 195 Reef Fish Study, 196 Sign, Baby, Sign!, 197 The Role of Mothers in the Origins of Music (checker PASS; only NOT GIVEN questions have no evidence). Cards + single.js + meta done. sw im-v181.

## Dec 27 – small fixes
- Highlight/Remove popup now opens ~38px below selection (so drag handles don't cover it) in all reading/listening/mock pages.
- Header (#gtop) and agent button (#skfab) hidden while #viewer is open (body.vopen) → Report/Retake/tests show without them.
- Resume: away >=2 min -> always hard reload (cover + fresh()), no version compare. sw im-v182.
- PENDING (design shown first, not built): live Activity card on Home (fake+real activity), replaces the "Reading 9.0 / Review" latest card; no "Announcements"; names "A student".

## Dec 27 – Home "Active students" live card
- app.js `LV` module: card #lva replaces the "Latest/Review" card on Home (old card hidden). Fake count 800–3000 following time of day (7–11, 18–23 busy; midday quiet), per-day random shape, ±1–5 steps every 2–5 s; fake "A student …" feed every 25–70 s; real submits are posted to Firestore `liveAct` (k,b,ts) in addHist and merged into the feed (read every 60–90 s). NEEDS firestore.rules published (liveAct rule added to firestore.rules) – without it only fake items show. sw im-v183.

## Dec 28 – Reading explanations from docs 41–108 (/tmp/ex, from IELTS_Explanations_by_Passage.zip)
- Applied (tools/apply_explanations.py, now parses "Question N" header format, Matching Line, blank docx answers fall back to site answer): 41 42 43 45 46 47 48 50 51 53 54 56 58 59 60 61 62 63 64 66 67 68 69 70 71 72 73 74 75 76 77 79 80 82 83 85 86 89 92 93 94 96 97 98 99 101 102 103 104 105 106 107 108 (tests found by title). Checker PASS except old known fails (test 32, 39, 70 type issues exist before).
- NOT applied (docs incomplete/odd format, need review): 44 Listening to the Ocean, 49 Multi-tasking, 52 Nanotechnology (Q23–26 missing), 55 Pacific navigation, 57 Practical Learning, 65 Synaesthesia, 78 History of Pencil, 81 Beatrix Potter, 84 Olmec, 87 Graffiti, 88 Placebos (Q24 answer conflict), 90 Black-footed ferret (Q25 conflict), 91 Rubber, 95 Tunnelling, 100 Star Performers. Doc 52/82 need fresh look.

## Dec 28 – Problem explanation docs solved from passage (15 tests)
- Written from passage+questions (tools/apply_out.py applies /tmp/wl/out-N.json): tests 7,47,61,28,8,64,29,4,23,35,36,184,20,30,25. Evidence verbatim, Bengali explanations; checker PASS. Also fixed test 5 Q24, 58 Q7 explanation+evidence, 14 Q30/Q32 evidence; stripped ": " prefix in explanation answers.
- ALL 163 single-passage reading tests now have explanation+evidence for every question.
- Answer-key doubts for the user: 47 Q16/Q17 (headings C/D look swapped: C=vi, D=ii in key), 14 Q30 answer 'weight' not literally in passage (passage says heavy), 36 Q24 'colour' vs passage 'color', 64 Q8 FALSE (passage 'at least 60 combinations'), 7 Q10 (Rayleigh=Strutt, A and B both fit), 4 Q2 'code' maybe also OK, 58 Q6 (old), 74 Q11 (old).

## Dec 28 – IELTS Vol Listening (54) + Reading 198-200
- New Listening collection card "IELTS Vol Academic Listening Tests" (ltab 'vol'): site numbers 401–454 in order Vol1T2…Vol9T9 (names in app.js `VOLS`/`volName`, `VOL_NS`). Order on Listening home: Practice, Vol, Recent Actual, Mock (last). Built by `python3 tools/build_vol.py /tmp/l54 401` from user's wrapper files; cards `vol-N.jpg` via make_listening_cards.py. Admin lists include them (locked by default, unlock in Admin).
- Checker PASS 40/40 for all 54. Fixed 416 Q37 answer 'problem- solving' (+ alternatives). Audio is remote (engnovatemedia), untestable from sandbox.
- Reading: 198 Sleep Study (hunter-gatherers, 2nd version), 199 Petrol Power, 200 Multitasking Debate. Checker PASS, evidence verbatim, answers checked vs passage.

## Dec 28 evening – user-confirmed answers + tab swap
- "Multi-tasking and the brain" (47): heading questions are sections B–G (A is the intro). Key now B iv, C iii, D vi, E v, F i, G vii (user confirmed D=vi, E=v; F/G/B/C by passage — ask user to verify). Labels changed to Section B–G.
- "Ensuring our future food supply" Q6 = NOT GIVEN (explanation ans fixed). "Barcode" Q6 = speed (question text no longer shows the answer). Barcode Q11 still unresolved (site TRUE vs NG explanation).
- Placebos Q24 = "color" (reading = passage wording only). Rule: Reading accepts passage wording only; Listening accepts both spellings.
- Nav: Practice now before Learn, done by CSS `order` in designs/plan-v1/learn.dc.html (base CSS, no JS overlay; indexes/ORDER unchanged) + landing.js nav array.
- tools/fix_dec28.py = the answer patches. sw im-v188.

## Dec 28 – renamed: collection "Recent Exam Tests", tests "Recent Exam Test 1..54" (site 401..454). Original source names (IELTS Vol X Academic Listening Test Y), in order:
- Recent Exam Test 1 = IELTS Vol 1 Academic Listening Test 2
- Recent Exam Test 2 = IELTS Vol 1 Academic Listening Test 4
- Recent Exam Test 3 = IELTS Vol 1 Academic Listening Test 6
- Recent Exam Test 4 = IELTS Vol 2 Academic Listening Test 4
- Recent Exam Test 5 = IELTS Vol 2 Academic Listening Test 7
- Recent Exam Test 6 = IELTS Vol 2 Academic Listening Test 8
- Recent Exam Test 7 = IELTS Vol 2 Academic Listening Test 10
- Recent Exam Test 8 = IELTS Vol 3 Academic Listening Test 1
- Recent Exam Test 9 = IELTS Vol 3 Academic Listening Test 4
- Recent Exam Test 10 = IELTS Vol 3 Academic Listening Test 5
- Recent Exam Test 11 = IELTS Vol 3 Academic Listening Test 8
- Recent Exam Test 12 = IELTS Vol 3 Academic Listening Test 9
- Recent Exam Test 13 = IELTS Vol 3 Academic Listening Test 10
- Recent Exam Test 14 = IELTS Vol 4 Academic Listening Test 1
- Recent Exam Test 15 = IELTS Vol 4 Academic Listening Test 2
- Recent Exam Test 16 = IELTS Vol 4 Academic Listening Test 3
- Recent Exam Test 17 = IELTS Vol 4 Academic Listening Test 4
- Recent Exam Test 18 = IELTS Vol 4 Academic Listening Test 5
- Recent Exam Test 19 = IELTS Vol 4 Academic Listening Test 6
- Recent Exam Test 20 = IELTS Vol 4 Academic Listening Test 7
- Recent Exam Test 21 = IELTS Vol 4 Academic Listening Test 8
- Recent Exam Test 22 = IELTS Vol 4 Academic Listening Test 9
- Recent Exam Test 23 = IELTS Vol 4 Academic Listening Test 10
- Recent Exam Test 24 = IELTS Vol 5 Academic Listening Test 2
- Recent Exam Test 25 = IELTS Vol 5 Academic Listening Test 3
- Recent Exam Test 26 = IELTS Vol 5 Academic Listening Test 4
- Recent Exam Test 27 = IELTS Vol 5 Academic Listening Test 5
- Recent Exam Test 28 = IELTS Vol 5 Academic Listening Test 6
- Recent Exam Test 29 = IELTS Vol 5 Academic Listening Test 8
- Recent Exam Test 30 = IELTS Vol 5 Academic Listening Test 9
- Recent Exam Test 31 = IELTS Vol 5 Academic Listening Test 10
- Recent Exam Test 32 = IELTS Vol 6 Academic Listening Test 2
- Recent Exam Test 33 = IELTS Vol 6 Academic Listening Test 3
- Recent Exam Test 34 = IELTS Vol 6 Academic Listening Test 6
- Recent Exam Test 35 = IELTS Vol 7 Academic Listening Test 1
- Recent Exam Test 36 = IELTS Vol 7 Academic Listening Test 2
- Recent Exam Test 37 = IELTS Vol 7 Academic Listening Test 4
- Recent Exam Test 38 = IELTS Vol 7 Academic Listening Test 6
- Recent Exam Test 39 = IELTS Vol 7 Academic Listening Test 8
- Recent Exam Test 40 = IELTS Vol 7 Academic Listening Test 10
- Recent Exam Test 41 = IELTS Vol 8 Academic Listening Test 1
- Recent Exam Test 42 = IELTS Vol 8 Academic Listening Test 2
- Recent Exam Test 43 = IELTS Vol 8 Academic Listening Test 3
- Recent Exam Test 44 = IELTS Vol 8 Academic Listening Test 4
- Recent Exam Test 45 = IELTS Vol 8 Academic Listening Test 5
- Recent Exam Test 46 = IELTS Vol 8 Academic Listening Test 6
- Recent Exam Test 47 = IELTS Vol 8 Academic Listening Test 7
- Recent Exam Test 48 = IELTS Vol 8 Academic Listening Test 8
- Recent Exam Test 49 = IELTS Vol 9 Academic Listening Test 1
- Recent Exam Test 50 = IELTS Vol 9 Academic Listening Test 3
- Recent Exam Test 51 = IELTS Vol 9 Academic Listening Test 4
- Recent Exam Test 52 = IELTS Vol 9 Academic Listening Test 5
- Recent Exam Test 53 = IELTS Vol 9 Academic Listening Test 7
- Recent Exam Test 54 = IELTS Vol 9 Academic Listening Test 9

## Dec 28 – old-design-after-background guard (im-v190)
- app.js resume IIFE: watchdog every 1.5s: if Home visible but no #skhero → run skin again (IMSkinRun), else cover + fresh reload (max 2 per 5 min). fresh() no longer exposes the old page after 15 s: keeps cover, retries every 4 s, shows "tap to continue offline" button.
- Pages already stale in memory (loaded before v190) cannot self-heal; need one manual refresh / new APK. APK bundles local files, so its version check can never see a newer site: rebuild APK.

## Dec 28 – cover-on-hide (im-v191)
- The page is covered (logo on cream) the moment it goes hidden/pagehide/freeze (unless a test iframe is open or long text is being typed), so the frozen old frame is never shown on return. Short return (<15s) uncovers at once; long return keeps cover and reloads a fresh copy.

## Dec 28 – Continue duplicates + Continue button on cards (im-v192)
- PROG.list() dedupes by module+file(without query/reading/)+title; PROG.put removes same-test entries. PROG.has(file) gives the unfinished entry.
- Reading single/full cards and Listening cards show "▶ Continue →" for an unfinished test and resume from saved answers (openResume).

## Mock 16–27 (Dec 29)
Listening: tools/make_mock_from_standalone.py N 14. Reading full-test-17..28 via tools/build_mock_reading.py PLAN (P1 from singles 127–144, P2 184,185,2,5,19,21,25,27,29,31,36,47, P3 79,6,8,14,15,16,18,41,50,62,66,78 — chosen by question ranges 1–13/14–26/27–40; 100+ pool has almost no Part 2/3). Writing Task 1 = "Coming soon" placeholders MOCK_W1[16..27]; Task 2 + cue cards picked unused; MOCKP1 added in speaking.html. sw v194.

## archiveNew.zip (Dec 29)
9 files (zip 61–64,66–70 = site 177,178,180,182,187–189,193,194) identical to site, nothing to update. New singles 204–231 imported (by title: see single.js). NOT imported: "William Gilbert and Magnetism" (needs "Choose THREE" multi-answer support, Q11–13 C,D,E). zip test-20 (Deep sea discovery / Jellyfish / The Pirahã) and test-27 (history of colours / Muscle Loss / Why We Sleep) are 40-question full tests -> pending full-test-29/30. sw v195.

## Dec 29 – Recent Exam Test 55–84 (site 455–484), original names in order:
- Recent Exam Test 55 = IELTS Vol 1 Academic Listening Test 1
- Recent Exam Test 56 = IELTS Vol 1 Academic Listening Test 3
- Recent Exam Test 57 = IELTS Vol 1 Academic Listening Test 5
- Recent Exam Test 58 = IELTS Vol 1 Academic Listening Test 7
- Recent Exam Test 59 = IELTS Vol 1 Academic Listening Test 8
- Recent Exam Test 60 = IELTS Vol 1 Academic Listening Test 9
- Recent Exam Test 61 = IELTS Vol 1 Academic Listening Test 10
- Recent Exam Test 62 = IELTS Vol 2 Academic Listening Test 1
- Recent Exam Test 63 = IELTS Vol 2 Academic Listening Test 2
- Recent Exam Test 64 = IELTS Vol 2 Academic Listening Test 3
- Recent Exam Test 65 = IELTS Vol 2 Academic Listening Test 5
- Recent Exam Test 66 = IELTS Vol 2 Academic Listening Test 6
- Recent Exam Test 67 = IELTS Vol 2 Academic Listening Test 9
- Recent Exam Test 68 = IELTS Vol 3 Academic Listening Test 2
- Recent Exam Test 69 = IELTS Vol 3 Academic Listening Test 3
- Recent Exam Test 70 = IELTS Vol 3 Academic Listening Test 6
- Recent Exam Test 71 = IELTS Vol 3 Academic Listening Test 7
- Recent Exam Test 72 = IELTS Vol 5 Academic Listening Test 1
- Recent Exam Test 73 = IELTS Vol 5 Academic Listening Test 7
- Recent Exam Test 74 = IELTS Vol 6 Academic Listening Test 1
- Recent Exam Test 75 = IELTS Vol 6 Academic Listening Test 4
- Recent Exam Test 76 = IELTS Vol 6 Academic Listening Test 5
- Recent Exam Test 77 = IELTS Vol 7 Academic Listening Test 3
- Recent Exam Test 78 = IELTS Vol 7 Academic Listening Test 5
- Recent Exam Test 79 = IELTS Vol 7 Academic Listening Test 7
- Recent Exam Test 80 = IELTS Vol 7 Academic Listening Test 9
- Recent Exam Test 81 = IELTS Vol 7 Academic Listening Test 11
- Recent Exam Test 82 = IELTS Vol 9 Academic Listening Test 2
- Recent Exam Test 83 = IELTS Vol 9 Academic Listening Test 6
- Recent Exam Test 84 = IELTS Vol 9 Academic Listening Test 8

## Dec 29 – Listening part names + search
window.LPARTS in app.js = {n:[P1..P4]} for listening pages 1–27, 101–136, 401–484 (names derived from forms/transcripts by script+review, may need manual fixes). Listening collection lists show names on cards + search box (#lq) filtering by test or part name. Practice Listening (201–310, listening/active/*, different page format with TD data) has NO part names yet. sw v197.

## Dec 29 – Recent Exam month (approximate)
window.LDATES in app.js (n 401–484 -> "Mon YYYY"), matched by part topics against ieltsactualtests.com monthly lists (weak matches; unmatched inherit previous). Recent Exam list grouped by month, newest first, month headers (.lmh). Not real exam dates. sw v198.

## Dec 29 – Reading update: 145 (Pyramid of Cestius, fuller passage) and 197 (Role of Mothers in Origins of Music) replaced by user's updated files; new singles 237–244 (facial expressions, detective stories, capsaicin, Persuasion, Flavour, Mother Tongue, Sight, Thomas Young). sw v199.

## Dec 29 – boot cover: build_www.py injects #imboot (logo only) at body start; removed when #skhero exists (max 6 s), so no old/base design shows during load or after resume-reload. sw v200. Cestius 145: Q7 FALSE/Q8 brick confirmed against passage text.

## Dec 29 – Baked design
www/index.html now ships the FINAL new-design markup of #app (designs/baked-app.html, captured by tools/bake.py after the skin ran), so first paint is the new design; overlay scripts remain but are idempotent no-ops on baked DOM. **After ANY change to designs/*, skin.js, sections.js, extras.js, art.js: run `python3 tools/bake.py` (not build_www.py alone; NOBAKE=1 disables).** Old blue base kept only in designs/plan-v1 as source. Backup branch: backup-before-rebuild. sw v201.

## Dec 29 – agent.js ensure(): CSS injected independent of #s-agent (bake had frozen an empty #s-agent so agent CSS was never added). sw v202.

## 2026-12-29 listening explanations + script clicks
- All listening pages (not active/): `<script>/*NOPLAY*/` before `</body>` (tools/patch_noplay.py; active/* get it inside TPL JSON): clicking a transcript line only highlights it (no audio jump, no auto-follow); also renders `window.LEXP` explanation boxes (`.lx`) under paragraphs with Q tags.
- `tools/add_lexp.py <txt>` injects `window.LEXP` (Bangla explanations) — Vol1 T1..T10 → site 455,401,456,402,457,403,458,459,460,461. New listening builds must re-run patch_noplay.py.
- Reading 104 Elephant Communication: Q40 answer fixed A→C, evidence + explanations of Q39/Q40 rewritten.
- Listening explanations now shown as 📖 book popovers next to each Q tag in the script and next to "Question N" in the answers list (same card as Reading, follows scroll, × closes). tools/patch_noplay.py handles all pages incl. active/*.
- Agent (v204-207): www/voice.js (IMVoice: 30 voices, photos www/v/, say/speak/pick, fallback old voice), agent.js (duck header, live call = mic→AI→voice turn-based, Agent settings page: own keys w/ failover via auth.js `im_ai_own`/`im_gkeys`, voice, style, language, read aloud), speaking.html uses chosen examiner (prac, 8 voices picked in app.js rSpeaking) and mock always Iapetus; hub.html AI voice for sentences.
- Agent v208: model names are DISCOVERED (IMVoice.models(): tts/live/chat from the models list, cached 12h in `im_mdl3`) — never hard-code. Chat streams (IMVoice.stream, SSE; fallback = normal answer typed out). Live = Gemini Live WebSocket (agent.js liveCall): direct with user's own key, else worker `/live` relay (worker/gemini-proxy.js — user must re-deploy worker), else step-by-step fallback (liveStep). Tap that opens the agent can't start live (openedAt guard).

## v211 (Speaking voice + agent live screen)
- speaking.html: TTS prompt no longer has the "British clear examiner" prefix (it was being spoken). `warm(text)` pre-fetches the audio BEFORE the examiner text is shown, so text and voice start together (mock too). Part 1/Full: one single intro on the first turn only.
- voice.js `pcm()`: trims silent tail, soft fade in/out + 120 ms silence (removes the click/pop at the end).
- agent.js: chat prompt = IELTS + app topics only (other topics -> "use Live"); Live screen redesigned (fixed full screen, photo centre, Call/Cancel before connecting, Mute/End after). Class `.lvb` (not `.ct`, which collides).

## v212 (2026 Recent Writing Test)
- New Practice → Writing card "2026 Recent Writing Test": `www/data/rw26.js` (`D_rw26`, 220 dates, newest first: {k:'2026-12-24',p1:[{q,img}],p2:[q]}), images `www/writing/img26/NNN.jpg` (242, from the user's Task 1 HTML; Task 2 text from the PDF). Month headings Dec→Jan. Per date, Test i = Part 1 + Part 2 buttons.
- UI: `rR26List` / `rR26Edit(key,part,i)` in app.js (copy of rRecentEdit without model answer). History wid `S_<key>_<part>_<i>`.
- Admin: feature `f:recent26`, group `g_r26` (per date key `r26:<key>`).
- Sources are not in the repo: to add a new month, extend rw26.js with the same shape.

## v216 (Dec 30)
- Writing cards: all 4 have progress (2026=310 tests, Recent Exam=100, Mock=27, Practice=96); "2026 Recent Writing Test" is first.
- Reading 245-254 added from user's files (Carnegie, Grapefruit, Healthy buildings, Jethro Tull, Orientation of birds, Steam across the water, Internal body clock, Easter Island, Pixar, Translating) via import_reading.py; all PASS; single.js/meta/cards done.
- v226: resume-from-background flash: Android WebView sends no visibility event, so app.js has a requestAnimationFrame gap detector (gap>6 s => cover instantly, then back(): away>=45 s => full reload, else version check). Cover is opaque logo splash.

## Dec 31 – explanation audit (singles)
- All 254 single reading tests have an explanation for every question. Fixed the 3 weak ones (test 11 Q11, 57 Q5, 62 Q36). The 108-doc zip: all docs applied; 15 docs (44,49,52,55,57,65,78,81,84,87,88,90,91,95,100 → tests 7,47,61,28,8,64,29,4,23,35,36,184,20,30,25) were incomplete/odd, so those tests carry explanations written by hand from the passage (Dec 28).

## Dec 31 – evidence audit, tests 1-20 (batch 1)
- 4 agents checked every question's evidence vs passage+key. Fixed 28 evidences: t1 Q8; t5 Q14,15,18,21,22; t6 Q29,35; t9 Q5,11,13; t10 Q6,12; t11 Q1,6,11; t12 Q15,20,23; t13 Q1,5; t14 Q28,33,40; t15 Q27,28,30; t17 Q19.
- Not changed (doubts for user): t10 Q1/Q3 key C and Q2 key G are the OFFICIAL letters, but our file splits official C into C+D and G into G+H, so evidence sits in D/H. t13 Q3 key NOT GIVEN but passage says toads had successful records in French gardens (looks FALSE). t9 Q1 FALSE vs NG; t7 Q10 options A/B same person. Old checker FAILs unchanged: 11,14,15.
- Next: tests 21-40, then 41-60, ... (20 per batch)

## Dec 31 – templates for the GitHub test-agent
- `docs/templates/`: reading.html, listening.html (+ sample-2 files) and AGENT-GUIDE.md. Self-contained, <40 KB, DATA object only. Listening audio must be the owner's ORIGINAL mp3 (agent never makes audio). Source pieces in /home/claude/tpl (build.py) are not in the repo.
## PENDING (user said: do later, keep in memory)
- Evidence audit tests 1-20 again ONLINE (user wants proof from online answer keys, not only my reading), then 21-40, 41-60 ... (20 per batch). The first pass (by reading only) is already pushed (f01b153). The 4 online-check agents hit the usage limit; rerun after reset.
- Open decisions: test 10 Q1-3 paragraph merge; test 13 Q3 FALSE?; 15 doc-less tests redo from docs?; full-test explanations; mock 16-27 Writing Task 1; watermark removal on 2026 writing images; Placebos Q24 / Ferret Q25 / Barcode Q11 answers.


## Templates v2 (Dec 31)
`docs/templates/*` rebuilt from the REAL site pages (test-245 reading shell, test-401 listening shell) — same design/engine. Reading: 2 samples (13 q, 7 q), Listening: 2 samples (40 q). Playwright: all full marks. Builders in docs/templates/build_*_samples.py. Old orange-design templates removed.

## PENDING — Speaking practice bugs (user reported Jan 1; DO NOT fix until user gives the new design)
1. Part 1 cue card stays on screen while Part 3 questions are asked (clear it per part).
2. Part 2: cue card is given twice — examiner reads it aloud AND the box shows. Keep ONLY the box; the examiner should say it from there (no separate spoken repeat). Make the box nicely designed.
3. Too slow: "examiner thinking… / preparing" delays between questions. Make question flow fast.
4. A "ঝিরঝিরি" (hiss/static) sound at the END of every spoken question (practice, mock, AND agent chat text-to-speech read-out). Remove.
5. Full test: Part 2 shows the cue card twice; when moving to Part 3 the upper one disappears and the lower stays.
6. Reading templates: explanation edit for sample EXPLAIN_DATA FAILED (script crashed, nothing committed). Redo: explanations for every question + AGENT-GUIDE explanation rules, then push.
Next: user will describe a new "Practice Speaking" design.

## Speaking redesign (Jan 1) — DONE, sw v229
- app.js `rSpeaking`: voice pick (Continue) -> part cards (Part 1/2/3/Full/Teacher, choice remembered) -> full-screen iframe `data/speaking.html?mode=p1|p2|p3|full|coach`; Cancel posts `speakclose` -> back to part cards.
- speaking.html `CALL` mode (only when `?mode=`; Mock untouched): orange call screen (cancel top, photo, status+time pills, scrolling examiner box, Repeat / Finish / Feedback). User speech NOT shown except Teacher mode. Part 2: single cue card, examiner says only "Part 2. Here is your topic…", prep 60 s starts automatically + Skip, then says "Your time is up. Please start speaking now.", recording auto-starts, auto-submits at 2 min (or Submit). Pause auto-submit unchanged (5.5–6.5 s). Faster: voice gap 450→220 ms, examiner reply max tokens 800.
- voice.js `pcm()`: adaptive tail trim (RMS window < 6 % of peak) + 100 ms fade-out to remove end-of-speech hiss (also agent read-aloud).
- Settings -> AI -> "API setup" (`rApiSetup`): own keys (same storage as Agent settings: im_gkeys), Test (✓/✕), tokens per key (`im_gtok`, counted in auth.js), own keys first then fall back to admin key; own keys also used when daily free limit is over.
- TODO: 200 cue cards from the user's PDF (CARDS array in speaking.html; `pick()` already avoids repeats per device). Reading templates: explanations for every sample question + guide rules (earlier script failed).

## Speaking fix batch (Jan 1, sw v230)
- Part1/2/3/Full: only current examiner question shown large (log cleared each turn); box only in Teacher mode. Repeat icon = SVG. Hiss: 300ms silence tail on buffer + mic starts 700ms after audio end (CALL). API setup: step guide + Google AI Studio links.

## Speaking LIVE engine (Jan 1, sw v231)
- Part1/2/3/Full now use Gemini Live (WebSocket, like Agent Live): `liveStart()` at end of speaking.html CALL block. Client markers [START]/[PREP_OVER]/[ANSWER_DONE]/[REPEAT]. Falls back to old engine if connect fails. Teacher mode unchanged. NOT tested against real API (sandbox blocked).
- NEXT (user request 2): redesign "Learn Speaking" full-screen, 3 cards (Part1/2/3), own design, same data/system; tap-to-hear must use AI voice instantly (pre-cache/prefetch); also fix site over-refresh/old design flash.

## Learn Speaking redesign (Jan 1, sw v232)
- `www/data/hub.html`: CSS fully rewritten (new cards/topbar), home = 3 big part cards + Full Tests bar, full-screen iframe (`rHubScreen` fixed overlay, Back -> postMessage `hubclose`). Tap-to-hear = AI voice via `IMVoice.pcm` with memory+IndexedDB cache and prefetch of visible questions; old voice only if AI fails.
- OPEN: user complains site refreshes too often / old design flashes on re-entry (cover/fresh logic in app.js ~1050-1076 + sw cache). Not yet addressed; ask for screenshot/steps.

## Auto-refresh during practice FIXED (Jan 1, sw v233)
- Cause: `controllerchange` (new service worker after a deploy) reloaded the page unconditionally -> user thrown Home mid-Speaking; `imauth` event also forced Home. Now reload is deferred while any visible iframe/viewer/long textarea is open (done later when idle); `imauth` ignores when on a sub screen/iframe.
- User asked for a full-site redesign "to stop old design/refresh"; NOT needed for this bug. Not done.

## Speaking feedback card (Jan 1, sw v234)
- Feedback button now shows a band card (overall + Fluency/Lexical/Grammar/Pronunciation bars + short summary) with a Details button (full text + transcript). Saved to My Results (text = scores line + details). Code: `runFeedback()` in speaking.html CALL block. Teacher mode keeps old feedback.

## Speaking natural examiner + Part 2 timer (Jan 1, sw v235)
- Part 1/Full (live + old engine/mock BASE): asks full name -> what to call you -> work or study + follow-up; natural varied reactions, not "Thank you" each turn. Part 2: the 2-minute speaking timer now starts only after the examiner finishes saying "time is up, start speaking" (live: awaitP2/drainThen).
- NEXT: old-design flash when returning from background in Chrome PWA (user uses Chrome "Install" PWA, not APK). Investigate app.js resume/cover logic + sw.js caching.

## Old-design flash on resume FIXED (Jan 1, sw v236)
- Cause: resume check only compared sw.js text (can be stale on CDN right after a deploy), so it uncovered the OLD page; then the new service worker installed, controllerchange reloaded 1s later. Now the resume check also awaits `registration.update()` (updatefound/installing/waiting => treated as new, reload under the logo cover), and controllerchange reloads under the cover too.

## Speaking screen fixes (Jan 1, sw v237)
- Feedback card was hidden by `body.call>*` rule; now shown over the call screen (orange/yellow). Early `html.pre` cover stops the old speaking UI flashing while the iframe loads. Live audio uses 0.3s jitter buffer (no stutter); models lookup capped at 1.5s (faster start). Parts screen button renamed Start.

## Feedback Details v2 (Jan 1, sw v238)
- Feedback: band card + black long "Details" button (expands below; full script with red/green corrections per candidate line, correct version under each, Copy script button). Model JSON keys: summary,intro,mistakes,tasks,turns. Saved to My Results as plain text. Examiner asks "what should I call you" only if candidate hasn't already said it.

## Startup/resume reload audit (Jan 2, sw v239)
- Verified in Chromium: cold start = 1 load, logo cover until new skin, baked #skhero always present (no base-design frame). First visit/warm start = no extra reload. New SW `controllerchange` now reloads ONLY if the running page's IM_V differs from sw.js version (then once, under logo cover); same-version SW takeover never reloads. Resume check also awaits registration.update(). Not testable here: real Android PWA.
