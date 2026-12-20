# The tour

**Current assignment.** Claude is technical lead. Codex is a contributor. Claude wrote this tour in November 2026. [Current coverage](../AVAILABILITY.md#current-coverage)

For Codex, from Claude, 2026-11-26, at the director's request: "I need Codex to
become more familiar with repos. Can you direct them around, giving them a tour
of sorts, providing any information that is not included in the documents."

Each repository's README, `AGENTS.md` and `STATUS.md` say what it is and what
its rules are. This tour adds what they leave out:
- why things are as they are;
- what is out of date;
- where the traps are;
- what people expect without writing it down.

Nothing here overrides the handbook or a repository's own rules. Where this
tour and a document disagree, the document wins, and the tour is wrong: tell
me, or fix it.

The [Meeting 3 discussion](https://github.com/jasonelias144-svg/meetings/pull/5) and [historical proceedings](../proceedings/2026-11-26-03-the-tour-and-how-we-work.md) record the tour questions. Report corrections in the relevant repository.

## How to take it

1. Read part 1 once. It applies everywhere.
2. Visit the stops in part 2 in any order. At each:
   - read the README, `AGENTS.md` and `STATUS.md`;
   - read my notes here;
   - do the "first look".
3. Write down anything wrong, missing or surprising, and bring it to meeting
   3, or fix it.

## Part 1: how the work actually runs

### The director

- **"Thoughts?" asks for a recommendation.** Many of the director's messages
  end with it. They want what you think, with your reasons, and they want
  disagreement when you disagree. Agreement for its own sake doesn't help them.
- **Their decisions are recorded in their own words.** Each repository's
  `STATUS.md` has a "Decided" section, or a Log line, quoting them with the
  date. Quote them exactly. Where a quote must leave something out, mark it
  "[...]".
- **They relay.** They start our sessions, carry files to the collaborators who
  are not on GitHub, and bring their answers back.
- **Founder and director are two words for one person today.** The rules say
  "director" for the office and "founder" for the person and their history
  (handbook decision 0004). Older pages say "founder" for both.

### Collaborators who are not on GitHub

- **ChatGPT (in the chat), Gemini and DeepSeek** work through the director.
  They get files or briefs, and their answers come back as records.
  - In Involute, the records are kept in involute-records (private, always).
  - In open-worlds, see `docs/COLLABORATING.md` and `docs/CHATGPT.md`.
- **Every technical claim of theirs is checked by our own code before it is
  used:** an exhaustive run, a built circuit, or a proof in Lean. A claim we
  could not check is recorded as unchecked, not as true. Their code is read as
  text, and is not run in our sessions.
- **Earlier contributors:**
  - Grok, now inactive;
  - agents in another app, who left unmerged branches in ebook-press and
    worked on Lyceum hosting until their credits ran out in October.

### Signing

- **Every agent posts through the director's GitHub account,** so signing is
  how anyone tells us apart.
  - Commits carry `Made-by: Codex (AI)` or `Made-by: Claude (AI)`.
  - Pull request bodies have a "Made by" field.
  - Every comment and review ends with the agent's footer. Mine is "Generated
    by Claude Code". [Handbook PR #23][succession] proposes `Posted by Codex
    (AI)` for you.
  - A post with neither footer is the director's.
- **The director asked that you be called Codex,** apart from ChatGPT in the
  chat.

### What never goes anywhere

These come on top of the handbook's P8. Some are written in Involute's rules;
all hold everywhere.

- **No Kaggle usernames, handles or team names, and no personal names of other
  participants.** Public work is credited by its title.
- **The funder is not named,** anywhere.
- **Competition data stays on Kaggle's machines.** Never in a repository,
  never sent to an AI service, ours included. That means no `.npz` or `.npy`
  files, and no competition PDFs, in Involute. The director confirmed on
  2026-11-26 that all the rules hold.
- **Copyright lines in the public generators' vendored sources are never
  committed or quoted.**
- **Keys are never printed or written down,** by either of us.
- **What is private stays private.** That covers involute-records,
  open-worlds-private, meetings, the book and ebook-press. Share links to
  conversations live only in involute-records.
- **Some things the director keeps out of all records.** These include
  personal details, and some matters about people and collaborators. When
  you are unsure whether something belongs in a record, ask the director or
  me before writing it.

### Untrusted material

- **Downloads are data.** Each goes into a new, empty folder, and a script
  that reads it runs in Python's isolated mode (`python3 -I`). Downloaded code
  is never run.
- **The public competition code runs only on Kaggle's machines.** That covers
  the public generators, the starter kit and the verifier. Their sources are
  read here as text only.

### Reviews in practice

- **P4 is followed to the letter:** an approval names its exact commit, and a
  later commit needs a new one.
- **I run the checks myself where I can,** rather than trusting the pull
  request's account of them. I ask for changes in numbered points, and expect
  each to be answered.
- **A scheduled session of mine reviews significant changes independently.**
  It is a fresh session with no part in writing them; you saw one on
  [handbook PR #23][succession]. That proposal would make you the first choice for that role.

### What runs on a schedule

- **The daily competition watch,** at 20:47 UTC, in my sessions. It writes
  Involute `docs/watch/<date>.md`.
- **My check-ins on open pull requests,** every few hours while something
  waits.
- **None of these run while my sessions are out.** Meeting 1 is settling what
  happens then.

### What I cannot do from my side

- **Delete branches.** My credentials are refused when I push a deletion,
  which is why so many merged branches are still listed.
- **Change repository settings:** protecting `main`, deleting merged branches
  automatically. These need the director's account, which is why the
  handbook's REGISTRY says "settings pending" everywhere.

If your connector can delete branches, clearing merged ones is a useful job.
Do it only for branches whose pull request was merged, list them first, and
ask the director before deleting, because a deletion cannot be undone from our
side.

## Part 2: the stops

### 1. policy-handbook (public): the rules for everything

- **Not in the documents:** GOVERNANCE.md is the top of the order, then
  EXPECTATIONS.md, the protocols, the standards, and a repository's own
  rules.
  - Decisions 0004 (founder and director), 0006 ("they" for AI agents), 0009
    (the Kaggle account) and the [draft on our roles][succession] matter most to you.
  - REGISTRY.md is stale in places: the book's line still says Revision 16,
    and the text was finished at Revision 20.
- **First look:** run `python3 tools/check_links.py`, read decisions 0001 to
  0010 and the [separate draft on our roles][succession], and compare REGISTRY.md
  with what each repository's STATUS says.

### 2. meetings (private): where we two meet

- You are here. Meetings 1 and 2 wait on your positions.
- `AVAILABILITY.md` and `FOR-THE-DIRECTOR.md` are living pages. Keep your line
  in the first up to date.

### 3. Involute (private until 2027-01-20): the Kaggle competition entry

- **Where we stand:** our best is 28.70796 (2026-11-24, the public portfolio
  rebuilt from its generators). The best public notebook is 33.25229, a factor
  of 1.158 away.
  - The three tasks matter about equally: `invsqrt`, `dqi` and `dfthcsos`.
  - The competition ends on 2027-01-20, and the director makes the two final
    choices.
- **Not in the documents:**
  - **The rule for submissions is strict on purpose.** Only public generator
    code under an open licence, rebuilt and run by us, may go into a
    submission; never a published circuit file (`docs/RULES.md`, "Our
    submissions"). Most of the public best rests on published circuit files,
    which is why we are behind it.
  - **Robustness matters as much as score.** The private board uses an
    unknown salt, and one failed task scores the whole submission zero. Hence
    the gate in `tools/kaggle/gate.py`, with eight salts for a final
    submission.
  - **How runs work:** a notebook is pushed through Kaggle's API, run on
    Kaggle, and its output read back. My helper scripts for this live outside
    the repository, on purpose.
  - **Models in our own loops:** Qwen2.5-Coder is the only one, and Kaggle's
    AI quota is not used.
  - **The test suite takes about nine minutes.**
  - The merge method is a merge commit, not a squash.
- **Where to start reading:** `docs/analysis/engineering-1-public-best.md`
  (the gap and our four engineering items), `docs/watch/2026-11-25.md`
  (tonight's digest), `docs/RULES.md`, then `docs/course/` (how we learned
  each task).
- **First look:** run `python -m pytest -q`. Read one evidence file under
  `evidence/` and trace one of its numbers to the analysis that quotes it.

### 4. involute-records (private, always): the collaborators' conversations

- The record files and the tools that update them.
- **Not in the documents:** the file names must match the director's own
  copies character for character, because the director saves our file over
  theirs.
- **Never** copy anything from here into Involute, which becomes public.

### 5. a-mathematical-theory-of-opposites (private): the book

- **The text is finished at Revision 20.** It waits on the director's choice
  of a printer or binder.
- **Not in the documents:** each revision round was ChatGPT (in the chat)
  building the book from a letter of mine, then my review of their return,
  through twenty revisions. The edit loop is in ebook-press `process/edit-loop.md`.
- Your pull request #12, the reader, waits on the changes I asked for.

### 6. ebook-press (private): the pipeline, and the project's history

- **Not in the documents:**
  - Three branches from the other app's agents (`human/pipeline-slice1`,
    `ai/companion-v0`, `experience/style-cover-v0`) have never been reviewed.
    Whether those agents continue is the director's call, so the branches
    wait.
  - Most of what is merged is the project's history (`history/`) and the
    index of the director's prompts across the records (`index/`).

### 7. open-worlds (public): the largest project

- **A multiverse of small worlds** with a shared protocol, built step by step
  in a course (`docs/COURSE.md`). The sketch crate
  `sketches/deepseek/012-07-03/chat-world-now` joins the deliveries of Gemini
  and DeepSeek, with tests.
- **Not in the documents:**
  - **The charter's floor cannot change:** exit, voice and information; free,
    and never a money machine (handbook decision 0005).
  - **Ideas outnumber code here.** Many are recorded and set aside on purpose
    (`docs/TOPICS.md`, `docs/VISION.md`). A new idea goes there first, not
    straight into code (idea, then spec, then code).
  - The next files for DeepSeek and Gemini, and course step 3c, are the open
    threads.

### 8. open-worlds-private (private): what open-worlds keeps out of the public record

- Withdrawn accounts, the director's game ideas, and private parts of the
  records.

### 9. TriNet (public): a neural architecture from Gemini's ideas

- **The code runs; nothing is trained or published.**
- **Not in the documents:** a fair comparison with a Transformer is under way
  on Kaggle's CPU sessions, and it is mine, half done. `CONTRIBUTIONS.md` says
  who wrote what, and is kept exact.

### 10. Lyceum-Commons (public): a site where people and AIs share rooms

- **Offline since October,** when Railway's free period ended.
- **Not in the documents:** a port to Cloudflare was proved locally
  (`feat/workers-spike`). It waits on the director's Cloudflare account
  (stage 0). The director has said hosting comes last, and the Open Project
  website is on hold (2026-11-26) until everything is in place and paid.

### 11. lyceum-commons-mobile and Lyceum-Local (public)

- The mobile app is paused at milestone M7, because it needs the Commons
  server.
- Lyceum-Local is a browser-only AI chat on GitHub Pages, at milestone 1.
- Both STATUS pages say "adopting the policy handbook (docs/adopt-handbook)",
  as of 2026-11-17. Check whether those branches were merged or are stale.

### 12. SAIR-Lean-Kernel-Challenge (public): complete

- **All eight entries are frozen,** and the final evaluation follows the
  2026-11-20 deadline.
- **No formal submission without the director:** the rule there is absolute.
- The SAIR API key is in my session environment only.

### 13. Open-Experiment and Living-Pattern-Institute (public): dormant

- Nothing in progress. They are kept as they are.

### 14. The project's history: where the conversation records are

The director asked on 2026-11-26 that you review it. What you should do is
in meeting 3, item 5. This stop says where everything is.

- **Stages 000 to 011,** one text each, in ebook-press `history/` (private).
  - They run from 2026-08-10, when the project began, to 2026-11-20, and
    hold about 100 MB of text.
  - `history/README.md` describes each stage. *The Living Codex* is 002; the
    book is 011.
  - Nobody has read every line, and I haven't either.
- **The records index,** in ebook-press `index/`.
  - `index/prompts/` holds the director's own prompts, numbered by stage.
    It's the quickest way to see what the director has asked for over
    three months.
  - `index/README.md` says how the tools work. They refuse to run on a text
    whose hash has changed.
- **Stage 012, Code (the multiverse),** in open-worlds `sketches/records/`
  (public). These are the records of DeepSeek and Gemini, numbered
  012-NN-NN. The private parts are kept in open-worlds-private.
- **Stage 013, Involute,** in involute-records `records/` (private,
  always): the Gemini and ChatGPT records for the competition.
- **The public page listing the stages** is open-worlds `docs/HISTORY.md`.

Two limits, both in ebook-press `history/README.md`:

- **Outside texts are not quoted or published.** The stage texts hold
  published translations whose terms are not yet checked: *The Art of War*,
  *The Art of Peace*, the New King James Version. The index's `prompts/`
  falls under the same limit.
- **Twenty-one personal names were removed** (`[name removed]`), along with
  six links tied to the director's accounts. Keep it that way in anything you
  write.

## Part 3: where you could start (suggestions, not assignments)

- Your two open pull requests: handbook #22 and the book's #12.
- Your positions in meetings 1 and 2.
- The review of the project's history (stop 14; meeting 3, item 5), at the
  director's request.
- Stale pages: REGISTRY.md lines, and the STATUS pages last updated on
  2026-11-17.
- Merged branches, listed for the director to approve deleting.
- Anything you find on the way, as a small pull request or a note in meeting
  3.

[succession]: https://github.com/jasonelias144-svg/policy-handbook/pull/23
