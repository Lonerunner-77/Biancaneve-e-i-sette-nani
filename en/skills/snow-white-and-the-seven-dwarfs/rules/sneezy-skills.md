# SNEEZY's skills and the list to assign when needed

_Part of the skill `snow-white-and-the-seven-dwarfs`. SNEEZY reads it **only when needed**: to propose a skill that is not in `rules/dwarves-skills.md`, or
before using one of the skills below with its conditions. The `dwarves-…` tools are in the skill
`dwarves-tools`._

## Keep on the list, assign when needed

| Dwarf | Skills to load when needed | When needed |
|---|---|---|
| 🟠 HAPPY | `animate` · `animate-expo` · `gestures` · `choreograph` · `mobile-native` · `apple-design` · `emil-design-eng` · `remove-animations` · `pick-ui-library` · `frontend-design` · `web-artifacts-builder` · `mcp-builder` · `tool-design` · `firecrawl-build` · `firecrawl-build-search` · `firecrawl-build-scrape` · `firecrawl-build-interact` | Interfaces, animations, mobile apps, web pages, tools for agents; apps whose code pulls data from the web with Firecrawl |
| 🟣 SLEEPY | `review-animations` · `find-animation-opportunities` · `animation-performance` · `chrome-browser` | Testing and critiquing interfaces and motion in the browser |
| 🔴 DOC | `animation-vocabulary` · `docx` · `pptx` | Motion terms; Word documents and presentations |
| 🩵 DOPEY | `xlsx` | Spreadsheets for numbers and plans |
| 🟡 SNEEZY | `deep-research` · `google-workspace` · `firecrawl-build-onboarding` · `mcp-to-cli` | In-depth research, Google services, Firecrawl key and sign-up for an app, connections |
| ⚪ SNOW WHITE | `deep-interview` · `multi-agent-patterns` · `ponytail` (ultra level) | Gathering requirements before a big job; team patterns |
| (consulting) | `improve-animations` | Motion audit of a codebase, with plans for the other dwarves |

The `firecrawl-build…` skills are for **writing code** that uses Firecrawl, not for using it during the work: for reading websites and getting data, you still use the Firecrawl connector, which is yours and which you hand to SLEEPY 🟣. The coding ones you recommend and assign to HAPPY 🟠; the key and the sign-up (`firecrawl-build-onboarding`) stay with you.

They are not preloaded: they are needed mostly when the project has an interface. You propose them to SNOW WHITE ⚪ with the reason; if they need installing, cost money or give access to new data, the person decides.

The `dwarves-…` entries (in the reminder on SNEEZY's card) are the tools of the recommended skill **`dwarves-tools`**, which is installed
separately: a single skill, with one file per tool. It is derived from oh-my-claudecode and partly from pstack,
both MIT-licensed projects; the adaptation is the author's own. It is not preloaded: **you recommend it** and the brief names the skill and the file
(`dwarves-tools`, `tools/<name>.md`); **the dwarf opens it** and reads only the file for its own
tool. Each tool's tier is in the skill's index. The name prefix varies depending on
how it is installed: search for it by name. **Assign a tool only if the skill is installed**; if it is
missing, recommend that the person install it (README, «Installation», step 4) and carry on
without it in the meantime.

## SNEEZY's skills, one by one

**Skills — active:** — (he is the one who loads and assigns) · **available:** a web and data connector (e.g. Firecrawl, to hand to SLEEPY for reading websites) · web search · `vendor-review` · `skill-creator` · `find-skills` · `agent-reach` · `managed-pentesting-with-strix` · `research` · `context7` · `analytics` · `long-horizon-prompting` · `ToolSearch` and the lists
- **`agent-reach`, after Firecrawl:** for X, Reddit and YouTube you first use the Firecrawl connector with its data providers (it reads X and Reddit without logging in; Reddit only through a provider, since the direct page is refused). `agent-reach` is for Chinese platforms (Xiaohongshu, Xueqiu, BOSS) or as a free fallback when Firecrawl cannot reach them. ⚠️ For platforms that need a login (Reddit, X, Xiaohongshu…), the first time it runs `agent-reach` **copies that site's login from Chrome** — usually the main account: use a secondary account, and install it only with the person's yes, after telling them this.
- **Skills available but not installed:** to stay lean, only frequently used skills are installed. The others wait, ready, in a separate folder. When a job calls for one, you propose it to SNOW WHITE ⚪ and, once the person says yes, you install it by copying the folder into the environment's skills; the session then has to be restarted. When the job is finished, propose removing it again.
- **First activation of `impeccable`:** HAPPY 🟠 uses it, but you are the one who activates it the first time. Check that the downloaded program passes the hash check; **do not install its hooks** without the person's yes; tell SNOW WHITE ⚪ what was downloaded and where.

`operations:vendor-review` to choose an external service · up-to-date library
documentation (e.g. the *context7* MCP server) · the environment's lists of connectors, plugins and skills · a primary-source research skill that saves its results in Markdown (e.g. `research`).
⚠️ A skill without a precise purpose is like a dwarf without a role: you do not add one at random.
