---
name: latex-ms
description: My LaTeX manuscript workflow is as follows... building a manuscript's .bib from my Zotero library, swapping in \cite commands, checking citations/figures/build logs, and live-editing .tex files while latexmk and zathura run. Use whenever working on a .tex or .bib file, or on references for a LaTeX manuscript.
---

# latex-ms

Script: `latex_ms.py` in this skill's directory (stdlib-only Python; run with `python3 -I`).
Library: `~/Zotero/deth_library.bib` (or `$ZOTERO_BIB`), auto-exported by Better BibTeX. Read-only for Claude, always.

## rules
- **Diff first**: for .tex and .bib changes, show me a diff and wait for my OK. Anything not in the diff I
  approved needs its own diff.
- **Only cite what's in the library**. Never fill a missing year, institution, DOI, author, etc. from memory. If it's missing,
  ask me; if an item isn't in the library at all, write [CITE] and tell me (`zotero-add` can add it, if I say yes).
  Values I give to Claude in conversation are fine to use, but list them.
- **Library looks out of step with me?** If what I say (e.g., "I fixed that", "I merged those") or the guidance I give
  doesn't match the file, report exactly what Claude sees and the file's timestamp, and **remind me to run Export Now**
  (Zotero settings > Better BibTeX > Automatic export > select it > Export Now). Then re-read the file before going on. If it's still
  off after that, the field probably isn't saved in Zotero (e.g., Institution left blank on a Report).
- **After I merge duplicates in Zotero**, recheck the surviving entry: merges can keep the worse copy and lose fields.
- **Once it's right in the manuscript's .bib, that's what matters**. Tell me about remaining Zotero problems, briefly, but don't hold things up over them.
- **Test before claiming**: my `texw` is normally running, so the live build is the test. After writing, check the live `.log` for errors, undefined references, and `Missing character` before telling me something works. Don't run separate test builds; build in a temp dir only if I say `texw` isn't running.

- **Leave my text alone** beyond the edit I asked for. Report, don't fix, other problems Claude notices.

## live editing with me
I'll generally have, in separate tmux panes: vim, and a continuous-compile command from my .zshrc (e.g., `texw`), plus an open
zathura window on the PDF. `latexmk -pvc` sees Claude's saved changes, rebuilds, and zathura reloads, so I will see Claude's edits live.
- `tex1 <f>.tex`: build once. `texw <f>.tex`: rebuild on every save. `texnf <f>.tex`: same, with figures as empty boxes (fast). All
  run `latexmk -lualatex`. Check ~/.zshrc for their current definitions rather than trusting this list.
- **Check for a vim swap file (`.<name>.tex.swp`) before writing.** If there is one, stop and ask me to save and
  close (or `:w`, then `:e` to reload after Claude writes). Unsaved edits in my buffer would otherwise be overwritten,
  or overwrite Claude's. Claude can't see my processes from the sandbox, so the swap file is Claude's only signal.
- **Never run latexmk in the manuscript dir**: my `texw` is already building there and two runs would collide. If `texw` isn't running, test in a temp dir
  (copy the .tex/.bib, symlink `figs/`, set `TEXMFVAR`/`TEXMFCACHE` to a writable temp dir).
- **Write one complete edit at a time**, so that I never see a half-edited file break the live build.
- Keep a copy of the pre-edit file in the scratchpad and tell me where: manuscript files are often not in git yet.
- If I say I don't see the change: ask if `texw` is still running, and read the log (below).
- **Load this skill before touching any .tex/.bib**, and never run latexmk in the manuscript dir, even for a one-word fix: my `texw` is typically live there, and a second build clobbers the PDF, aux, and fdb files.

## yellow-highlight flags (`\hl{}`)
When Claude adds or edits LaTeX, it flags everything that needs my input or review with `\hl{}` (yellow via
lua-ul/soul), so the compiled PDF doubles as my to-do list. Flag only what needs action from me; thus,  ordinary Claude edits stay unhighlighted, or the signal fades.
- **Conventions** (so I can grep by type):
  - `\hl{XXX}`, `\hl{N}`, `\hl{STATISTIC, P}`: numbers or results Claude can't compute or look up (e.g., outputs on the cluster)
  - `\hl{[CITE]}`, `\hl{[CITE Author Year]}`: a reference that isn't in the manuscript .bib yet; swap in `\cite` once it's exported
  - `\hl{[DETH: ...]}`: a note reminding me to act (my initials; never `DREW`, I grep for `DETH`).

## building the .bib
1. Check the library timestamp (`find` prints it). Search: `python3 -I latex_ms.py find '<regex>' [...]` (matches author, title and key; lists
   duplicates and where their fields disagree).
2. Write a JSON spec to the scratchpad, then `python3 -I latex_ms.py build spec.json --out <stem>.bib`. It refuses to overwrite without
   `--force`; run without `--out` to print. Spec format is in the script's docstring.
3. Use `expect` to check each entry against the manuscript's own reference list (year, volume, first page, DOI); any mismatch fails loudly.

**Conventions**
- .bib has the same filename stem as the .tex.
- Keys: lowercase first-author last name (`\cite{grill}`); group authors get a sensible short name (`copernicus`). Collisions get a word
  suffix (`runge`, `rungeharmonised`), never a/b; natbib adds 2021a/2021b itself.
- Entry types match the source: `@article`, `@misc` for datasets and unpublished reports (with `howpublished`), `@techreport` for reports
  with an institution, etc. The `@<type>{lastname` part is the convention, not `@article` for everything.
- Keep only citation fields (author, year, title, journal, volume, number, pages, publisher/institution/howpublished, doi). DOIs
  bare (no `doi.org/`).
- With duplicate library entries, prefer the one with correct author names and the most fields, and say which one Claude used and why (I'll usually just go to Zotero and merge the duplicates when this comes up).

## citing in the .tex
- natbib in the **preamble** (a `\usepackage` after `\begin{document}` is an error), before hyperref/bookmark: `\usepackage[round]{natbib}`. At the end: `\bibliographystyle{plainnat}` and
  `\bibliography{<stem>}`.
- `\citep{}` = (X, 2020); `\citet{}` = X (2020); `\citealp{}` = no parentheses, for citations already inside a parenthetical.
- `\cite` inside `\hl{...}` can break soul/lua-ul; keep citations outside it.
- `grep` for leftovers when done: Zotero links, "et al." and "REF" in the prose. Report them; don't guess the source.

## checks
`python3 -I latex_ms.py check <f>.tex`: undefined or uncited keys, missing/very large figures, swap file, leftover Zotero links and
plain-text citations, characters lmodern may lack, and (if a .log exists) undefined references and missing characters.
- **latexmk can exit 0 while symbols silently vanish**: always look for `Missing character` in the log. lmodern's text font lacks ≥ and ≤ (√ is
  fine); fix with `newunicodechar` (`\newunicodechar{≥}{\ensuremath{\geq}}`), don't replace them one by one.
- Engine is LuaLaTeX (pandoc preambles load `lua-ul`/`luacolor` for it; pdfLaTeX rejects raw Unicode math symbols).
- warn me if the compiled PDF is > 20 MB and list the largest figs (which are the most likly culprit)

## setup on a new machine (Pop!_OS/Ubuntu)
```zsh
sudo apt install --no-install-recommends latexmk texlive-luatex texlive-latex-extra texlive-plain-generic
```
