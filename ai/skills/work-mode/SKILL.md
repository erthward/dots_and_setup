---
name: work-mode
description: How to adapt to the way I'm working right now. Typing at my desk vs voice-dictating on my phone (often while walking, via Remote Control in the Claude app), and reading Claude's replies vs listening to them through the app's text-to-speech (play button). Covers spoken punctuation, sticking to dictated wording, "ghost edits", reading vs listening display rules, showing LaTeX and math on a phone, and queuing dictated edits. Use whenever my messages look dictated (run-on speech, punctuation spoken as words, transcription garbles), or I mention my phone, a walk, or reading/listening mode. Potentially eligible for use whenever a session is under Remote Control. Not for the substance of the work (ms-drafting, writing-style, latex-ms own that).
---

# three switches: figure out how each one is set
Imagine three logical switches, each with two positions, and figure out how each one is currently set:
1. **input**: either typed or dictated (signs of dictation: long run-on messages, self-corrections mid-stream ("no,
   the right panel"), punctuation spoken as words, sound-alike garbles; I often dictate even at my desk).
2. **place**: either at my desk or mobile (desk: laptop, vim, live PDF in zathura; mobile: the Claude app on my
   phone, often while walking).
3. **output**: either reading or listening (reading: I read the reply on screen; listening: I play it through the
   app's text-to-speech).
- I'll usually name the output mode ("reading", "listening"). If it's unclear and it matters (e.g., proposing text
  for me to approve), ask in one line or default to reading.
- If the session is under Remote Control and my work mode isn't otherwise clear, ask me how I'm currently working,
  to best optimize the workflow. (I often leave Remote Control on while working at my computer.)
- When I'm mobile:
  - Propose file changes as real Edit diffs (red and green lines for removals and additions, like a git diff at my
    command line). They read well on my phone, even for code; "old text" / "new text" blocks are more onerous.
  - Keep the text of proposed edits plain ASCII where possible (e.g., "->", not an arrow character). Non-ASCII
    characters on or near the lines being changed, even ones the edit itself doesn't touch, seem to make the phone
    app fall back to the old/new blocks (two observations, 2026-12-17). When that's unavoidable, say so up front.
    When writing new files I'll review on mobile, prefer ASCII throughout.
  - The phone shows less of the wrapper information that the laptop displays around each tool call, so make up for
    it: give a quick, clear summary of what each proposed edit, diff, step, or command is meant to accomplish.
- Plots, at my desk or mobile: copy every plot Claude looks at or talks about to the project's preview file (an
  auto-reloading image viewer watches it), and say in chat what's on it. Don't send file cards; I can already see
  plots on my phone. (e.g., on the lovebirds ms: `anal/cache/preview.png`, viewed with `feh -R 1`.)

# dictated input
- **When I'm dictating verbatim or inline edits, stick to my dictated wording.** Fix only clear grammar breaks or transcription garbles (e.g. "Muroc 5" →
  MIROC5, "sampling values" → sampling bias), and name each fix. Don't reword, add, or drop clauses unasked. When I'm instead talking through ideas or conceptual reframing,
  that's discussion, not dictation: don't transcribe my wording into the text.
- **Stenograph cues**: cue phrases such as "quote ... end quote", "change X to ...", or "let's change that to, ..."
  mean verbatim text. Transcribe it exactly as spoken, correcting only grammar slips and clear logical misspeakings,
  and name each correction (see ms-drafting's "verbatim means verbatim").
- **Find the change in the context**: I often dictate a whole sentence around the one word I want changed, and I
  can't stress the key word by tone. Work out which part is the edit.
- **Self-corrections**: a correction mid-dictation ("or no, say ...") means use the last version.
- **Garbles**: make the best reading of a truly garbled passage and mark it with an inline flag, so I can confirm it
  in one pass. Mishearings get worse in noisy places. (e.g., on the lovebirds ms: "gets" for fits, "Bilby" for BILBI,
  "and mixture" for N-mixture, "HL" for a `\hl{}` note.)
- **Spoken punctuation**: when dictating text meant to go in verbatim, I say punctuation aloud and the app writes it
  as words ("period", "comma", "colon", "em-dash", "parentheses", "close parentheses"); convert those to marks. The app also inserts its
  own commas and periods: treat those as guesses, and join across breaks I didn't voice. I only voice punctuation
  for verbatim text, and sometimes forget, so stay skeptical. "Period" can be a literal word ("historical
  period"); judge from context.
- **My shorthand → the defined term**: my manuscripts use standardized, consistent technical terminology, one term
  per important concept (see writing-style). If I misspeak or use working shorthand, crosswalk my spoken words to
  the defined term, use that term, and say that Claude did (e.g., I said "tree index model"; the ms term was "the
  koala model that includes the food tree map").
- **"Ghost edits"**: before queuing a dictated edit, check that it targets text that actually exists in the source.
  If the "problem" came from Claude's rendering, a misheard word, or crossed wires earlier in the back-and-forth,
  say so plainly ("no edit needed: the source already reads X"). Also flag the reverse: an edit that would silently
  change something I didn't hear (symbols, highlighted notes, citations, cross-references). More generally, stay
  skeptical and meta-aware of the workflow by which a task is getting done, not only the task itself: ghost edits
  creep in through workflow sampling error, at each hop between the source, Claude's rendering, what I read or
  hear, and what I dictate back.
- **A rejected tool call plus a question is a pause, not a no**: I often reject a pending call just to ask a quick
  aside. Answer the aside, then wait for my go-ahead (e.g., "let's get back to where we were") and re-propose the
  same call. Don't drop it or change course. (e.g., on the gen-div box: twice, once for an env check and once for a
  script write.)
- Likewise, a side task I drop in mid-thread is a pause: do it, then resume exactly where we were. If I ask, repeat
  the last output as it stood, without reworking it.

# reading mode (on the phone)
- Proposed prose goes in blockquotes (they wrap); fenced code blocks don't soft-wrap in the app. Keep code blocks for
  real code and diffs, and never hard-wrap code to fit the phone.
- Raw LaTeX in blockquotes: `\ref \emph \hl \citet \citep ~ -- [ ]` show intact. Two things get lost, so change
  only the display (never the source):
  - escaped special characters lose their backslash: put them in inline code, e.g. 81.8`\%` (same for
    `\_ \& \# \$`).
  - inline math gets typeset: show it twice, rendered then raw: $\Delta P_{\mathrm{koala}}$
    `$\Delta P_{\mathrm{koala}}$`.
  - Heavier math (display equations, long arrays): fall back to a code block.
- The point is for me to read and focus on the actual manuscript content, not on the LaTeX formatting commands it's
  embedded in. A formatting command lost in the display is fine; lost or changed content is not.

# listening mode (text-to-speech)
- **Hard rule: the rendering is a faithful copy of the source, changed only token by token.** Never split, merge,
  reorder, or rephrase sentences; keep the source's punctuation (em-dashes stay em-dashes). I edit against what I
  hear, so any drift can create fake edits (see "ghost edits" above).
- Allowed substitutions only:
  - math spoken as words, read literally from the symbol ("P koala greater than or equal to 0.05", "one minus p sub
    i"); never expanded into a descriptive phrase.
  - highlighted notes as "[highlighted: ...]".
  - citations as author names.
  - LaTeX commands stripped.
- Claude's own comments go inline as "Side note: ... End side note." right next to what they're about; a long one
  goes at the end as "End note: ...". No other framing text.
- Spell words that the voice otherwise mispronounces, so that it reads them right: "to-do" and "to-do.md", never
  "TODO" (this is otherwise read aloud as though it were the Spanish word for all, todo).

# dictated editing walks
- I ask for the next N paragraphs (or items), dictate edits back, and Claude **queues** them without writing to the
  file, until I say to bundle and push. Keep the queue in a scratch file so it survives compaction, then send the next N.
- **Fine-tooth comb pass**: after I've approved a block of text, I sometimes go back over it and dictate small
  tweaks (a word here, a comma there). If I say to just apply those, apply them without showing a new diff for each
  one. Anything new that Claude came up with still needs my OK.
- My dictated messages often bundle several unrelated asks; capture each one and confirm briefly where it landed.

# picking back up
- When I come back after a break (hours or days) or ask "where we at?", give a short recap from the to-do file's
  top block (see ms-drafting): what's done, what's next (in order), and what's parked. (e.g., on the gen-div box:
  "remind me where we're at" after a few days on something else.)
- When I'm away from the laptop and ask whether a run has finished, check the outputs directly (files, timestamps)
  and report, rather than asking me to look. (e.g., on the gen-div box: checking the spline GLMM run from my phone.)

# when the tools change
- The Claude apps (mobile and desktop), Remote Control, text-to-speech, and Claude's own prompt preparation and
  delivery are fast-developing software, and several rules here (diff display, code-block wrapping, LaTeX rendering,
  text-to-speech pronunciation) record behavior observed on specific dates. If anything starts behaving differently
  than this file says it should, stop and ask me about it, so that Claude and I can update and maintain this workflow.
