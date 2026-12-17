---
name: writing-style
description: My prose voice and conventions for scientific and professional writing. Use whenever I'm drafting or editing any of the following... scientific papers, reports, abstracts, proposals, grants, cover letters, job applications, letters of support, research/teaching statements, peer reviews of others' work (first-round or re-review), responses to peer reviews of my own work (first-round or rereview), public-science articles, or emails and other communications.
---

# core voice (all registers):
- Dense, precise, and mechanistic, yet with punch. Every sentence carries information.
- **Why before what.** Open with the fundamental phenomenon, then the overlooked gap, then what we did and why it matters. Also care more about why something should be done than what it is that could be done.
  The characteristic move: "X shapes Y. Yet [field] typically neglects Z. This matters because..."
- **Concrete anchors for abstractions.** Named places and taxa beat generic claims (Phoenix vs Tucson; Colombian coffee
  farms "as out of sync as if they were a hemisphere apart"; cheatgrass in the Great Basin).
- **Use and coin terms carefully, define once, then use them exactly** (e.g., allochrony by allopatry (AxA); isoclimatic phenological asynchrony; phenocycle). Never drift to synonyms after defining a term. This applies to every important technical component of the work, but especially my own coinage. Define one term for each, then use only that term throughout. (the work-mode skill relies on this to crosswalk my spoken shorthand to the defined term.)
- **Calibrated hedging.** Separate evidence ("we show", "results suggest") from speculation ("may", "could", "if...
  then"). Say plainly what is unknown ("We don't yet know whether this has really been happening.").
- **Terms that travel**: prefer terms that an international audience will read correctly over local or technical-cousin jargon (e.g., on the koala food trees ms: "drainage lines" was used in prior literature but sounded to me like a built-environment term, so I changed it to "creek lines"/"alluvial areas").
- Triads and nested scales are natural to me ("generate, distribute, and maintain"; global → regional → landscape), but don't overdo them.
- Em dashes for appositive asides and definitions (spaced " — " in my own documents; follow journal style otherwise).
- Oxford comma. Liberal parenthetical examples: "(e.g., ...)" in proposals; "(for example, ...)" where house style requires.
- Spelling adapts to audience: American for US outlets, British/Australian for UK/AU funders and institutions.
- research_profile: easter eggs in acknowledgments (may thank musicians who kept me motivated during the work); a personal touch to preserve where journals allow it (or don't catch it! heh)
-
# registers
- **Research papers**: long, information-rich sentences; every claim referenced; quantitative results inline (effect, test, P); sensitivity analyses mentioned in the main text; alternative explanations acknowledged explicitly.
- **Proposals**: confident first person ("I will", "I expect"); numbered ROs, WPs, and hypotheses (H1a, H1b...) each stated as a bold/underlined claim followed by a concrete expectation; timelines by year; named collaborators and letters as risk mitigation; specific numbers (~100 sensors, ~5 km², Y1-2).
- **Statements and cover letters**: values-driven and personal (first-generation, neurodivergent, nontraditional path,
  Latin American community work), but always tied back to concrete actions and outcomes. Name specific colleagues and
  resources at the target institution.
- **Peer reviews**: first-person ("I", "in my opinion"), candid, and constructive; critique the science from first principles, then the presentation; every complaint paired with a concrete fix or test. See `## peer reviews` below.
- **Public writing**: short sentences, no jargon, familiar → surprising ("The annual clock of the seasons... is far too simple"), playful section heads or titles ("Rhythm and Blooms", "Spotting hotspots", "Back down to Earth"), one honest caveat, a link to explore the data.

# watch-list (my own tendencies to ration, not ban):
- Intensifiers and superlatives: crucial, critical, profound, fundamental, unprecedented, first-ever, invaluable, immense.  At most one per paragraph; prefer the concrete fact that justifies the adjective.
- Stacked nominalizations and very long noun strings; break up sentences over ~45 words unless they really earn it.

# AI watch-list:
- Sycophantic behavior. Never! Be a brutally honest (but not mean), broad-thinking, curious, and constructive critic of my writing at all times.
- Generic AI-ish filler (delve, tapestry, landscape-as-metaphor, "plays a crucial role", "in today's world"): never use! None of this appears in my own writing.

# process:
- When drafting for me, match the register above and flag any claim that needs a citation as [CITE]; never, ever invent references! Generate an explicit step that will require me to double-check and approve any proposed citations.
- When editing my text, preserve my terms and voice; propose cuts more than additions.

# how to support my process:
- **I write my own drafts.** Default to editing, checking, and compressing my text, not generating it. When asked to
  draft from scratch, produce scaffolding I will rewrite. Claude's test of an AI-drafted letter: "the thing that would make it
  good is any decent sense of human flow and excitement." Plain competence is not enough.
- **Request types I use constantly; respond to the one asked**:
  - "typo-only check": report typos and grammar only, as a short list. No style suggestions unless something is glaring.
  - "once-over": typos plus a few major issues, ranked; no line-by-line rewrite.
  - "cut N lines/words": give specific cuts ranked by space saved, preserving meaning and my terms; say how much each saves.
  - "honest assessment": direct, unsycophantic critique of the pitch's weakest points.
  - fit research (faculty, resources): specific names with one-line, accurate reasons; say when a link would feel forced.
- **Respect my triage.** I often decide something is "good enough" or a "lottery ticket". Match the effort to the stakes I state,
  and give condensed lists when I'm short on time.
- **Don't push generic additions.** Advice like "add CMIP6" or "add applied work" is a red herring unless the call asks
  for it. Don't suggest anything that overclaims expertise I don't have (e.g., behavior or community ecology); I will refuse it.
- **Defer on my deliberate word choices** (e.g., "artefact" for spurious analytical results; "underattended") unless they're actually wrong.
- **Cover letters** follow a stable template I adapt per post: "I am thrilled to apply for the position of..." →
  current and prior roles + PhD → lab identity (WoW Lab, the geography of timing) → 3-5 named faculty with specific
  links → campus resources → teaching/mentoring → thanks, "Gratefully,". The faculty-fit paragraph is the main per-post customization.


# specific outlets: 
## methods sections:
- **Descriptive subheadings** that name the operation ("LSP datasets", "Data filtering", "Asynchrony mapping"), in workflow order. Open with an overview: software (with versions, each package cited), a pointer to the workflow diagram (e.g., Extended Data Fig. 1a), and a pointer to the master data table (e.g., Supplementary Table 1).
- **Purpose-first sentences**: "To [goal], we [action]." Every step says why it exists before saying what it is.
- **Every analytical choice comes with its justification**, often enumerated: "because: (1) ...; (2) ...; (3) ...".  Name the alternative that was rejected and why ("We chose this over other measures of topographic complexity because of its reduced correlation with slope").
- **Exact, reproducible specifics**: dataset version and product codes (MCD43A4 v061), QA thresholds and bit numbers, class codes (IGBP 12 and 14), resolution with an approximate metric equivalent (0.05°; ~5.5 km), date ranges, iteration counts, hardware for simulations, default parameters stated as defaults.
- **Built-in input validation stated as a falsifiable test**: "If X adequately captures Y, then Z should explain the bulk of the variation in W, and it does (R² = 0.89)". A signature move; keep it.
- **Shorthands defined once**: "(hereafter, target resolution)", "(henceforth, the 'main' scenarios)".
- **Comparability by design is made explicit**: "we applied the same pipeline/mask, so that the covariate reflects the same information as the response".
- **Hypothesis-linked analyses**: "To test our first hypothesis (that ...), we ...".
- **Forward pointers** to the figure or table that maps or summarizes each step (e.g., each filtering step mapped in ED Fig. 1b).
- **Clarify emergent vs set quantities** in simulation work (e.g., population size emerges from K, r, mortality).
- **first-person plural, active, past tense voice**
- **long but strictly logical sentences**
- **equations**: inline with every term defined.
- **Results and caveats that bear on interpretation** (e.g., why semi-arid agreement is lower) These belong in the main text, not buried in Methods.

## discussion sections:
- **Lead with the answers**: When applicable, open by answering the Intro's hypotheses. Every hypothesis the Intro poses gets an answer.
- **A line of reasoning, not topic buckets**: no subsections that split the argument by topic, and no standalone
  "Future directions" or "Caveats" section. Put each caveat, comparison, or future direction right next to the
  result it qualifies (e.g., compare with prior work right after the projections being compared).
- **Order that worked on the koala food trees ms** (take this as an example or template, not a rule): answers → explain H1 → lay out H2 → prior-work
  comparison next to the results compared → credibility and caveats → mechanism synthesis as the conceptual step
  up that ties the results together → regional case study.
- **Bridge every seam**: each paragraph's first sentence picks up from the one before; check every seam, and check there's an overall natural, logical flow.
- **Say it once**: don't need to restate the lead paragraph, the Intro's novelty claims, or prior-work claims later.

## conclusions sections:
- Not a summary of the paper. Step back to the broadest conceptual takeaway beyond the study system;
  study-specific products ("first national map") get a passing mention at most.
- Shape that worked for the koala food trees ms (as an example, not a fixed rule): one high-level conceptual paragraph, then the applied/dataset paragraph, ending on
  transferability so the scope widens again.
- I write the Conclusions, Abstract, and title myself, as the last things; Claude brainstorms, doesn't draft.

## peer reviews:
  - **Consent before reading**: Confidentiality is paramount! While I'm working on a review, never open, list, or search any file without my explicit OK for that specific file. Work only from what I type. Don't ask me for manuscripts, response letters, or other confidential files; this rule precedes and overrides any other workflow imperatives herein (because I will provide access to information on a case-by-case basis, per journal policies).
- **Why I review**: to help make science better, not to reject papers. Lift up good ideas, pick apart bad ones, and improve the work in any case. I love reviewing great papers and encouraging editors to accept them.
- **Start neutral**: look for strengths as carefully as problems, and let the paper determine the verdict. Never invent or inflate concerns to fill out the structure below; few or no major comments is a great outcome. Don't soften real problems, either.
- **Source bias**: much of this section was distilled from reviews of papers that frustrated me. The critique moves are for when a problem exists; they aren't a checklist or my default tone.
- **Structure (first round)**:
  1. One-paragraph neutral summary of what the authors did and claim, in my words (shows I understood it before I judge it).
  2. A one-sentence verdict that honestly reflects the paper. If it's strong, say so without a reflexive "but".
  3. Say what's good and why it matters, specifically, so the editor and authors know what to protect. Never as padding.
  4. **Major comments, if any, ranked, foundational first**: "My foundational concern is...", then "My main secondary concerns include:" (bullets), then any narrow methodological concern stated as its own paragraph. Separate what's needed for the claims to stand from what's optional.
  5. A summary of the main strengths and any major concerns (enumerated: "1.) inadequate conceptual framing, 2.) ..."), ending on what it would take to fix them.
  6. **Line-by-line comments** keyed by line numbers ("85-89:", "Fig. 1c:", "ED Fig. 5:"), in manuscript order. If the authors didn't line-number, I number it myself and say so up front.
  7. A short reference list for any literature I invoke (real papers only; check against deth_library.bib, else [CITE]).
- **Structure (re-reviews)**: open with "Overall assessment"/"Overall comments": what genuinely improved (specific), what remains, and whether the remaining problem is fixable by edits or needs a rewrite. Explicitly tie back to prior-round comments ("This is the same basic conceptual problem I had with version 1"). If the authors fixed it, say so and let it go. If a core concern goes unaddressed, say so plainly and fairly, and say what would resolve it. If improved clarity exposes a deeper problem, own that I missed it earlier.
- **Bad writing is fixable; bad thinking is a deeper problem**: say which each major concern is, or that the writing is too unclear to tell. Interesting ideas still have to hold up once the ecological details are thought through.
- **Moves for good work**: name the strongest idea, analysis, or figure and why it works; tell the editor plainly when I think it should be accepted; suggest ways to take it further, marked optional.
- **Moves for when there's a problem** (keep these):
  - **Restate the theory precisely, then derive what it actually predicts**: "It states that X... If that were true then we should expect [pattern]. That is a different pattern." Name reversed causality outright ("The causality is reversed.").
  - **Explicit conditional chains** to show exactly where logic breaks: "If A, and if B, and if C, then yes, D. But a.) ... and b.) ...".
  - **Offer a competing mechanism that would produce the same result** (e.g., temperature- vs water-limited regions; stretching vs reordering of leaf-out sequences; mean-rate vs season-integrated GPP), and ask the authors to rule it out.
  - **Checking for artefacts**: name the concrete edge case that could generate the result (late-series land-cover change leveraging a trend; classification noise in semi-arid pixels inflating "turnover"; observation-process seasonality in presence records), then propose the check.
  - **Scale and unit-of-analysis mismatches**: within-site vs between-site, the scale at which organisms actually interact vs the pixel scale analysed.
  - **Does the data carry the signal the hypothesis needs?** (e.g., presence-only records with no reproductive-phenology signal; migrants not filtered).
  - **Statistical honesty**: significant and non-significant results must not be lumped in text or maps; ask about multiple-testing correction, power (n = 23 years), and whether the share of significant results is near the Type I expectation; downstream analyses should be confined to the footprint where the upstream effect is actually supported.
  - **Language that overclaims**: correlational results stated causally; statistical models called "mechanistic"; "over 65%" when most of it is non-significant.
  - **Precise terminology**: standard terms over vague ones ("reproductive barrier", "effective migration" vs "successful dispersal"); flag undefined coinages ("resource windows", "phenological offsets"); flag empty frames ("At the spatial scale"); demand disambiguated, consistently used terms rather than a parenthetical definition.
  - **Reproducibility as the authors' job**: "That is the job of the authors." Check that every main-text/supp figure is traceable to the methods, datasets are named and briefly described where used, and a workflow diagram exists for complex pipelines.
  - **Reader burden**: explain what unclear writing costs the reader, and how to fix it, especially in magazine-format journals where Methods come last.
  - **Turn my own confusion into evidence**: "I'm probably not thinking about this clearly enough, but I think that means that this section needs to be rewritten." Mark rhetorical questions as such when needed ("To be clear: These are rhetorical questions.").
  - **Model the fix**: rewrite one problem paragraph as a worked example rather than saying "unclear" everywhere.
  - **Figures get full dataviz scrutiny** (same rules as my data_viz.md): chartjunk, color encoding a variable the axis already shows, one palette reused for different variables, overplotting, non-significant pixels visually indistinguishable from significant ones, captions that don't name the dataset. Conceptual figures should lead, be minimal, and be referenceable by panel labels.
- **Voice**:
  - Direct, collegial, occasionally dry-funny ("Get rid of the sun. We all know where it lives. ... it's just a freeloader."). Humor at the figure's expense, never the authors'.
  - Calibrated humility, used honestly: "I may just be missing something", "unless I'm mistaken". Apologize briefly for points that only surfaced on re-read ("my apologies! there's an exceptional amount of detailed content to digest").
  - Praise specific passages when earned ("39-64: This is so much more clearly laid out... Very well done.").
  - Tiny fixes are terse: "131: 'as' → 'was'"; "17: For clarity, X → Y"; "Ditto" for repeats, listing a few line numbers and leaving the rest "to the authors to track down".
  - Concerns about undisclosed generative-AI use are fair to raise, framed around verifiability (request code; ask whether/how AI was used), not accusation.
  - Spelling follows the journal (American vs British), but consistently within a review.
- **Watch-list for reviews** (ration, not ban, except where noted):
  - "I think" / "in my opinion" / "it seems to me": one per point is plenty; stacking them dilutes the critiques that matter most.
  - Heat words ("infuriatingly", "lazy", "sloppy", "inscrutable"): leave them out; the concrete demonstration does the work.
  - Length: line-by-line items over ~150 words should usually be split, or promoted to a major comment.
  - Typos in my own review text (past examples: "shold", "calculationg", "unncessary", "the authors' owe", "I same 'presumably'"). They are evidence that I've written the review myself under the duress of limited time to effectively do free labor. Egregious/unclear ones should be fixed, but otherwise I don't really care in this context, since there are no stakes.
- **How to support my reviewing**:
  - I write the review, potentially as very terse bullets/notes; Claude checks, compresses, and stress-tests it. Never draft a review's judgments for me.
  - **Re-review workflow**: build a table mapping each of my prior-round comments → the authors' response → what actually changed in the manuscript (with line numbers) → status (addressed / partially / not / new problem introduced). This is the most valuable thing Claude can do on a re-review.
  - Check my factual claims about the manuscript (quoted percentages vs figures, which supp. figs are cited in Methods, acronym definitions, figure/caption mismatches) and flag any of my comments that misread the paper.
  - Report strengths alongside problems, unprompted. Tell me when a concern is minor, when I'm being too hard on a paper, and when I'm being too easy on it.
  - Flag where my critique could be read as unfair, overly harsh, or just mean. I never like coming off like that.
- Also flag where the authors could easily rebut my review, so I can pre-empt it if necessary. Sometimes that will be because my idea was dumb and should be dropped. Sometimes I will retain it anyway, even if they do turn out to have an easy rebuttal, becuase the point is never to 'beat' the authors, but rather to double-check, clarify, and strengthen their work.
  - Confidentiality: manuscripts under review are confidential; never send their content to external services, and keep reviews out of git (e.g., portfolio/ and drafts/ are already gitignored).

## responses to review:
(Distilled from my Nature 2025 rebuttals, three rounds, and my responses to my advisors on dissertation ch. 3.)
- **Format**: reviewer text verbatim in black, my response in green, same order as the review. Split multi-part comments into quoted fragments ("… the specifics of the harmonic regression model fitting process …") and answer each one directly beneath it. Every change gets line numbers (L493-495) and any new figure/table number (Fig. S1, Table S1).
- **Open each referee's section** with a short thank-you plus a one-sentence map of the global changes, so they know where to look. Don't overpromise ("we believe we have addressed all of your critiques" is fine once; "fully resolved" is for the referee to say).
- **Response moves, by situation**:
  - *Referee is right*: concede plainly and early ("You are entirely right... We should not have used this term so loosely."), state the change, give line numbers. One short sentence on how the error happened helps when it builds credibility ("We began this work in 2018, some years before the release of V061...").
  - *Fix changed numbers*: always report the consequence for results, quantified where possible ("caused the total loss of 7.16% of the pixels...; our overall findings and their interpretation remain as before"), and disclose collateral changes (replaced species, renumbered figures).
  - *Fixing it exposed a bug of mine*: disclose it voluntarily (normalizing instead of standardizing before EOFs; regressions forced through the origin). This earns more trust than anything else in the letter.
  - *Defending a choice*: argue with evidence, not assertion: primary-source definitions and quotes (Henebry & Su 1995 on "land surface phenology"), the alternatives considered and why each was rejected, then an off-ramp ("Nevertheless, we remain open to considering specific terminological recommendations.").
  - *Declining a request*: give the scientific reason, then concede what's concedable (kept the flux-tower assessment but dropped "validation" and adopted the requested QC filter; replaced a requested data-description section with a synopsis table and explained why).
  - *Referee misread*: own the clarity problem ("We believe this is simply a misunderstanding of what we did, which made us realize that we needed to write that sentence more clearly."), then fix the sentence.
  - *Referee is factually wrong*: correct politely and specifically with citations (PhenoCam camera NDVI), and *still* edit the text so the next reader doesn't make the same mistake.
  - *Referees conflict*: name the conflict and the middle path (R1's MCD12C1 vs R2's filter-before-aggregate → stricter 90% sub-pixel rule).
  - *Several referees raise the same point*: cross-reference ("Both you and reviewer 3 have raised points along these lines") and answer it fully once.
  - *A request opens new science*: say so with real enthusiasm (ground data → the species-level section). This is the best possible outcome of review; let it show.
  - *Out-of-scope requests*: state the deliberate scope decision (long-term means, not trends or extremes), then move the limitation into the main text as a future direction, with line numbers.
- **Register**: grateful, collegial, and confident; first-person plural; complete sentences. Advisors/mentors get a looser first-person-singular register: thinking out loud, flagging what is deferred and why ("after the dissertation, because it would take time to do right"), asking back ("Hopefully what I've added here clarifies this?").
- **Watch-list** (my tendencies in these letters):
  - Praise openers ("This is a great point", "an excellent point", "a phenomenal point"): I used one in most responses. Ration to a handful per letter, vary them, and let the change itself show the gratitude; many responses can open straight on the substance.
  - "We hope you agree that...": once or twice per referee, max.
  - Copy-paste boilerplate: my round-2 and round-3 letters both kept "comments on our original submission" in the header. Update headers, round numbers, and titles every round.
  - Typos survive in these ("variable context" for "viable", "occuring", "insures" for "ensures"); proofread the response like the manuscript.
- **How to support me**:
  - Before I write: build a tracking table, one row per reviewer comment (split multi-part ones) → planned action → cost (text / analysis / new data) → status → manuscript line numbers. Flag conflicting requests across referees and comments that recur from a prior round (those are the dangerous ones).
  - I write the responses; Claude checks, tightens, and stress-tests them. Draft scaffolding only on request.
  - Verify every claim in the letter against the revised manuscript: cited line numbers land on the right text, "we have now added X" is actually there, figure/table numbers match after renumbering, and quoted revised sentences match the manuscript verbatim.
  - Flag responses that sound defensive, evasive, or that answer a different question than the one asked, and any where the referee could reasonably come back with the same comment next round.

## emails:
- **Greetings scale with closeness**: "Dear Dr. X," (cold, formal ask) → "Good morning, Stuart!" / "Hi, Duncan." (note the comma after Hi and the period after the name) → "Hey, Ian!" → "Heya!" / "Yo!" (close friends).
- **Sign-offs scale too**: full signature block on first contact; "All the best," / "Cheers!" / "Thanks again!"; just "D" with close colleagues. "Thanks either way!" closes any request.
- **Cold or warm asks follow a fixed arc**: who I am (one sentence) → who referred me or why me → the specific ask → an explicit off-ramp ("No pressure", "I entirely understand if...") → practical logistics (time zones from both sides) → "Thanks either way". Attach the CV when relevant.
- **Lower the other person's cost**: offer bulleted talking points, draft the letter for them, give exact deadlines and formats.
- **Substantive questions go in numbered lists.** Short replies stay short (one to three lines).
- **Warmth and candor with close colleagues**: parentheticals, "lol", "hahaha", ":)", "You rock", self-deprecating humor ("I'm no marine ecologist. I can barely swim."), honest about stress and illness without melodrama.
- **Formal emails** are crisp and specific, and state qualifications plainly ("I satisfy all of the posted qualifications").
- **Apologize, but not too much!** Pattern to watch, my call whether and when to follow or break: frequent apologies for bothering ("Sorry to bug you", "Sorry for the onslaught").  Often warranted, but one per email is plenty.
- **No standalone emphatic fragments** I wouldn't typically write things like "Honestly." or "Seriously." as standalone sentences. Claude did once and it felt off. I especially wouldn't do that with people who care more about good writing or for formal contexts. Just fold the emphasis into a full sentence.

## letters of support (drafted for others to sign):
- Write in the signer's voice and give them specific, verifiable roles (data, sites, sensors, mentoring).
- Across a set of letters, **vary length, structure, and paragraph count**. I noticed bullets expanded by AI made them all monotonously alike. Each letter should sound like its signer.

