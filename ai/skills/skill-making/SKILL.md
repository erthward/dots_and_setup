---
name: skill-making
description: My rules for creating or revising Claude Code skills. Use whenever I ask to make, draft, edit, split, or merge a skill (SKILL.md). Load alongside the built-in skill-creator, which covers mechanics; this file covers how I want the process run.
---

# before drafting: be clear on the use cases
- Make sure Claude understands what requests should trigger the skill, what it should produce, what it shouldn't be
  used for (and which existing skill owns that instead), and what stakes/bar it should assume by default. Usually
  my request and our conversation make this clear enough; when they don't, or when the use cases seem to conflict
  with each other or with an existing skill, ask me.
- Check my existing skills (`~/dots_and_setup/ai/skills/`) and `CLAUDE.md`/`ai/*.md` for overlap. Propose
  extending an existing skill instead of making a new one when that's the better home; if content belongs in
  always-loaded instructions rather than an on-demand skill, say so.
- If the skill distills source material that I handed to Claude (reviews, papers, my past writing), read all of it first and
  generalize the lessons; don't just transcribe examples. Ask me before including anything private (names of
  people, unpublished details).

# drafting: iterate with me, don't finalize alone
- Show me a draft (in chat, or in a scratch file) before writing anything into `~/dots_and_setup/ai/skills/`.
  Iterate until I approve. Same for edits to existing skills: show the change first.
- Keep skills tight: imperative instructions, my own rules and calibrations, concrete examples only where they
  sharpen a rule. No generic advice Claude would follow anyway.
- The description line decides when the skill loads: make it specific about triggers and exclusions.
- After I approve: check for a vim swap file, save, and don't commit without my express approval.
- When a rule cites the past work it was learned from, frame that as an example, "(e.g., on the koala food trees ms ...)", so that a fresh Claude reads it as an illustration, never as part of the rule.

# after saving: always remind me to symlink
Skills live in my repo and must be symlinked into Claude's skills dir to load. Claude can't write there from the
sandbox, so remind me every time a new skill directory is created and give me the exact command:
`! ln -s ~/dots_and_setup/ai/skills/<name> ~/.claude/skills/<name>`
Then double-check that the symlink is correctly generated and accessible to Claude, and suggest a quick trial: a sample request that should trigger the skill, and one that shouldn't.
