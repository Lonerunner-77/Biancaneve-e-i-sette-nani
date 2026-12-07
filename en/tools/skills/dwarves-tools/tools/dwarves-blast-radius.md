# dwarves-blast-radius

**In short.** Only for GRUMPY of the dwarves' team, when SNOW WHITE's brief or SNEEZY's advice calls for it. It maps what a change can break beyond the diff: it finds what depends on the changed part, classifies each dependent (certain, likely, unlikely, unverified) and proves the certain and likely cases by running their checks read-only. GRUMPY uses it before risky changes or signature changes, in full tier; or, with a brief from SNOW WHITE, in any tier when the person has explicitly asked what a change can break. GRUMPY reports and offers alternatives; he fixes nothing. It works alongside the skills already preloaded in his card and does not replace them. Does not launch other agents.

Derived from oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, MIT license (text in LICENSE-OMC.txt, in the dwarves-tools skill folder). Changes: removed `aliases` and `metadata` from the frontmatter (the credits stay in the body); neutralised the plugin's MCP tool `ast_grep_search`; checks run read-only only; replaced the pointer to the plugin's `execute` skill with the dwarves' run (SNOW WHITE → HAPPY); added the section for GRUMPY; limited use to full tier or to an explicit request from the person, as GRUMPY's card requires.

## How GRUMPY uses it (overrides the rest)

**Who uses it.** Only GRUMPY 🟢. Only on the change named in the brief.

**When it starts.** It starts only if GRUMPY asks for it. That is decided by SNOW WHITE ⚪'s brief, or by
advice from SNEEZY 🟡. Without one of the two, it is not used.

**On what.** Before a risky change. Before a change to a signature, to the shape of data, or to a
behaviour that other code relies on. Before a dependency upgrade, a changed configuration value, a
migration. Or when the person asks «what could this break?».

**In which tier.** Full. Below full, only if the person has explicitly asked «what could this
break?» (GRUMPY's card, «When you run»). The skill does not bring GRUMPY into medium tier by any
other route: below full, HAPPY 🟠's work is reviewed by SNOW WHITE ⚪, and in medium tier SLEEPY 🟣 also tests it. The tier
is set by the brief. If the brief does not set it, GRUMPY asks for it before starting. If the map touches
migrations, configuration and secrets, access and sign-up, or money, GRUMPY stops and says so:
the tier goes up to full.

**What prevails.** This order, strongest first:

1. The team rules (SKILL.md of the snow-white-and-the-seven-dwarfs skill: chain of checks, three tiers, honesty rules).
2. GRUMPY's card.
3. The skills in GRUMPY's card, preloaded and on demand (`security-review` and the others in the
   skills table; the sibling tool `dwarves-security-reviewer` only if the brief or SNEEZY names
   it), each in its own field.
4. This skill.

If this skill says something different from any of the above, the one above wins. This skill
only adds the map of what depends on the change. It does not replace code review.
If the map touches secrets or access, the security review is done by `security-review`, not by this
skill.

**Read-only: what GRUMPY may run.**

- Searches: `grep -rn` (or `rg` if available), `git grep`, `git log`, `git diff`, reading files.
- Checks that do not write. The list is closed:
  - type checks with no output, with cache and output outside the repository (e.g.
    `tsc --noEmit --incremental false`; `mypy --cache-dir=<scratchpad>`;
    `CARGO_TARGET_DIR=<scratchpad> cargo check --locked --offline`; `go vet`);
  - existing unit tests, run in a form that does not write (e.g. `jest --ci`,
    `python -B -m pytest -p no:cacheprovider`), without updating snapshots and without writing
    coverage into the repository;
  - a command that exercises the path without writing anything: no project files, no memory,
    no database, no external services.
- Even the checks on the list are allowed only on these terms. Caches and build folders inside the repository
  count as writing. Before and after the check, GRUMPY looks at `git status --porcelain`, and makes two comparisons that start from the repository root. Before: `touch "<outside folder>/before"` and `git -C "$(git rev-parse --show-toplevel)" ls-files -o | sort > "<outside folder>/list-before"`. After, both must be empty: `find "$(git rev-parse --show-toplevel)" -cnewer "<outside folder>/before" -not -name .git -not -path '*/.git/*'` and `git -C "$(git rev-parse --show-toplevel)" ls-files -o | sort | diff "<outside folder>/list-before" -`. The first catches files that are new, rewritten or copied with an old date (a folder in the list means a file was created or removed there); the second names the files that appeared or disappeared. They do not look inside `.git`. `git status` alone does not show ignored folders, which is where caches and builds write. If
  after differs from before, he states it in the report.
- No building inside the project. Building is allowed only if the output goes to a temporary folder
  outside the repository (e.g. `--outDir` or `CARGO_TARGET_DIR` on the scratchpad). Otherwise,
  it is marked «unverified».
- No integration or e2e tests that touch databases, the network or external services.
- Before running a project script (`npm run …`, `make …`), GRUMPY reads its
  definition and its pre/post hooks. If it deletes or writes, he does not run it.
- Before running a check, GRUMPY asks himself: does it write anything? If it writes project
  files, memory, a database or an external service, he does not run it. If he does not know whether it writes, he
  marks it «unverified» and proposes it to SNOW WHITE ⚪.

**What GRUMPY does NOT do with this skill.**

- He fixes nothing. He does not change code, tests, configuration or memory.
- He does not use options that rewrite: no `--fix`, `-u`, `--update-snapshots`, `--write`.
- He does not install dependencies and does not update lock files.
- He does not run migrations, data seeds, releases, sends, or calls that write externally.
- He does not touch external services. Those belong to SNEEZY 🟡.
- Does not launch other agents or subagents. He works alone.
- He does not delete files or text. Whatever is superseded is marked SUPERSEDED.
- If a check is needed but is not safe read-only, he does not run it. He marks it «unverified»,
  says why, and proposes it to SNOW WHITE ⚪.

**The honesty rules, here.**

- A dependent «not found» proves nothing. The counter-check: the same sweep must find
  the definition of the changed symbol. He writes down which counter-check he made.
- The first suspect is the tool. A search that respects `.gitignore` skips files. A
  text search misses uses through constructed names, generated files, configuration.
- He states how much he looked at: folders, file types, what was left out.

**How he reports.** In GRUMPY's report, signed «GRUMPY 🟢»:

- The changed surface, item by item.
- The counts: certain (direct), likely (indirect), unlikely, unverified. In the
  original instructions these are «certain», «likely», «unlikely», «unverified». «Certain» only means
  «calls the changed surface directly»: it is not grade A. These classes do not match
  the A–E grades.
- For each certain or likely impact: the check run, the command, the real output.
- Every claim with its A–E grade. An impact proven just now, with its output, is A. An impact
  read in the code but not run is B or C. «Unlikely» does not mean «safe».
- For each serious break, at least one alternative: how to make the change without breaking anything.
- He does not make the fixes himself: they go to SNOW WHITE ⚪, who gives the brief to HAPPY 🟠.
- The report ends with «what I could not verify from here, and why».

## Original instructions (adapted)

Original credits from the source's metadata: impact-analysis from pstack by Lauren Tan
(https://github.com/cursor/plugins/tree/main/pstack); port pstack-claude by Michael Denyer
(https://github.com/michael-denyer/pstack-claude). [dwarves: pstack's MIT license is in LICENSE-PSTACK.txt, in the skill folder.]

# Blast Radius

The diff tells you what changed; it does not tell you what breaks. This
skill maps the dependents of a change and proves what it can — by running
code, not by reasoning alone.

## When to use

- a signature, data shape, or behavior other code calls changed
- a dependency bump, config default flip, or migration
- the user asks "what could this break?"

## Workflow

1. **Name the change surface**: exported symbols, persisted formats, CLI
   flags, API contracts, timing assumptions. List them explicitly.
2. **Map dependents**: grep for each symbol; where available use AST search
   [removed for the dwarves: the MCP tool `ast_grep_search` belongs to the plugin; a structural
   search is used only if it is already in the environment, otherwise this is stated in the report]
   to catch structural uses text search misses;
   follow re-exports one more hop than feels necessary.
3. **Classify each dependent**:
   - **certain** — calls the changed surface directly
   - **likely** — consumes a type or format the change touches
   - **unlikely** — shares a module but not the surface
4. **Prove what you can**: for every certain and likely impact, run the
   exact check that would catch the break — its test, its typecheck, its
   build, or a one-off command exercising the path — [adapted for the dwarves: only
   if the check is read-only, per the closed list above; a check that writes is not run]. Report real output.
   Impacts you cannot execute a check for are listed as **unverified**, not
   as safe.
5. **Report**: the surface, the dependent counts by class, per-impact
   verification with evidence, and the unverified remainder named honestly.

## Rules

- "It should be fine" is not a classification; every claim is certain,
  likely, unlikely, or unverified, with its reason in the same sentence.
- Reasoning reduces the search space; execution settles the verdict.
- The report never edits code; fixes found this way go through
  [removed for the dwarves: the plugin's `execute` skill] SNOW WHITE, who briefs HAPPY.
