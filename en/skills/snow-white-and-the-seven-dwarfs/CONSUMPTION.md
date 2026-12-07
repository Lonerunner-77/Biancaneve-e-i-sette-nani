# How much the skill costs

_Measured on version 1.19.0 (7 December 2026). Characters are counted on the files; tokens are an
**estimate** (in English roughly one token per 3.5–4 characters), not a measurement. For an exact
figure, run `/context` in Claude Code before and after «ACTIVATE the dwarves»._

## At a glance

| When | What enters the context | Tokens (estimate) |
|---|---|---|
| The skill is installed but you are not using it | Only its description (928 characters) | 230–270 per conversation |
| You say «ACTIVATE the dwarves» | `SKILL.md` (17,200 characters) | 4,300–4,900 |
| First time on a project | + `rules/memory.md` and the template `CLAUDE-dwarfs-project.md` | + 2,700–3,100 |
| A dwarf starts (Claude Code, real agents) | Its card, **in the dwarf's own context**, not the main one | 1,400–2,800 per dwarf |
| In a chat without agents (claude.ai) | The cards of the dwarves SNOW WHITE plays | 1,400–2,800 per card |

Before 1.16.0, `SKILL.md` was 30,215 characters (7,500–8,600 tokens): the core now weighs about half.

## The layered skill

`SKILL.md` keeps only the core: start-up, roles, modes, chain of checks, tiers, honesty rules, brief and
report. The rest lives in files that are read **only when needed**:

| File | Characters | Tokens (estimate) | Who reads it, and when |
|---|---:|---:|---|
| `rules/dwarves-skills.md` | 5,971 | 1,500–1,700 | SNEEZY before every job; SNOW WHITE when she writes a brief |
| `rules/sneezy-skills.md` | 5,114 | 1,300–1,500 | SNEEZY only, only when needed: skills off the list and their conditions |
| `rules/memory.md` | 6,681 | 1,700–1,900 | SNOW WHITE the first time on a project and before a handoff |
| `rules/other-uses.md` | 3,128 | 780–890 | Beyond code, «dwarves in person», new project |
| `rules/on-watch.md` | 6,900 | 1,700–2,000 | Only in the «on watch» rounds |
| `rules/karpathy.md` | 2,374 | 590–680 | HAPPY always; SNOW WHITE when she writes a plan |
| `rules/clear-writing.md` | 1,632 | 410–470 | DOC always |
| `rules/certainty.md` | 1,661 | 420–470 | Whenever a certainty grade is given |
| `rules/hats/` (one file per dwarf) | 2,130–2,645 each | 530–760 each | Only in decision mode: each dwarf reads their own |
| `templates/` (brief, reports, handoff) | 1,100–1,500 each | 280–430 each | When that document is written |

## The dwarves' cards

| Card | Characters | Tokens (estimate) |
|---|---:|---:|
| SNOW WHITE | 5,937 | 1,500–1,700 |
| SLEEPY | 5,866 | 1,500–1,700 |
| DOPEY | 5,729 | 1,400–1,600 |
| HAPPY | 6,072 | 1,500–1,700 |
| GRUMPY | 6,054 | 1,500–1,700 |
| DOC | 7,504 | 1,900–2,100 |
| BASHFUL | 9,225 | 2,300–2,600 |
| SNEEZY | 9,918 | 2,500–2,800 |

With real agents (Claude Code) each card stays in its dwarf's context, together with the card's
preloaded skills; only the report comes back to the main context.

## `dwarves-tools` (recommended)

It is not preloaded. When a dwarf opens it, `SKILL.md` comes in (5,704 characters, 1,400–1,600 tokens),
then **only the file of the tool it needs**: 4,962 to 21,741 characters (1,200–6,200 tokens).

## How to spend less

1. **Launch only the dwarves you need.** Each extra dwarf is one more card, and one more report to read.
2. **Pick the right tier.** The light tier runs fewer checks and fewer reports; keep the full tier for where the damage justifies it.
3. **Read the memory files only in part.** STATUS, LOG and DECISIONS grow: read the header and what bears on the job, not the whole file (§9.1). After a few weeks they are the heaviest item.
4. **Uninstall the skills you do not use.** Every installed skill costs its description in every conversation, even when it never runs.
