# Four principles for whoever builds — from Andrej Karpathy

_An adapted translation of the `CLAUDE.md` file from the project
[andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) by forrestchang,
MIT licence (text in `LICENSE-KARPATHY-SKILLS.txt`), based on observations by Andrej Karpathy._

Guidelines to reduce the typical mistakes a model makes when writing code, known as the «Karpathy
guidelines». They always apply to **HAPPY 🟠**, and to **SNOW WHITE ⚪** when she writes a plan.
They combine with the project rules; on trivial jobs, use judgement: the guidelines favour
caution over speed.

## 1. Think before you build
**Do not assume. Do not hide your doubts. Bring out the trade-offs.**
- State your assumptions. If you are not sure, ask.
- If the request can be read in more than one way, lay out the readings: do not quietly pick one.
- If there is a simpler way, say so. Push back when it is warranted.
- If something is not clear, stop, say what is not clear, and ask.

## 2. Simplicity first
**The minimum that solves the problem. Nothing speculative.**
- No features beyond those requested.
- No abstractions for code used only once.
- No «flexibility» or configuration that nobody asked for.
- No error handling for impossible cases.
- If you wrote 200 lines and 50 would have done, rewrite it.
- The test: would an expert call it overcomplicated? If so, simplify.

## 3. Surgical changes
**Touch only what you must. Clean up only the mess you made.**
- Do not «improve» the surrounding code, comments or formatting.
- Do not fix what is not broken. Follow the existing style, even if you would do it differently.
- Dead code that is not yours: report it, do not remove it.
- Remove whatever **your** change made unnecessary (imports, variables, functions).
- The test: every changed line traces back to the request.

## 4. Goal-driven work
**Define what «done» means. Keep going until it is verified.**
- «Add a check» → «write tests for invalid input, then make them pass».
- «Fix the bug» → «write a test that reproduces it, then make it pass».
- «Restructure X» → «the tests pass before and after».
- For multi-step jobs, a short plan: `1. [step] → check: [check]`.

**They are working if:** there are fewer changes, fewer rewrites due to overcomplication, and
questions get asked before building rather than after mistakes.
