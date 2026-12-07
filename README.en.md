# ⚪ Snow White and the Seven Dwarfs

**A team of seven agents for Claude, where whoever does the work never checks it.**

🇮🇹 [Leggi in italiano](README.md) · 🇬🇧 English

[![License](https://img.shields.io/badge/license-proprietary-lightgrey.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.19.1-blue.svg)](CHANGELOG.md)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#1-claude-code--as-a-plugin-recommended)
[![claude.ai](https://img.shields.io/badge/claude.ai-skill-purple.svg)](#2-claudeai--as-a-skill)
[![Languages](https://img.shields.io/badge/languages-italiano%20%7C%20english-white.svg)](#which-edition)

One skill and seven subagents for [Claude Code](https://code.claude.com) and claude.ai. Each agent
has **one fixed role and a single focus**. SNOW WHITE, the main assistant,
decides who works and how much checking the job needs, then hands you **a single page** with the
result.

It works on code and beyond: negotiations, content, plans, financial decisions.

In this edition the team has its English names: SNOW WHITE, DOC, GRUMPY, BASHFUL, HAPPY, SNEEZY,
SLEEPY and DOPEY. The Italian edition uses BIANCANEVE, DOTTO, BRONTOLO, MAMMOLO, GONGOLO, EOLO,
PISOLO and CUCCIOLO (see «Which edition»).

---

## In 30 seconds

- **Seven fixed roles.** One builds, one attacks, one tests as a user, one counts the money, one
  connects the services, one records, one checks the process.
- **Checks scaled to the damage.** A text gets a quick review. A database migration, money or
  personal data go through everyone.
- **Two modes.** *Operating mode*, when there is something to do. *Decision mode*, when there is
  only a choice to make: each dwarf wears one of De Bono's six thinking hats, plus the numbers hat.
- **A memory that is never lost.** Four files, read every session and always kept up to
  date, in the place you choose: the project folder, Google Drive, SharePoint or OneDrive.
- **Honesty, stated up front.** Every important claim carries a certainty grade from A to E, every report
  says what was not verified, and nothing is made up: anything not verified is marked «not
  verified» or taken out.
- **Recommended extra tools.** The `dwarves-tools` skill adds eleven tools adapted to the dwarves:
  checking evidence, read-only security checks, code tests, branch conflicts, reading websites
  with Firecrawl. It is written to load only when a dwarf asks for it.

---

## Which edition

| Edition | Plugin | Skill folder | Start phrase |
|---|---|---|---|
| 🇮🇹 Italian | `biancaneve-e-i-sette-nani` | `skills/biancaneve-e-i-sette-nani/` | «ATTIVA I nani» |
| 🇬🇧 English | `snow-white-and-the-seven-dwarfs` | `en/skills/snow-white-and-the-seven-dwarfs/` | «ACTIVATE the dwarves» |

| English | Italian |
|---|---|
| SNOW WHITE | BIANCANEVE |
| DOC | DOTTO |
| GRUMPY | BRONTOLO |
| BASHFUL | MAMMOLO |
| HAPPY | GONGOLO |
| SNEEZY | EOLO |
| SLEEPY | PISOLO |
| DOPEY | CUCCIOLO |

The two editions have the same rules, the same roles and the same version number. **Install one of
them, not both:** with both, Claude sees every dwarf twice. Claude answers in the language you
write in, whatever the edition.

---

## The problem it solves

A single assistant that does everything has four flaws:

1. **It checks its own work.** It already knows how it built the thing, so it tends to miss its own
   mistakes.
2. **It checks too much or too little.** Reviewing a comma costs as much as reviewing a payment.
3. **It forgets.** Every new session starts from zero, and yesterday's decisions get lost.
4. **It decides without figures.** A well-written opinion looks like a decision.

This skill tackles each one: **two different heads** on the same work, **three tiers** of checks,
**a memory on files**, and a dwarf who **runs the numbers** before you decide.

---

## How it works

### The team

| | Name | Verb | What it does |
|---|---|---|---|
| ⚪ | **SNOW WHITE** | orchestrates | Not a dwarf: the main assistant. Reads the memory, chooses mode and tier, activates the dwarves, writes the single report |
| 🔴 | **DOC** | records | Keeps the memory: status, log, decisions. Never deletes: marks SUPERSEDED |
| 🟢 | **GRUMPY** | breaks | Tries to break what was built. Finds only flaws, and always offers an alternative |
| 🔵 | **BASHFUL** | checks | Checks the process: is what was reported as done actually done? |
| 🟠 | **HAPPY** | builds | Writes the code and does the work, with Karpathy's principles |
| 🟡 | **SNEEZY** | connects | Connects the services, finds the sources, recommends the right skills to each dwarf |
| 🟣 | **SLEEPY** | tests | Uses the thing as a user would: finds flaws **and** strengths |
| 🩵 | **DOPEY** | counts | Prices, costs, return on investment, break-even point |

### The chain of checks

```
              The person
                  │ checks
             ⚪ SNOW WHITE
            ┌─────┴─────┐
      checks│           │checks
       🔵 BASHFUL    🟠 HAPPY ◄── 🟢 GRUMPY (in full tier)
            │
   checks the process of
   🔴 DOC · 🟢 GRUMPY · 🟡 SNEEZY · 🟣 SLEEPY · 🩵 DOPEY
```

Three rules hold it all together: **whoever builds never checks their own work**, **two
different heads look at the same piece of work**, **the last link is a person**. The dwarves do not launch
other agents: only SNOW WHITE activates them.

### The three tiers

| Tier | When | Who joins |
|---|---|---|
| **Light** | A text, a colour, a detail | HAPPY + SNOW WHITE |
| **Medium** | A screen, a piece of logic, a calculation | + SLEEPY, who actually opens it |
| **Full** | Security, personal data, money, migrations, publishing | Everyone who is needed. SLEEPY and GRUMPY test together |

SNOW WHITE states the tier **before starting**, with the reason. You can change it with a single word.
When in doubt the tier goes up, never down.

> **Why tiers.** On a real project, three agents in parallel cost about 590,000 tokens and 13
> minutes, found 25 flaws and produced 4 decisions. Excellent on a large batch, absurd for a single line.

### Decision mode: six hats +1

When there is nothing to build but there is a choice to make, each dwarf wears a hat:

| Order | Hat | Who | What it brings |
|---|---|---|---|
| 1 | ⬜ White | DOC | The facts, and what is missing |
| 2 | 🟥 Red | SLEEPY | The reaction of the people who will live with it |
| 3 | ⬛ Black | GRUMPY | The risks, and how it fails |
| 4 | 🟨 Yellow | SNEEZY | The benefits, with outside evidence |
| 5 | 🟩 Green | HAPPY | The alternatives |
| 6 | 💶 **+1 Numbers** | DOPEY | Costs, return, break-even for each option |
| 0 and 7 | 🟦 Blue | BASHFUL | Opens (question and order) and closes: is every hat there? What is still needed to decide? |
| — | Synthesis | SNOW WHITE | Options, recommendation, certainty A–E |

The **+1** is the numbers hat: in De Bono's six hats, economics has no place of its own, and a
decision without figures is just an opinion. **The decision stays yours.**

### The memory

The first time, the skill asks: **«Where do I store the files?»** Then it creates five files and
keeps them up to date.

| File | What it holds |
|---|---|
| `STATUS.md` | Where we are, what is open, the next step |
| `LOG.md` | Everything that was done, in order, with the evidence |
| `DECISIONS.md` | The register of decisions and open questions |
| `CLAUDE-MEMORY.md` | Lessons and preferences that apply beyond the project |
| `CLAUDE-carpathy.md` | The principles for whoever builds, which you can adapt |

Nothing is deleted: anything superseded is marked SUPERSEDED. From time to time the skill proposes
a «to delete» folder, and you do the deleting yourself, by hand.

### The certainty grade

Every important claim carries a letter: **A** verified now · **B** source read, not tested ·
**C** possible · **D** stated hypothesis · **E** speculation. D and E are legitimate answers. Every
report ends with **«what I could not check from here, and why»**.

---

## An example

> ⚠️ This example is written to explain how it works. It is not the output of a real session.

```
You:         ACTIVATE the dwarves. Add card payment to the checkout page.

SNOW WHITE:  Operating mode, FULL tier: it touches money.
             Activating HAPPY (builds), SLEEPY and GRUMPY (test together),
             DOPEY (fees), BASHFUL (process). SNEEZY first checks
             the connections to the payment service.

  ... the dwarves work ...

SNOW WHITE:  Single report
             Outcome: done, with one open flaw.
             🟠 HAPPY: payment added, tests passed (A).
             🟣 SLEEPY: the flow works; strength: clear error if the card is declined.
             🟢 GRUMPY: if the network drops after the charge, the order is not saved (A).
                          Alternative: save the order before the charge.
             🩵 DOPEY: fee 1.5% + €0.25 per transaction (B, the service's price list).
             Decision for you: shall I fix it as GRUMPY suggests?
             Not verified: real payment in production.
```

---

## Who it is for — and who it is not

**It is for you if:**
- you work on projects that run for weeks and you want Claude to remember;
- you deal with things where mistakes are costly: money, personal data, publishing;
- you want to know how sure each answer is;
- you have decisions to make and want a method, not an opinion.

**It is not for you if:**
- you only ask for small, quick fixes: for a single line, a whole team is overkill;
- you want to spend as little as possible: more agents cost more tokens, even with the tiers.

---

## Installation

> The repository is public, but the skill is not open source: the license is proprietary (see
> «License»). Personal use is free; redistributing, publishing or selling the skill, modified or
> not, is not allowed. Inside each zip there is a `README.md` (`LEGGIMI.md` in the Italian zips) with the
> instructions and the license, and the skill's zip also has a `CONSUMPTION.md` (`CONSUMO.md` in
> Italian) with how many tokens it costs.

### 1. Claude Code — as a plugin (recommended)

Skill and seven agents together, updated with one command. In a Claude Code session:

```
/plugin marketplace add Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team
/plugin install snow-white-and-the-seven-dwarfs@biancaneve-e-i-sette-nani
/plugin install dwarves-tools@biancaneve-e-i-sette-nani
```

The second line installs the dwarves' tools: it is recommended (step 4).

The agents are called `snow-white-and-the-seven-dwarfs:doc-red`, `…:grumpy-green` and so on.

### 2. claude.ai — as a skill

1. Download [`dist/snow-white-and-the-seven-dwarfs.zip`](dist/snow-white-and-the-seven-dwarfs.zip).
   Do not unzip it or re-zip it.
2. In claude.ai open **Customize → Skills** and upload the zip.
3. Turn the skill on.
4. Recommended: also upload and turn on [`dist/dwarves-tools.zip`](dist/dwarves-tools.zip), the dwarves' tools (step 4).

claude.ai cannot run agents in parallel: the dwarves become steps done one after another, and the
skill states that the rule of two different heads is not met.

> If you re-zip the folder with another program, the zip must also contain the folder
> entries: without them, claude.ai answers «the zip must contain a SKILL.md file».

### 3. By hand, in one project only

```
git clone https://github.com/Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team.git
mkdir -p .claude/skills .claude/agents
cp -r Biancaneve-e-i-sette-nani-the-perfect-agent-s-team/en/skills/snow-white-and-the-seven-dwarfs .claude/skills/
cp Biancaneve-e-i-sette-nani-the-perfect-agent-s-team/en/agents/*.md .claude/agents/
```

### 4. The extra tools: `dwarves-tools` (recommended)

One skill with eleven tools. **It is recommended: install it right after the main skill.** Without it
the team still works, but the dwarves lose their kit: BASHFUL loses evidence checking, GRUMPY read-only
security checks and the blast radius of a change, HAPPY code tests, minimal code and branch conflicts,
SNEEZY external documentation, SLEEPY reading websites with Firecrawl and comparing screenshots. It is
not mandatory: if you do not use it you can do without it, and once installed it costs its description in
every conversation and, on claude.ai, a skill slot.

Ten tools derive from
[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) (MIT) and are adapted to the
dwarves' rules: checking evidence, read-only security checks, code tests, simplification, branch
conflicts, external documentation; one, `dwarves-firecrawl`, written for the dwarves: SNEEZY
connects Firecrawl and hands it to SLEEPY to read websites. It is not preloaded: SNEEZY recommends it,
and the dwarf opens only the file for the tool it needs. Once installed, Claude sees it in every
session: its description says it is used only with the dwarves. List and details in
[`en/tools/README.md`](en/tools/README.md). The Italian edition is `nani-strumenti`.

```
/plugin install dwarves-tools@biancaneve-e-i-sette-nani
```

On claude.ai: one zip, [`dist/dwarves-tools.zip`](dist/dwarves-tools.zip), uploaded like the
main skill.

---

## First use

1. Write **«ACTIVATE the dwarves»** and describe the job.
2. The first time, SNOW WHITE asks where to store the files. Answer.
3. If the project has its own rules (style, test command, files not to touch), copy
   `en/skills/snow-white-and-the-seven-dwarfs/templates/CLAUDE-dwarfs-project.md` into the
   project's `CLAUDE.md` and fill in the square brackets. The dwarves read the rules from there.

**Other things that activate it:** naming SNOW WHITE or a dwarf, talking about tiers or hats,
asking to work «with the dwarves». With **«dwarves in person [topic]»** the steps play the people
affected by a decision: what they want, what they fear, what would make them say no.

---

## Frequently asked questions

**Does it cost a lot?**
It depends on the tier. In the light tier two roles work, in the full tier everyone who is needed.
The tiers exist precisely so you do not pay for full checks on a detail.

**Do I have to use all seven dwarves?**
No. Seven is the maximum, not a requirement. A project with no money at stake does not need
DOPEY.

**Does it work outside code?**
Yes: the same verb, with a different focus. In a negotiation GRUMPY looks for the weak clauses,
SLEEPY rereads the proposal through the recipient's eyes, DOPEY works out margins and
break-even.

**Do I have to install the skills the dwarves use?**
They are recommended, not required. A missing skill does not stop the dwarf: it carries on without it
and says so in the report. SNEEZY knows which ones to recommend to each dwarf. The eleven tools in
`dwarves-tools` are made for the dwarves: they are installed separately, in one step (see
«Installation», step 4).

**Which language does it answer in?**
In the language you write in. The English edition has its instructions in English, the Italian
edition in Italian.

---

## How the repository is organised

```
skills/biancaneve-e-i-sette-nani/          ← Italian edition, the source
en/skills/snow-white-and-the-seven-dwarfs/ ← English edition, the same rules
  SKILL.md                                 ← the core: roles, chain, tiers, hats
  CONSUMPTION.md                           ← how many tokens it costs, file by file, and how to spend less
  cards/                                   ← one card per role
  templates/                               ← brief, report, handoff, memory files
  rules/                                   ← clear writing, Karpathy's principles, certainty, on watch,
                                              hats, dwarves' skills, memory, other uses (read when needed)
agents/ · en/agents/                       ← generated from the cards: do not edit by hand
dist/*.zip                                 ← the zips for claude.ai, generated
en/tools/                                  ← the second plugin, dwarves-tools (recommended)
strumenti/                                 ← its Italian edition, nani-strumenti
.claude-plugin/ · en/.claude-plugin/       ← plugin and marketplace manifests
scripts/build.sh · check.py · coerenza.py ← generate and check
```

## For maintainers

For a change:

1. Change the files in `skills/biancaneve-e-i-sette-nani/` **and** the same files in
   `en/skills/snow-white-and-the-seven-dwarfs/`, or in `strumenti/skills/nani-strumenti/` **and**
   `en/tools/skills/dwarves-tools/`.
2. Run `./scripts/build.sh`: it regenerates the agents and the zips.
3. Run `python3 scripts/check.py`: it checks name and description for claude.ai, that the agents
   are the same as the cards, that no dwarf can launch other agents, that the two editions have the
   same dwarves and the same version, that the zips are valid and that there is no personal data. The same check runs on GitHub on every
   change, except the search for the words in `scripts/parole-vietate.txt`, a local file that is not on GitHub.
4. Write the change in [`CHANGELOG.md`](CHANGELOG.md).

---

## Support the project

If the dwarves save you time, you can leave a donation on Revolut:
**[revolut.me/flaviodp6a](https://revolut.me/flaviodp6a)**. It is voluntary and does not change the
license terms.

---

## License

Proprietary license, all rights reserved: see [`LICENSE`](LICENSE) (in Italian). Personal use is
free. Without the author's written permission the skill cannot be copied, modified, distributed or sold. People who
receive it from the author use it on the agreed terms.

The tools in `dwarves-tools` (and `nani-strumenti`) derive from projects under the MIT license (oh-my-claudecode,
pstack): their copyright notices and license texts stay in the package.

Versions up to 1.4.1 came with the MIT license.
