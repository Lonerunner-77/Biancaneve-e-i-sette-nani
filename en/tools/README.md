# dwarves-tools

A single skill with eleven tools for the
[«Snow White and the Seven Dwarfs»](https://github.com/Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team) team. Each
tool was taken from [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)
(© 2025 Yeachan Heo, MIT license), made self-contained and adapted to the dwarves' rules; `dwarves-firecrawl` was
written specifically for the dwarves.

**It is recommended:** install it right after the main skill. Without it the team still works, but
BASHFUL, GRUMPY, HAPPY, SNEEZY and SLEEPY work without their tools.

| Tool | Dwarf | What it does |
|---|---|---|
| `dwarves-visual-verdict` | 🟣 SLEEPY | Compares a screenshot with the design |
| `dwarves-minimal-code` | 🟠 HAPPY | The shortest code that solves the problem |
| `dwarves-code-simplifier` | 🟠 HAPPY | Simplifies only the code written in that job |
| `dwarves-test-engineer` | 🟠 HAPPY | Test strategy and test writing |
| `dwarves-fix-merge-conflicts` | 🟠 HAPPY | Resolves conflicts between branches, keeping both intents |
| `dwarves-security-reviewer` | 🟢 GRUMPY | Looks for security holes and secrets, read-only |
| `dwarves-blast-radius` | 🟢 GRUMPY | What a change can break, beyond the changed code |
| `dwarves-verifier` | 🔵 BASHFUL | Does what is declared done have its evidence? |
| `dwarves-principles` | 🔵 BASHFUL | 24 principles: honest verification, real causes |
| `dwarves-document-specialist` | 🟡 SNEEZY | External documentation, with source and date |
| `dwarves-firecrawl` | 🟡 SNEEZY · 🟣 SLEEPY | SNEEZY connects Firecrawl and hands it to SLEEPY for reading websites |

**How it is built.** `SKILL.md` is a short index. Each tool sits in its own file, in the skill's
`tools/` folder. The dwarf opens only the file he needs: that way a single description stays active
instead of eleven, and fewer tokens are spent.

**How they were adapted.** No automatic hooks, no scripts, no launched agents, no
dependency on the original plugin. At the top of each file there is the «How … uses it» section, which overrides the
original text. The commands that touch secrets or branches were tried out on test repositories.

**When it starts.** The skill is not preloaded: SNEEZY recommends it. It is written to open only when a
dwarf asks for it, and its description says so. Once installed, though, Claude sees it in every
session: the description is a guideline, not a lock. In three normal test sessions (requests
about security, conflicts and verification) it did not start on its own.

**Installing in Claude Code**, from the same repository:

```
/plugin marketplace add Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team
/plugin install dwarves-tools@biancaneve-e-i-sette-nani
```

In Claude Code, installed as a plugin, the skill is called `dwarves-tools:dwarves-tools`.

**On claude.ai** (chat): take the zip [`dist/dwarves-tools.zip`](../../dist/dwarves-tools.zip), or the one
you received from the author, without opening it and without re-zipping it. In claude.ai open **Customize → Skills** and upload it. A single
upload is all it takes.

**Licenses.** Adaptation and changes © 2026 Lonerunner-77, all rights reserved (`LICENSE`). oh-my-claudecode © 2025 Yeachan Heo, MIT
(`LICENSE-OMC.txt`). Three tools (`dwarves-blast-radius`, `dwarves-fix-merge-conflicts`,
`dwarves-principles`) come in turn from [pstack](https://github.com/cursor/plugins/tree/main/pstack),
© 2026 Lauren Tan, and from [pstack-claude](https://github.com/michael-denyer/pstack-claude), © 2026 Michael
Denyer, MIT (`LICENSE-PSTACK.txt`).
