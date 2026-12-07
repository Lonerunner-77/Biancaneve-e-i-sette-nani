# Each dwarf's skills

_Part of the skill `snow-white-and-the-seven-dwarfs` (§8). SNEEZY reads it before every job, and SNOW WHITE when she writes a brief._

## 8. Each dwarf's skills

**Preloaded** = listed in the card's `skills:` field: in Claude Code they are loaded into the dwarf at start-up.
**On request** = the dwarf loads them when needed. The names given are the most common ones (official Anthropic
plugins and the *superpowers* collection); in your environment they may be missing or carry a prefix. ⚠️ A preloaded
skill that is not installed is **skipped** (the documentation mentions a warning in the debug
log, grade B): this is why SNEEZY checks beforehand and notes it in the brief.

| Dwarf | Preloaded | On request, and rules |
|---|---|---|
| 🔴 DOC | `pdf` · `memory-management` | `rules/clear-writing.md` (always) · `documentation` · `process-doc` · a domain modelling skill (e.g. `domain-modeling`): glossary and architecture decision records (ADR) · a context compression skill for summaries (e.g. `context-compression`) · a skill that removes the typical signs of AI from prose (e.g. `stop-slop`) |
| 🟢 GRUMPY | `code-review` | `security-review` · `risk-assessment` · `design-critique` · a critical analysis of ideas (`critical-idea-analyst`) and a preventive failure analysis (`premortem-engine`), if you have them · `code-review` at the highest level **only if the person asks for it** · a skill that grills a plan or an idea in depth to stress-test it (e.g. `grilling`) · a source-code security skill that proves each attack (e.g. `find-security-vulnerabilities-in-code` from *strix*), in full tier: it needs the tool installed and mounts the code with write access, so use it only on a clean copy · `handle-objection` for objections in negotiations · `review-contract` and `legal-risk-assessment` for contracts and commitments in full tier · `brainstorming` to propose the alternative · a skill that tries to break an interface with worst-case data (e.g. `break-ui`) |
| 🔵 BASHFUL | `verification-before-completion` · `task-management` | `compliance-tracking` · `deploy-checklist` · `process-optimization` (only in the weekly round) |
| 🟠 HAPPY | `test-driven-development` · `requesting-code-review` · `receiving-code-review` | `rules/karpathy.md` (always) · `systematic-debugging` · `writing-plans` + `executing-plans` · `system-design` · a skill for throwaway prototypes on a design question (e.g. `prototype`); SLEEPY tests it · `copywriting` for content and sales copy · an interface design skill that designs, critiques, polishes and animates (e.g. `impeccable`): it runs a downloaded, verified program, and its installer may add hooks · a skill that enforces the smallest complete change to the code (e.g. `ponytail`, MIT) |
| 🟡 SNEEZY | — (he is the one who loads and assigns them) | `ToolSearch` and the lists of connectors, plugins and skills · a connector that searches the web, reads pages and extracts structured data (e.g. **Firecrawl**): SNEEZY tests it and **passes it to SLEEPY** to read the websites; long paid jobs and accepting data providers' terms only with the person's yes (tool `dwarves-firecrawl`) · web search · `vendor-review` · `skill-creator` · `find-skills` to search for new skills in the public catalogue (it proposes; it does not install without the person's yes) · a skill that reads walled-garden platforms, read-only (e.g. `agent-reach`: X, Reddit, YouTube, GitHub…), without publishing; for sites that need a login it copies the Chrome session, so only with a secondary account and with the person's yes (`rules/sneezy-skills.md`) · a managed cloud pentest without Docker (e.g. `managed-pentesting-with-strix`): it costs money and uploads the code to the service, so the person decides · a research skill that works from primary sources and saves the results in Markdown (e.g. `research`) · up-to-date library documentation (e.g. the MCP server `context7`) · a skill for analysing incoming and outgoing data (e.g. `analytics`) · `long-horizon-prompting` for prompts for long jobs |
| 🟣 SLEEPY | — | reading websites with the connector SNEEZY passes to him (e.g. Firecrawl, tool `dwarves-firecrawl`) · `ux-copy` · `accessibility-review` · `user-research` · an automated browser (`playwright`) · a video skill (e.g. `watch` from *claude-video*: in Claude Code on the computer; with personal data, local only); to fetch the video or subtitles from a platform, a reading skill such as `agent-reach` · `cro` and `ab-testing` to propose alternatives and measure which works · a UX skill that tests the user experience as a whole (e.g. `ux-design-together`) |
| 🩵 DOPEY | `forecast` · `cash-flow-snapshot` · `idea-business-app-validator` to validate business ideas (if you have it) | `financial-statements` for the income statement and balance sheet · `variance-analysis` for variances · `statistical-analysis` · `analyse` · `pricing` for prices and packages · `proposal-builder` for quotes |
| ⚪ SNOW WHITE | — (she is the main assistant) | `dispatching-parallel-agents` · `subagent-driven-development` · `status-report` · `rules/karpathy.md` when she writes a plan · a skill that plans a job too big for one session as a map of decision «tickets» (e.g. `wayfinder`): it needs an issue tracker · `using-superpowers` to choose the tier and whom to launch · a skill that makes reasoning reviewable as it happens (e.g. `think-out-loud`) · the same skill at ultra level, to challenge inflated requests (e.g. `ponytail`) |

⚠️ **Three rules about skills:**

1. **A missing skill does not stop the dwarf: it carries on without it**, and says so at the top of the report.
2. **A new skill is added only for a specific purpose.** SNEEZY proposes it; if it has to be installed, costs
   money or opens access to new data, **the person decides**.
3. **The long analyses** (critical analysis of an idea, premortem) are for GRUMPY **in full tier** and
   **under the Black hat**; otherwise they run only if the person asks.
