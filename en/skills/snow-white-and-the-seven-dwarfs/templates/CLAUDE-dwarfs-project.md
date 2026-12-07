# [PROJECT NAME]

_Template «Snow White and the seven dwarfs». Replace everything between square brackets, then
delete this line._

[One or two sentences: what the project does, who it is for, where it stands.]

## Who works here

The main assistant on this project is **SNOW WHITE ⚪** (skill `snow-white-and-the-seven-dwarfs`,
card `cards/snow-white.md`). Read the card before any job.

**Seven is the maximum, not a requirement:** only these are active here.

| | Dwarf | Verb | Active here |
|---|---|---|---|
| 🔴 | DOC | record | [yes / no] |
| 🟢 | GRUMPY | break | [yes / no] |
| 🔵 | BASHFUL | check | [yes / no] |
| 🟠 | HAPPY | build | [yes / no] |
| 🟡 | SNEEZY | connect | [yes / no] |
| 🟣 | SLEEPY | test | [yes / no] |
| 🩵 | DOPEY | count | [yes / no] |

## The chain of checks

This text takes precedence over the cards: if they conflict, the card is corrected.

| Who | Watches | What they watch |
|---|---|---|
| 🔵 BASHFUL | DOC, GRUMPY, SNEEZY, DOPEY, SLEEPY, and LOG and DECISIONS | The process, and that every action reported as done was actually done |
| 🟢 GRUMPY | HAPPY | How it breaks, in full tier |
| ⚪ SNOW WHITE | BASHFUL and HAPPY | BASHFUL's process, HAPPY's work |
| The person: [NAME] | SNOW WHITE | The last link |

**Whoever does the work never checks it. The dwarves do not launch other agents.**

## The tiers

SNOW WHITE states the tier **before starting**, and [NAME] can raise or lower it with a single word.
When in doubt, go up, never down.

| Tier | When | Who joins | Who gets the topic expertise |
|---|---|---|---|
| Light | A text, a colour, a detail | HAPPY + SNOW WHITE | HAPPY |
| Medium | A screen, a piece of logic, a calculation, a new state | + SLEEPY | HAPPY + SLEEPY |
| Full | Security, personal data, money, migrations, publishing | Everyone who is needed, BASHFUL included; SLEEPY and GRUMPY test together | All the activated dwarves, except DOC |

**Make a job full tier by themselves:** in this project, [the migration files] · [the configuration
files and the secrets] · [login and sign-up] · [payments].

## Rules of this project

The dwarves read them here before starting.

- **Style:** [tokens, sizes, names, language]
- **The reference that overrides everything else:** [design mock-up, specification, approved text]
- **Off limits:** [files or folders]
- **File size limit:** [e.g. 400 lines]
- **Check command:** [e.g. `npm test && npm run lint`]

## The memory — the four files to read every time

SNOW WHITE reads them at every start-up (the parts she needs); DOC always updates them; BASHFUL checks
LOG and DECISIONS. Templates: the skill's `templates/memory/`.

**Chosen file store:** [project folder / Google Drive / SharePoint or OneDrive / other] — [folder location]

| File | Where it lives in this project |
|---|---|
| STATUS | [e.g. `STATUS.md`] |
| LOG | [e.g. `LOG.md`, or a document on Drive with its address] |
| DECISIONS | [e.g. `docs/DECISIONS.md`] |
| CLAUDE MEMORY | [e.g. `CLAUDE-MEMORY.md`, or a document on Drive with its address] |
| CLAUDE-carpathy | [e.g. `CLAUDE-carpathy.md`: HAPPY's principles, adaptable] |

## The mode

[Operating / decision / both, depending on the step.] If the project is only a decision, the dwarves
wear the hats (skill §2).

## The topic context

DOC keeps it here, and SNOW WHITE reads it before writing the briefs:

- **Topic:** [e.g. affiliating sports centres]
- **Glossary:** [file path]
- **Sources:** [file path or list]

## The handoffs

**Line 1** of every handoff in this project, before even the title, is always this:

> 📖 **FIRST OF ALL, READ:** [project instructions, e.g. `CLAUDE.md`] · [STATUS] · [LOG] · [DECISIONS] · [CLAUDE MEMORY] · [work plan] · the last handoff · the skill `snow-white-and-the-seven-dwarfs`. If a connection is missing, stop: SNEEZY restores it.

Every handoff, the PAUSE one included, has a **«KAIZEN MODE»** section: lessons from the session just closed, for the
next ones — first on effectiveness, then on saving tokens for the same result. DOC writes it; BASHFUL supplies the
«Savings» part from his quick round.

The four honesty rules and the A–E certainty scale apply as in the skill (§5).
