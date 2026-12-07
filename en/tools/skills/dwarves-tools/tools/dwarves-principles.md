# dwarves-principles

**In short.** Only for BASHFUL of the dwarves' team, on SNOW WHITE's brief or SNEEZY's recommendation. Twenty-four working principles, each one assigned to a dwarf. BASHFUL uses it to check the process: he flags which principle a piece of work or a report skipped, without fixing anything and without writing the memory; SNOW WHITE may read it when she writes a plan. When BASHFUL runs: the weekly round, two reports that contradict each other, full-tier jobs; not on single light- or medium-tier jobs. It does not change the briefs or the dwarves' skills. It does not hold up delivery and does not launch other agents.

Derived from oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, MIT licence (text in LICENSE-OMC.txt, in the folder of the dwarves-tools skill). The collection of principles comes from pstack by Lauren Tan (https://github.com/cursor/plugins/tree/main/pstack), adapted in pstack-claude by Michael Denyer (https://github.com/michael-denyer/pstack-claude) (MIT licence, text in LICENSE-PSTACK.txt, in the skill's folder). Changes: removed `aliases` and `metadata` (credits moved here); the plugin's «lanes» remapped to the dwarves; neutralised the pointers to the plugin's skills and mechanisms and the delegation to subagents; annotated «delete» and «never block on the human»; annotated HAPPY's principles that touch Karpathy; the principles do not enter the briefs (the table says who looks at which row); renamed the «Delegation» heading; added the section for BASHFUL; the original stays in English.

## How BASHFUL uses it (overrides the rest)

**Who uses it.** BASHFUL 🔵, to check the process. SNOW WHITE ⚪ may read it when she writes a plan (Foundational Thinking, Outcome-oriented execution, Sequence work into verifiable units, Exhaust the design space), without copying it into the briefs. Otherwise she reads it when BASHFUL cites a principle in his report. That does not start it: only BASHFUL starts it.

**When it starts.** Only when BASHFUL asks for it, inside the dwarves' team. Never in normal sessions. That is decided by SNOW WHITE's brief, or by a recommendation from SNEEZY 🟡. It runs when BASHFUL runs: the weekly round, two reports that contradict each other, full tier. Not on single light- or medium-tier jobs. If two reports contradict each other at light or medium tier, only on the disputed point. If the brief does not state the tier, BASHFUL asks first.

**What takes precedence.** Strongest first: SKILL.md of the snow-white-and-the-seven-dwarfs skill (chain of checks, three tiers, honesty rules); the dwarf's card; `rules/karpathy.md` and `rules/clear-writing.md` of the snow-white-and-the-seven-dwarfs skill; then this skill.

**What BASHFUL does with the principles.** He uses them as questions about the process. Examples:

- *Attack the premise.* Two failed fixes based on the same assumption, and the third is already in the LOG? He flags it.
- *Prove it works.* Does every action reported as done have real evidence? «It compiles» is not enough. It is verified with `verification-before-completion` and, if the brief names it, with the `dwarves-verifier` tool. If that is missing, he writes so at the top of the report (BASHFUL's card).
- *Sequence work into verifiable units.* Does every step reported as done by the dwarves he watches have its own check? If SNOW WHITE's plan does not include one, he notes it in the report as a question, not as a defect.
- *Separate before serializing shared state.* Are two dwarves writing the same file? That is an overlap.
- *Fix root causes.* At full tier: is GRUMPY's report on HAPPY's work there, and does it say whether the remedy goes to the cause? If it is missing, he flags it. Below full tier GRUMPY is not expected: his absence is not a defect. BASHFUL does not judge the code.
- *Explain the number.* Does every number say where it comes from? Measured is A. Inferred is B, C or D. A guess is E.
- *Encode lessons in structure.* Has the same instruction already been written twice (or is a third on the way)? He proposes to SNOW WHITE that it become a rule. He does not write it himself.

**The briefs do not change.** This skill adds no principles to the briefs. It adds no lines to the `templates/brief.md` template of the dwarves' skill. It does not change the dwarves' skills. The table at the end says which principle to look for. BASHFUL uses only the rows of the five dwarves he watches (DOC, GRUMPY, SNEEZY, DOPEY, SLEEPY). The HAPPY and BASHFUL rows are for SNOW WHITE, who watches them. The SNOW WHITE row is for the person.

**What is NOT done.**

- BASHFUL does not fix, build or attack. He writes a skipped principle in his report for SNOW WHITE. He says whose step it is: DOC 🔴 for the memory; HAPPY's 🟠 work is SNOW WHITE's to look at.
- He does not write the memory: he reads the LOG and `DECISIONS.md`, he does not change them.
- A principle does not hold up delivery. It does not change the tier. It does not add checkers.
- If a principle and the person's request conflict, the person wins.
- Nobody launches other agents or subagents. Only SNOW WHITE activates the dwarves.
- Nothing is deleted from files or memory. Whatever is outdated is marked SUPERSEDED.
- «Never block on the human» never skips the question about the tier or the client's decisions. Those are always asked. Anyone who touches one of the four things that make a job full tier stops and says so (the three-tier rule): the tier goes up by itself, nobody asks.
- Where one of HAPPY's principles touches Karpathy, Karpathy wins. A redesign, a new tool or a deletion of code happen only if the brief says so.

**How he reports.** In BASHFUL's report, as the card says:

- For each process defect: which principle was skipped, where (file, entry, line), and who he passes it to.
- Grade A–E on every important statement: **A** verified now · **B** source read, not tested · **C** little evidence · **D** stated hypothesis · **E** speculation. D and E are legitimate.
- Every «no principle skipped» comes with its counter-check: a case, found with the same filter, that does follow the principle. And he says how much he looked at.
- He ends with «what I could not check from here, and why».

## Original instructions (adapted)

# Engineering Principles

Twenty-four principles distilled from the pstack principle library (credited above). [removed for the dwarves: the link to the plugin's lanes.] Each names when it applies and which dwarf carries it. This is a discipline skill: it shapes how work is done; it never gates delivery on its own.

## When to use

[dwarves: these are the cases BASHFUL looks for in other people's work, not the moments when the skill starts; those are in «How BASHFUL uses it».]

- a fix has failed twice, or two fixes share one explanation
- debugging, verification, or benchmarking work is starting
- a design choice repeats a shape assumption across files
- SNOW WHITE is writing a plan [dwarves: the principles stay out of the briefs]

## When not to use

- a one-line mechanical edit with an obvious check
- a hotfix under time pressure — state which principle you skipped and why in one line, then proceed

## Core

### Laziness Protocol

Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem. Composes with `dwarves-minimal-code`. Carried by HAPPY. [dwarves: for HAPPY, Karpathy's *Surgical changes* wins: he touches only what the brief asks; he removes only what his own change made useless; dead code that is not his is flagged, not removed. Files and memory are never deleted, they are marked SUPERSEDED.]

### Foundational Thinking

Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share. Carried by SNOW WHITE (plan) and HAPPY (build).

### Redesign from First Principles

Integrating a new requirement into an existing design. Redesign as if the requirement had been foundational from day one, instead of patching the old shape around it. Carried by HAPPY. [dwarves: Karpathy's *Surgical changes* wins («Do not fix what is not broken»): a redesign only if the brief says so.]

### Attack the premise

When two or more attempted fixes share one assumption and all failed the same gate, stop writing fix three. Write the shared assumption down, test it directly, and let the result choose the next move. Carried by GRUMPY when attacking a plan and by HAPPY before a third retry.

### Subtract before you add

Before sequencing an addition, refactor, or rewrite, remove the dead weight first and build on the simpler base. Carried by HAPPY. [dwarves: same limit as Laziness Protocol.]

### Minimize reader load

Reviewing or shaping code that is hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope. Carried by HAPPY (code) and DOC (writing). [dwarves: for DOC, `rules/clear-writing.md` of the dwarves' skill applies; in memory nothing is removed, what is outdated is marked SUPERSEDED.]

### Outcome-oriented execution

Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; do not preserve throwaway compatibility states. Carried by SNOW WHITE.

### Experience first

Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience, and say the tradeoff out loud when you take it. Carried by SLEEPY. [dwarves: SLEEPY names it; the person decides.]

### Exhaust the design space

A novel interaction or architectural decision with no precedent. Build 2-3 competing options and compare before committing. [removed for the dwarves: the pointer to the plugin skills `arena` and `architect`.] Carried by SNOW WHITE (the decision mode of the dwarves' SKILL.md, six hats +1) and HAPPY. [dwarves: SNOW WHITE compares 2-3 options in the plan or with the hats (decision mode); HAPPY builds them only if the brief says so.]

### Build the lever

Any non-trivial repeated work. Build the tool that does or proves it — codemod, script, generator — rather than doing it by hand a third time; the tool is the artifact a reviewer reruns. Carried by HAPPY. [dwarves: Karpathy's *Simplicity first* wins («No features beyond those requested»): a new tool only if the brief says so.]

## Architecture

### Model the domain

When stateful logic branches a lot or repeats a shape assumption across files, encode the domain in a structure — a state machine, a typed model, a registry, a reducer — instead of scattering conditionals. [removed for the dwarves: the pointer to the plugin's `graph` runtime.] Carried by HAPPY.

### Boundary discipline

Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure. Carried by HAPPY, and by SNEEZY for what enters and leaves.

### Type system discipline

Designing types or signatures in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries. [removed for the dwarves: the pointer to the plugin skill `typescript-best-practices`.] Carried by HAPPY.

### Make operations idempotent

Design commands, lifecycle steps, and loops that run amid crashes and retries to converge to the same end state. [removed for the dwarves: the example of the plugin's team recovery.] Carried by HAPPY.

### Migrate callers, then delete legacy APIs

Introducing a new internal API while old callers exist. Migrate every caller and delete the old surface in one wave; a compatibility shim with no expiry is a second system. Carried by HAPPY. [dwarves: same limit as Laziness Protocol.]

### Separate before serializing shared state

Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first (one dwarf writes one file at a time; SNOW WHITE assigns it in the brief); locking is the fallback, not the first move. Carried by HAPPY, and by SNOW WHITE when assigning work; BASHFUL checks for overlap.

## Verification

### Prove it works

Done means verified against the real artifact — the command's actual output, the passing test, the rendered page — never a proxy and never "it compiles". [dwarves: the evidence format is `verification-before-completion`, not the plugin's `verify` skill.] Carried by BASHFUL, SNOW WHITE and SLEEPY; whoever builds never verifies alone.

### Fix root causes

Trace each symptom to the first place the system went wrong and fix it there. A guard for a state that should not exist is a workaround, not a fix; it is legitimate only when that state itself is legitimate. Carried by HAPPY; GRUMPY and SNOW WHITE treat symptom-level patches as incomplete work, without fixing.

### Sequence work into verifiable units

Multi-step work — sweeps, migrations, runs of similar edits — and how commits and PRs stack. Small units that each end in a check, verified before the next, ordered so the sequence proves itself. Carried by SNOW WHITE (plan) and HAPPY (commits).

### Test behavior, not implementation

Assert what users of the code can observe. A test worth keeping fails when the behavior breaks and passes when only internals change. Carried by HAPPY.

### Explain the number

Before trusting, reporting, or acting on a measured number, find what limits it and rule out that it measured something other than the work you think. Label every claim measured, inferred, or guess in the same sentence [dwarves: plus the A–E grade]. [removed for the dwarves: the pointer to the plugin skill `benchmark-checklist`.] Carried by DOPEY and by any dwarf reporting a number.

## Context and the human [dwarves: no delegation; original heading «Delegation»]

### Guard the context window

[removed for the dwarves: delegating the reading to other agents.] Read only what the job needs; keep summaries short in the report for SNOW WHITE, not walls of log output. Context spent on a wall of log output is context not spent on judgment. Applies to every dwarf and to SNOW WHITE. [dwarves: SNOW WHITE may hand bulk reading to the dwarf whose job it is, e.g. DOC for PDFs; dwarves never delegate.]

### Never block on the human

Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct; reserve questions for genuine product calls no experiment can settle. Carried by every dwarf. [dwarves: never skips the tier question or the client's decisions, which are always asked; whoever touches one of the four things that make a job full tier stops and says so (the three-tier rule): the tier goes up by itself. For HAPPY, Karpathy's *Think before you build* applies: if the request is unclear, he asks before building.]

## Meta

### Encode lessons in structure

The second time you write the same instruction, stop writing it a third time: encode it as a lint rule, a runtime check, or a script. Text rots; structure reruns. [removed for the dwarves: `skillify`, `correct`, `self-improve`.] Carried by every dwarf. [dwarves: a dwarf proposes it to SNOW WHITE; the decision is not his.]

## Distribution map

[removed for the dwarves: the principles are not added to the briefs, so as not to change the dwarves' work.] BASHFUL uses the rows of the five dwarves he watches (DOC, GRUMPY, SNEEZY, DOPEY, SLEEPY). The HAPPY and BASHFUL rows are for SNOW WHITE, who watches them. The SNOW WHITE row is for the person. For HAPPY, BASHFUL only checks that GRUMPY's report exists (full tier). The table never enters briefs.

| Dwarf | Standing principles |
| ---- | ------------------- |
| GRUMPY | Attack the premise, Fix root causes (flags only) |
| BASHFUL | Prove it works, Sequence work into verifiable units, Separate before serializing |
| SLEEPY | Prove it works, Experience first |
| SNOW WHITE | Foundational Thinking, Outcome-oriented execution, Sequence work into verifiable units, Exhaust the design space, Prove it works (on HAPPY), Separate before serializing (when assigning work), Fix root causes (flags only) |
| HAPPY | every principle «Carried by HAPPY» above, each within Karpathy (see the [dwarves] notes) |
| SNEEZY | Boundary discipline |
| DOPEY | Explain the number |
| DOC | Minimize reader load |
| every dwarf | Guard the context window, Never block on the human, Encode lessons in structure |

## Reporting

When this skill is active, name in the reply which principle shaped each non-obvious decision, in one clause. When a principle and an explicit user instruction conflict, the user wins; say so in one sentence.
