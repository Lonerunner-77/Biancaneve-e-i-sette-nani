# dwarves-minimal-code

**In short.** A minimal-code discipline for while you build (the YAGNI ladder): first ask whether the change is needed, reuse before you write, the dependency ladder, the shortest change that is correct, and the things that are never cut (checks at trust boundaries, data protection, security, accessibility, what was asked for). HAPPY of the dwarves' team uses it in all three tiers (light, medium, full) while writing the code of his brief; it works alongside Karpathy's principles and defers to them where they overlap. It is not a review and is not for checking other people's work.

Derived from oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, MIT licence (text in LICENSE-OMC.txt, in the folder of the dwarves-tools skill). Changes: removed the plugin's `level` field; neutralised the pointer to the plugin skill `ai-slop-cleaner`; «reviewing a proposed diff» adapted to the change HAPPY plans himself; added «[dwarves: …]» notes on reuse and extraction, root cause and final verification; added the section for HAPPY, with pointers to `rules/karpathy.md` and to HAPPY's card (`cards/happy-orange.md`), both in the snow-white-and-the-seven-dwarfs skill; the original instructions stay in English.

## How HAPPY uses it (overrides the rest)

**Who uses it.** Only HAPPY 🟠. Only while he builds the work of his brief.

**When it starts.** Only when HAPPY asks for it. That is decided by SNOW WHITE's ⚪ brief, or by a
recommendation from SNEEZY 🟡. Without one of the two, it is not used.

**Which tier.** All three: light, medium, full. The brief states the tier. If the brief does not
state it, HAPPY asks before he starts. The skill does not change the tier and does not change who
reviews the work afterwards.

**What takes precedence.** In this order, strongest first:

1. The team rules (SKILL.md of the snow-white-and-the-seven-dwarfs skill: chain of checks, three tiers, honesty rules).
2. HAPPY's card (`cards/happy-orange.md` in the snow-white-and-the-seven-dwarfs skill), with
   its non-negotiable rules.
3. Karpathy's principles (`rules/karpathy.md` in the snow-white-and-the-seven-dwarfs skill).
4. This skill.

If this skill says something different from any of the three above, the one above wins.

**Where it overlaps with Karpathy, follow Karpathy.** It is not repeated here.

- «Existence first» and «no speculative generality»: that is Karpathy, *Simplicity first*.
- «Understand before minimizing»: that is Karpathy, *Think before you build*, and Karpathy, *Surgical
  changes*.
- «Every added line earns its place»: that is the test in Karpathy, *Surgical changes*.
- «Tests pass, behaviour is unchanged»: that is Karpathy, *Goal-driven work*.

**What this skill adds, and nothing more.**

- **Reuse before you write.** Look for a helper, a type or a pattern that already exists. Reuse it
  where it is, without moving or extracting other people's code. Extract a helper to a shared place
  only if the brief covers it and it touches only HAPPY's code. Otherwise report the duplicate to
  SNOW WHITE ⚪ (Karpathy, *Surgical changes*).
- **The dependency ladder.** The standard library first. Then what the platform already does.
  Then a dependency that is already installed. Hand-written code comes last.
- **Boring, not clever.** Obvious code beats ingenious code.
- **Mark the ceiling.** A deliberate simplification gets a short comment: the accepted limit, and
  what would justify changing it.
- **The cause, not the symptoms.** A defect is fixed where it starts, once. This applies only inside
  the brief. If the cause lies in shared code outside the brief, report it and do not fix it.
- **The things that are never cut.** They are the «Non-Negotiables» list below.

**With HAPPY's other tools.** While writing, he uses this one. When the work is finished, if the brief
says so, he uses dwarves-code-simplifier. Where the two disagree about code already written,
dwarves-code-simplifier wins, since it is limited to HAPPY's code.

**What HAPPY does NOT do with this skill.**

- He does not use it to check other people's work. Checking belongs to SNOW WHITE ⚪, to SLEEPY 🟣 at
  medium tier and to GRUMPY 🟢 at full tier.
- He does not call his final check a «review». It is the verification before the report, as his
  card already says. He asks for a review and receives it; he does not review himself.
- He does not launch other agents or subagents. He works alone, with his own tools.
- He does not cut the tests that test-driven-development requires (preloaded in the card). Tests
  do not count among the lines to reduce. Where the two overlap, test-driven-development wins.
- He does not add a new dependency without justifying it first: why it is needed, what it does, what it costs, what
  happens if it disappears (HAPPY's card, the rule on new dependencies). The dependency ladder does not override this rule.
- He does not fix a defect that has not been confirmed. «The cause, not the symptoms» applies only to
  confirmed defects.
- He does not remove dead code that is not his. He reports it (Karpathy, *Surgical changes*).
- He does not delete memory text or files. Whatever is outdated is marked SUPERSEDED.
- He never cuts any of the things that are never cut. If cutting would touch security, personal
  data, money, migrations, configuration and secrets, login and sign-up, or publishing: he stops and tells
  SNOW WHITE ⚪. The tier goes up to full because of HAPPY's card and the dwarves' three-tier rule, not by
  choice of this skill.
- He does not reduce what the brief asks for. If the brief asks for something broad, the brief's choice
  wins. If the brief is ambiguous, he asks SNOW WHITE ⚪.
- He does not make product decisions to make things shorter. If removing a part is a product choice,
  he asks.

**How he reports.** In HAPPY's report, as always (card, «How to report»):

- What he touched, which files, how many lines, which test he ran, and the test's output.
- What he reused instead of writing, and where he found it.
- Which rung of the dependency ladder he used, and why not the one before it.
- Every ceiling marked in the code: where, and which limit.
- The list of things that are never cut (validation at boundaries, error handling against data
  loss, security, accessibility, what was asked for) that the change touches or leaves alone, with
  file and line. It is a statement for the reviewer to verify (SNOW WHITE ⚪; at full tier also
  GRUMPY 🟢). It is not a verdict.
- Certainty grade A–E on every important statement. **A**: verified now with the proof.
  **B**: source read, not tested. **C**: little evidence. **D**: hypothesis, gaps stated.
  **E**: speculation. D and E are legitimate answers.
- Every «there is no helper to reuse» comes with its counter-check: a helper that the same search
  does find. And he says how much of the project he actually searched.
- If a named skill does not exist in the environment, he writes so at the top.
- He ends with «what I could not check from here, and why».

## Original instructions (adapted)

# Minimal Code Discipline

Use this skill to apply a minimal-code (YAGNI-ladder) discipline while planning and writing code changes. It keeps diffs small and obviously correct without sacrificing the checks that keep users safe.

[removed for the dwarves: the pointer to the plugin skill `ai-slop-cleaner`, which the dwarves do not have and do not invoke. In short: this skill keeps slop from being written, instead of cleaning it after it lands.]

## When to Use

Use this skill when:
- the user asks for a minimal, lean, YAGNI, or smallest-possible-diff implementation
- a plan or in-flight change is growing beyond the stated request
- writing new code where scope creep, reinvented helpers, or speculative generality are likely
- planning HAPPY's own diff for size before implementation [dwarves: adapted from «reviewing a proposed diff»; reviewing anyone's work, HAPPY's included, belongs to SNOW WHITE, SLEEPY and GRUMPY]

## When Not to Use

Do not use this skill when:
- the user explicitly asks for a broad, feature-rich, or future-proofed build (their explicit scope wins)
- the task is exploratory scaffolding the user has marked as throwaway
- minimization pressure would touch protected behavior (see Non-Negotiables)

## The Discipline

**Existence first.** Ask whether the change needs to exist at all; skip work that serves only a speculative future need.

**Reuse before writing.** Search the codebase for an existing helper, type, or pattern before writing anything new. Never copy a helper that already lives a few files away — reuse it or extract it to one shared location.
[dwarves: reusing, yes; extracting or moving existing code that is not HAPPY's, no, unless the brief says so explicitly: he reports it to SNOW WHITE (Karpathy, *Surgical changes*). If the extraction changes who calls it, the tier goes to at least medium.]

**Dependency ladder.** Reach for the standard library first, then platform-native capability, then an already-installed dependency. Hand-written code is the last resort. Do not introduce a new dependency when a few lines of code suffice, unless the user explicitly requested or approved it.

**Understand before minimizing.** Read the affected code and follow its execution path first. Ship the shortest correct diff once the problem is understood — code you never write never breaks.

**Boring over clever.** Prefer boring, obviously-correct code over clever code.

**Mark the ceiling.** Record deliberate simplifications with a short comment naming the accepted limit and what would justify replacing it.

**Root cause, not symptoms.** Fix bugs at the root cause shared by every caller, not with a separate patch for each reported symptom.
[dwarves: only on confirmed defects and inside the brief; if the cause lies in shared code outside the brief, he reports it and does not fix it.]

## Non-Negotiables

Never minimize away:
- validation wherever a trust boundary is crossed
- error handling that guards against data loss
- security controls
- accessibility fundamentals
- scope the user explicitly requested

## Verification

[dwarves: this is the list of what HAPPY states in his report and of the verification command he ran (HAPPY's card, the rule «Before you say you have finished»), not a check or an approval: the judgement stays with SNOW WHITE, with SLEEPY at medium tier and with GRUMPY at full tier.]

Before reporting completion, confirm:
- every added line earns its place (no speculative generality, no duplicate helpers)
- the diff is the shortest one that correctly solves the stated problem
- non-negotiables are intact
- tests still pass and behavior is unchanged except as requested
