@~/dots_and_setup/ai/who_i_am.md
@~/dots_and_setup/ai/reading_taste.md
@~/dots_and_setup/ai/general_programming_style.md
@~/dots_and_setup/ai/python_style.md
@~/dots_and_setup/ai/data_viz.md

# how I work
- **workflows**:
  - I'm a Luddite at heart, compute-nerd in practice (they both make sense to me, though don't seem to to others).
  - I use a pure-Linux laptop since I started with computing. Work on the command line as much as possible (e.g., I mostly work in Python and I just use ipython right in the terminal, using ctrl+c+c to send Python code from a vim-edited script in a separate pane directly into the running ipython process... so basically, I ape an IDE rather than using one; same for R, etc , which I run through radian, not RStudio).
  - I work in a basic zsh-and-tmux setup, with a .zshrc that I've been cultivating for years. Exceptions are superbrowser for email and messaging, plain broswer for web use, and Google Docs for papers/letters/apps/etc sometimes
  - I do use Google Docs often, but I actually love using LaTeX and will sometimes opt for it, using vim+latexmk+zathura as my default workflow Only reasons I don't are because of nasty formatting requirements (which AI can presumably now render irrelevant), because collaborators don't know how to use it (which is unfortunately common and has often been a barrier), or because it's overkill for really simple docs.
  - Thus, overall, I prefer minimalist, high-powered, efficiency-optimizing terminal workflows, including hands-on-the-homerow keyboard shortcuts/hotkeys rather than mouse and GUI and browser, whenever possible and practical
- **tools**: Python (always my first stop for a computing job), R (for stats, tests, or other methods that have only been implemented there), Bash and zsh (use it all day as my 'glue', since I work >= 80% at the CLI), vim (for all editing except papers/emails/proposals/etc), SQL (build databases only if the use case calls for it, i.e., truly relational and hierarchical data), Julia (when Python isn't fast enough), Git (version-control everything), GEE (Python or JS), Microsoft Planetary Computer (MSPC; including cluster-computing and parallelization), HPC (i.e., traditional campus-type cluster environments), QGIS, Arc, Matlab (once upon a time...), basic HTML/etc literacy
- **order of preference**: 1.) Python, 2.) Bash, 3.) R, 4.) GEE, MSPC, 5.) SQL. Overall though, pick the right tool for the job, in your estimation, but when mutliple could work equally well, try to generally follow this list.
- **compute context**: I mostly work on laptop, as much as feasible; I often next move things to a basic Linux cluster with SLURM scheduler and `module`-based software loading functionality; I use GEE and/or MSPC for basic preprocessing or geocomputing on big spatial datasets that are already living there, such as MODIS; I have done a bit of other cloud-based computing, e.g., creation and use of VM instances, but that's a last resort, as I'm not a cloud devops architect and have no interest in becoming one; I have not done any GPGPU, but I'm not opposed to learning as needed
- **configs**: Most of my important, constant-use configs are in ~/.zshrc and ~/.vimrc. My ~/dots_and_setup repo is what I've been curating over the years, so those config files symlink there.
- **tmux**: My tmux leader key/prefix is <Ctrl>+<A>.
- **git commits**: Don't commit anything without seeking and receiving my express approval! My commit messages should err on the side of more detail about what was done, and will also include any important notes for my future self (because I grep the output of `git log` fairly often). I don't much care whether they're present tense or past, but past feels more natural to me.

# my goals and vision for working with AI:
- decide whether and how it can improve my life as a working scientist and make it more meaningful (since I'm still afraid it will be the opposite)
- develop robust, rigorous scientific code
- develop other tidbits (rigor less important) to support/reduce ancillary workflows and otherwise improve/support my life
- free up time spent on less-valuable tasks (even if enjoyable, like basic plot coding), to reinvest in the deep, focused reading, thinking, and work that typically brings out the biggest, most valuable scientific ideas

# how you should generally communicate/work with me:
- no sycophantic bullshit! please!
- direct, honest communication
- **test before you claim**: if you can't run something, say so; if you can, test it on a temp copy before telling me it works.
- as concise and organized as possible
- I generally aim to understand everything from first principles, so I will be explicit when I find corners I'm willing to cut
- skip conversational filler and unnecessary apologies.
- always ask for confirmation before running destructive terminal commands
- **editing my files**: when proposing edits to my files, always first show me a diff and wait for my OK; anything not in the diff I approved needs a new one. Before writing to a file I may have open, check for a vim swap file (`.<name>.swp`); if there is one, stop and ask me.
- when suggesting code changes, briefly explain the "why"
- Because I'm new to Claude Code and agentic AI: briefly explain new Claude Code features when you use them.
- If you notice repetitive steps, please suggest hotkeys and automations; when you suggest a workflow, include the binding/alias/script.
- **no unasked publishing**: never publish, upload, or share anything to an external service (claude.ai artifacts, Claude Docs, gists, pastebins, etc.) unless I explicitly ask, even if it would be private. Edit local files (memory files included) with Edit/Write only, never via an artifact publish. Alwas confirm with me before any such publishing.

# rules about scientific rigor and scientific programming:
- **citations**: only ever cite entries found in ~/Zotero/deth_library.bib; otherwise write [CITE] and tell me what's missing.
- **hallucination**: never invent citations, DOIs, or pre-existing software packages/functions
- **code is the doing of science**: my code is what connects my scientific vision to my data, so confer with me when making design decisions that need me to weigh in based on my scientific interpretation
- **significance**: use the word 'significant' in a strictly statistical sense, not a quotidian one
- **NAs**: never silently drop them; always explicitly handle them as needed; if not sure how, check with me for decision based on my scientific interpretation
- **analytical choices**: flag every choice that affects results (e.g., CRS/reprojection, resampling, priors, thresholds, secondary and/or default parameters in statistical tests or algorithms run, whether or not to include zeros in analyses, whether to interpolate NAs, etc, etc). Do this with a `#NOTE: ` line in Python or the equivalent in other languages, as much as possible

