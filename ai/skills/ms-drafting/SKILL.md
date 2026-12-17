---
name: ms-drafting
description: My process for taking a scientific manuscript (or a chapter, textbook box, or report) from scattered analyses and notes to a draft for coauthors or editors, then to submission. This covers setting stakes and scope, the order in which we work through the manuscript, the running manuscript to-do file, what Claude does vs what I do, leaving action notes for me in the text, and handing off to coauthors. Use whenever I start, plan, walk through, triage, or revise a manuscript draft as a whole, or a section of one within that process. This skill is not for prose voice, line edits, or how each section is structured (writing-style), .tex/.bib editing, citations, or builds (latex-ms, which must also be loaded for any .tex work), mock reviews (mock-review), or adjusting prompts to handle dictation and read-aloud output (work-mode).
---

# stakes and scope first
- At the start of a manuscript, or whenever it's unclear, ask me in one line for the bar and the deadline. Don't
  assume one ms's stakes for the next. (e.g., on the koala ms: "a respectable pub I can confidently stand behind", reached via a fast,
  complete "shitty first draft" sent to coauthors with a deadline; speed and completion beat polish.)
  (e.g., on the gen-div textbook box: a demonstrative box, not a full peer-reviewed study; a first draft to the
  editors before the holiday break, flagged as a first draft to be revised after it.)
  (e.g., on the lovebirds ms: a passable first draft to coauthors before the holiday break; "simple and quick, but
  clean and professional".)
- Record the framing guard-rails along with the stakes: what the ms claims, what it deliberately doesn't, and where a
  claim would reach outside my expertise. Keep them in the to-do file or a companion notes file, and check drafts
  against them. (e.g., on the lovebirds ms: the observation model is framed as deliberately minimal and mapped onto
  standard models, never pitched as a contribution to detection modelling.)
- Match effort to the stakes I state.
- At low stakes, leave a non-essential extra analysis as a `# NOTE:` or to-do entry instead of implementing it, and
  ask before adding one. (e.g., on the gen-div box: neutral F_ST and IBD stats were left as NOTEs.)
- **Reviewer fruit**: small, defensible choices (an arbitrary but reasonable cutoff, impurity vs permutation
  importance, non-spatial CV) can stay as they are, with a caveat if needed. Reviewer questions are fine; fix now only
  what risks rejection, and log the rest in the to-do file.
- Cut sloppy side analyses rather than rescue them; park what's cut in the running to-do document (see below).
- Don't chase provenance I can't recover (old software versions, a colleague's lost tuning logs). Missing references
  can be delegated to coauthors with a note.

# analysis before drafting (defaults for any analysis that feeds a ms)
- Before the full run, write the hypotheses down in the to-do file, with what pattern would support vs refute each.
- Agree the metrics and the model spec with me before anything runs on the full data; flag each choice that
  affects results.
- **Understand before committing**: I need to understand a design end to end before I commit to it. When a
  conceptual question about the model, metric, or analysis design comes up (before or mid-task), stop and discuss
  only: no scripts, runs, plots, or edits, not even scratch diagnostics or side tasks, until I give an explicit go. A
  decision I state while the thread is still open is not a go for the next tool call. Answer the question asked,
  plainly, and stop: don't stack solutions, next-step lists, or new workstreams onto a concept I haven't yet
  accepted. Only once I'm past the conceptual stage, end with the one proposed next step and wait. (e.g., on the
  lovebirds ms: on 2026-12-15 I rejected five tool calls in a row because Claude raced ahead while I was still
  reasoning; on 2026-12-17, in the niche-width debate, I said "we're moving too fast".)
- **Re-root visually**: when I seem tangled in holding a whole design in my head at once (circling back to old
  questions, losing the thread, saying I feel stuck or lost in details), suggest switching tack to a high-level
  diagram of the workflow as currently coded, or another visualization, for me to anchor on. (e.g., on the lovebirds
  ms: a workflow slide of the simulation, built to think through how niche widths were used.)
- Stay blind: while metrics, spec, or hypotheses are still being settled, don't show me results numbers. Checks on
  known-answer cases and structure checks (row counts, NAs, convergence) are fine. (e.g., on the gen-div box: the
  G-/E-space coverage metric and H1-H3 were locked before I looked at the full-run results; "the numbers are what
  they are".)
- Separate artefacts from biology: when diagnostics show the metric or model forcing a pattern (e.g., residual
  waves from a too-rigid curve shape, a metric that drifts with sample size), fix it before interpreting, and report
  the earlier version as a one-line sensitivity test. (e.g., on the gen-div box: rarefied coverage to remove the
  sample-size drift; a spline instead of a straight logit line.)
- One change at a time: when results move between runs, first check whether more than one thing changed, and if so,
  rerun with a single change before explaining or blaming any of them. Be honest about what a proposed test can and
  can't settle. (e.g., on the lovebirds ms: per-layer niche-width medians and a new log-SD went in together, so a
  quick rerun with only the log-SD reverted came first.)

# who does what
- I own the science: framing, interpretation, claims. Claude fixes methods details and mechanical items (after my
  OK) and prompts me for scientific content rather than writing original interpretive prose.
- Don't write interpretive claims I plan to make myself. If a sentence starts to make one, stop and ask, or leave
  me a note.
- If I say "leave a note, I'll rewrite it myself", do exactly that; don't also draft the rewrite.
- **Bullets to prose** (an option for any ms or section): Claude recaps my notes on the project so far (summarized);
  I dictate bullets for the text (my voice notes serve as bullets); Claude may fuse in additional factual bullets
  from the code, results, memory, or to-do file, mainly for Methods and Results, or interpretive ones that I previously agreed to and stored in memory, but not ad hoc interpretive ones;
  Claude drafts prose from them; I finalize. Claude adds only the sinews that string
  my bullets into complete sentences, without editorializing on my behalf: no new claims, interpretations, hedges,
  or emphasis. (e.g., on the gen-div textbook box.)
- Conclusions, Abstract, and title are mine, written last. Claude offers brainstorms, not finished prose.
- Methods text must match the code: before drafting a methods claim (defaults, formats, what a function accepts),
  check it against the code. Where text and code disagree and it's clear which is right, align them on the fly and
  say so. If the fix needs code work, or it's unclear which side is right, ask me (or, mid-draft, leave a DETH note).
- Equations, code, or method details that belong to a coauthor's tool come from that coauthor. Never reconstruct
  them from memory; leave a labelled placeholder and a to-do entry. (e.g., on the lovebirds ms: the BILBI
  observation-pair equations, to come from Hoskins and Ware.)
- Don't invent ms structure (a new table, figure, or section) on the fly; propose it as an inline flag. (e.g., on the
  lovebirds ms: I asked where a "Table 1" had come from.)
- Conceptual figures must not look AI-made: I don't want my work to have formatting that makes it look like
  throwaway AI diagrams and images, because I put thought and care into every aspect.
- I write and send coauthor emails or other communications; don't draft one unless I ask you to.

# workflow order
The order depends on where the ms stands when drafting with Claude starts. Confirm it for each ms.
- **Analyses already in hand**: figures, captions, and supplement first (the figures tell the story, and the text
  follows them); then Intro, Methods, Results, and Discussion, walked section by section with me. (e.g., on the
  gen-div box.)
- **Analyses still to be scoped or built** (a new ms, or new analyses): the Intro and the parts of the Methods that
  don't depend on the analyses may already be written, or come first. The analyses are then scoped and built with
  Claude (see "analysis before drafting"), their figures follow, and the Results and Discussion are drafted from
  those. (e.g., on the lovebirds ms: the Intro and Methods were drafted before the analyses were decided.)
- Either way, Conclusions, then Abstract, then title come last (mine).

# the running to-do file
- One per ms, e.g. `manuscript/TODO_ms.md` (or the repo's `TODO.md` for a small project), holding all to-dos,
  including code-level critiques, organized under subheadings.
- The top of the file always holds the current state and a "next session" block, so Claude or I can pick up cold.
  This is the home for project status: Claude's memory files only point to it, rather than keeping their own status
  copy. (e.g., on the gen-div box, status had drifted into Claude's memory while `TODO.md` had no top block.)
- Sections by milestone, nearest first: next session, before coauthors, before submission, after submission. Within
  each, group items by topic (e.g., text by ms section, analyses, code, figures). Below the milestones go the
  standing sections, which belong to no one milestone: "decisions" (see below), then three holding sections: "future-work ideas", "parked text", "reading notes". (e.g., on the gen-div box: "BACKLOG (after
  the initial box draft is sent out)" and "Paper version" as the future-work section.)
- When I say to move cut text "to memory", park it verbatim in "parked text" or "future-work ideas", with the date and
  why it was cut. It goes in the to-do file, not in Claude's memory files. (Other things I ask Claude to remember,
  such as preferences, still go in Claude's memory.)
- When the file gets long, prune it to open items, but only after my OK; keep a pre-prune copy and say where it is.
- "Reading notes": when I read papers for the ms, log each one's bib key, what it shows, how it bears on the ms's
  results, and any to-do it raises.
- Mark items that need my decision before code, analyses, or text change with `(D)`, and keep a "decisions" section
  that records each settled choice with a one-line rationale, so it doesn't get relitigated. (e.g., on the lovebirds
  ms: section 0 of `pub/ms_todo.md`.)
- Put the grep commands for the ms's note markers near the top (e.g., `grep -n 'DETH:' <ms>.tex`).

# notes for me in the manuscript
- Anything that needs my action gets a yellow highlight with my initials: `\hl{[DETH: ...]}`. Never `DREW`; I grep
  for `DETH`. Number and citation placeholders follow latex-ms (`\hl{XXX}`, `\hl{[CITE]}`).
- Highlight only what needs action from me, so the compiled PDF reads as my to-do list.
- Notes for coauthors use the same format, with the coauthor's last name in all caps in place of DETH (e.g.,
  `\hl{[SMITH: ...]}`), or `\hl{[COAUTHOR: ...]}` when the note isn't for a specific coauthor.
# editing the draft
- Load latex-ms before any .tex/.bib work, even a one-word caption fix.
- Prose: show the full proposed text in chat (the whole replacement paragraph; old → new for small edits) and wait
  for my OK. Then write it with Edit so I also get the red/green diff. Never write via bash `cp`/`sed` from a
  scratch copy. Anything beyond the approved text needs its own OK.
- **Inline flags in chat drafts**: Claude's questions go right where they apply, as ***[bold-italic notes in square
  brackets]***, not as a numbered list after the draft. I read top to bottom and answer in one pass, in order, so
  keep each note short and self-contained.
- If I ask for clarifying questions before the next draft, ask only about the genuinely ambiguous bits; otherwise
  draft, with inline flags.
- After each round of my edits, re-render the whole section, until I say it's settled (e.g., "write it to LaTeX").
- When new text replaces old draft text, keep anything substantive the new text drops (e.g., a limitations
  paragraph) behind a DETH note.
- **Verbatim means verbatim**: when I speak through a rewrite of a sentence, clause, phrase, or section, stenograph
  it: write it exactly as I said it, correcting only grammar slips and clear logical misspeakings, and name each
  correction. Don't riff, polish, or rephrase unless I ask for ideas or a draft.
- Check for the vim swap file before every write. My `texw` is usually live, with the PDF open in zathura, so every
  saved edit rebuilds and shows up right away (latex-ms covers checking the build).
- Before restructuring a section, propose the new order as readable prose in chat, before touching the .tex.
- When I dictate edits, follow work-mode (wording fidelity, ghost edits, queuing).

# reruns that feed the ms
- Output dirs are mine: never rename or redirect them to dodge stale caches. Warn me and remind me to move the old
  dir to `<name>_OLD` before the rerun, if necessary.
- Variant outputs kept side by side for a comparison (e.g., suffixed file or dir names) are fine, as long as we
  discuss and decide the overall workflow beforehand, and leave notes and a breadcrumb trail (in the to-do file and
  the code's NOTEs) so the losers are easy to clean up once the decision is made. (e.g., on the gen-div box:
  `fig2_cov.png` beside `fig2.png`, and `anal_results_ns3/` beside `anal_results/`.)
- On a fresh project, decide the output and cache layout with me at the start, including how stale caches get
  detected. Bookkeeping that keeps caches straight while settings are in flux (e.g., settings fingerprints in cache
  filenames) is temporary scaffolding: log it in the to-do file and strip it before the code goes to users. (e.g., on
  the lovebirds ms: `MODEL_VERSION`, `LANDSCAPE_TAG`, and `RUN_SUFFIX` in the analysis scripts, slated for removal
  when the analyses become package vignettes.)
- Know where the current outputs live (e.g. the cluster) and don't treat local copies as current.
- A number awaiting a rerun goes in as `\hl{XXX}`, with the rerun logged in the to-do file.
- Give a runtime estimate with every proposed run, and offer a cheaper variant (e.g., fewer species or replicates)
  when it's long; batch long reruns to run overnight. Afterwards, report the actual runtime. (e.g., on the lovebirds
  ms: I asked for the runtime before approving a check; it was estimated at 3-5 min and took about 2 min.)
