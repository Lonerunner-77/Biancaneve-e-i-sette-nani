# dwarves-visual-verdict — comparing a screen with its reference

**In short.** A structured comparison between a screen as built and one or more reference images (the reference): it gives a 0-100 score, a verdict (pass, revise, fail), the list of visual differences, the strengths to keep and the suggested changes, without fixing anything. SLEEPY, the dwarf who tests, uses it at medium and full tier, when a screen has to match a reference. No other dwarf uses it, and it is not for fixing things or for deciding in SNOW WHITE's place.

Derived from oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, MIT licence (text in LICENSE-OMC.txt, in the folder of the dwarves-tools skill). Changes: no installation, and screenshots kept outside the repository; removed the «fix and rerun» loop (SLEEPY does not fix); removed the reference to the plugin's command and the arguments placeholder; the JSON verdict goes into a SLEEPY report with strengths, certainty grade A–E and the «what I could not check» part; added the section for the dwarves; added the requirement to keep screenshots and references local (full tier or personal data), pixel diff only if already present in the environment, and the rule on measurements taken by eye; added «[for the dwarves: …]» notes on who decides (SNOW WHITE) and who fixes (HAPPY); removed the `level` field from the frontmatter.

## How SLEEPY uses it (overrides the rest)

**Who uses it.** Only SLEEPY 🟣. No other dwarf uses it. It does not start on its own.

**When it starts.** Only if SNOW WHITE ⚪ writes it in the brief, or if SNEEZY 🟡 recommends it for that job. It is for when a screen has to match a reference: a design, a reference image, a previously approved screenshot.

**The tier.** Medium or full. It is not used at light tier: it costs more than it finds. If the brief does not state the tier, SLEEPY asks before he starts. At full tier SLEEPY tests together with GRUMPY 🟢: SLEEPY compares, GRUMPY tries to break it. If the work turns out to touch security, personal data, money, migrations or publishing, SLEEPY stops and says so: the tier goes up.

**What is needed before starting.**
- At least one reference image. Without a reference there is no comparison: SLEEPY writes that down and stops.
- The real screen. SLEEPY actually opens it (for example with playwright) and takes the screenshot himself. He does not infer from the code what would appear on screen.
- He uses only tools that are already installed. He checks with `npx --no-install playwright --version`: without `--no-install`, `npx` downloads whatever is missing on its own. If the command fails, SLEEPY installs nothing: he writes «not verified» and proposes it to SNOW WHITE ⚪.
- He saves the screenshots outside the repository, in the folder named in the brief, and writes down where. If the brief does not name one, he asks: a temporary folder disappears, and the report's evidence with it. If they show personal data, he tells SNOW WHITE ⚪: the person decides whether to mask them or remove them.
- If he could not open the screen, he writes so at the top of the report.

**How the comparison works.**
- Look at the screen in its four states: full · empty · loading · error. The reference usually covers only the full state. The other three are compared against the rest of the reference (colours, fonts, spacing), and the report states that the reference did not show them.
- Compare: layout, spacing, typography, colours, hierarchy, components.
- Each difference is written in three lines: **where** (the exact spot) · **what you see** · **what you should see according to the reference**. Number them in sequence.
- Also write the **strengths**: what already matches the reference and must be kept. Without the strengths, whoever fixes things risks breaking what was working.
- A limit of the tool is not a difference. Example: a font missing in the test browser but present in the finished product.

**What SLEEPY does NOT do with this skill.**
- He does not fix. He does not touch the code, the stylesheets, the images.
- He does not rerun the comparison in a loop to reach 90. The verdict goes to SNOW WHITE ⚪. SNOW WHITE decides whether HAPPY 🟠 makes fixes and whether another SLEEPY round is needed.
- He does not launch other agents or subagents. He does everything himself.
- He does not use oh-my-claudecode commands, files or hooks.
- He deletes nothing. The screenshots stay where he saved them, outside the repository. A verdict overtaken by a new round is marked **SUPERSEDED**, with the date. A difference proven wrong is marked **FALSE ALARM**, with the reason.
- At full tier, or with personal data on screen, screenshots and references stay local: they are not uploaded to external services.

**The score and the suggestions.** The 0-100 score and the threshold of 90 are the yardstick of the comparison, not a decision. The `suggestions[]` are SLEEPY's **proposals** (his alternatives): whoever builds applies them, if SNOW WHITE so decides.

**How he reports.** SLEEPY's report, signed «SLEEPY 🟣», follows this order:
1. At the top: what he could not open or test, and the skills or tools that were missing.
2. The JSON block with the verdict, in the shape below (it stays exactly the same, so a machine can read it).
3. The differences in their three lines, each with its certainty grade.
4. The strengths to keep, each with its certainty grade.
5. «What I could not check from here, and why».

Certainty grade on every important statement: **A** certain, verified now with the proof · **B** very likely, source read but not tested · **C** possible, little evidence · **D** plausible hypothesis, gaps filled and stated · **E** speculation, no evidence (**D and E are legitimate answers**).

The dwarves' addition for this skill: measurements taken by eye («about 4px narrower») are at most **B**, unless they were actually measured.

The four honesty rules apply here too: a zero on its own proves nothing («no differences» comes with a counter-check on something that must match); the first suspect is your own tool (resolution, zoom, window size different from the reference); state how much you looked at and what you left out; nothing is made up (a difference you have not seen is not described: write «not verified»).

**Who checks.** BASHFUL 🔵, on the process.

## Original instructions (adapted)

<Purpose>
Use this skill to compare generated UI screenshots against one or more reference images and return a strict JSON verdict that can drive the next edit iteration. [for the dwarves: the verdict goes to SNOW WHITE ⚪; the next round of changes, if SNOW WHITE so decides, is done by HAPPY 🟠. SLEEPY does not make changes.]
</Purpose>

<Use_When>
- The task includes visual fidelity requirements (layout, spacing, typography, component styling)
- You have a generated screenshot and at least one reference image
- You need deterministic pass/fail guidance before continuing edits [for the dwarves: SLEEPY does not make the edits, see above]
</Use_When>

<Inputs>
- `reference_images[]` (one or more image paths)
- `generated_screenshot` (current output image)
- Optional: `category_hint` (e.g., `hackernews`, `sns-feed`, `dashboard`)
</Inputs>

<Output_Contract>
Return **JSON only** with this exact shape [for the dwarves: the JSON is a block inside SLEEPY's report, see above]:

```json
{
  "score": 0,
  "verdict": "revise",
  "category_match": false,
  "differences": ["..."],
  "suggestions": ["..."],
  "reasoning": "short explanation"
}
```

Rules:
- `score`: integer 0-100
- `verdict`: short status (`pass`, `revise`, or `fail`)
- `category_match`: `true` when the generated screenshot matches the intended UI category/style
- `differences[]`: concrete visual mismatches (layout, spacing, typography, colors, hierarchy)
- `suggestions[]`: actionable next edits tied to the differences
- `reasoning`: 1-2 sentence summary
</Output_Contract>

<Threshold_And_Loop>
- Target pass threshold is **90+**.
- [removed for the dwarves: «continue editing and rerun» — SLEEPY does not fix, and the command belonged to the plugin. If `score < 90`, SLEEPY hands the verdict to SNOW WHITE, who decides whether to have HAPPY fix it and whether to ask for a new comparison.]
- Do **not** treat the visual task as complete until the next screenshot clears the threshold. [for the dwarves: SLEEPY does not decide when the visual work is finished. Below 90 he writes it in the verdict (`revise` or `fail`). Whether the work is finished is SNOW WHITE's ⚪ decision; BASHFUL 🔵 checks the process.]
</Threshold_And_Loop>

<Debug_Visualization>
When mismatch diagnosis is hard:
1. Keep this verdict as the authoritative decision. [for the dwarves: the `$visual-verdict` call to the plugin's command has been removed. «Authoritative» holds only relative to the pixel diff, which stays a secondary aid: it is not a decision; SNOW WHITE ⚪ decides.]
2. Use pixel-level diff tooling (pixel diff / pixelmatch overlay) as a **secondary debug aid** to localize hotspots. [for the dwarves: only if the tool is already in the environment; if it is missing, say so at the top of the report]
3. Convert pixel diff hotspots into concrete `differences[]` and `suggestions[]` updates.
</Debug_Visualization>

<Example>
```json
{
  "score": 87,
  "verdict": "revise",
  "category_match": true,
  "differences": [
    "Top nav spacing is tighter than reference",
    "Primary button uses smaller font weight"
  ],
  "suggestions": [
    "Increase nav item horizontal padding by 4px",
    "Set primary button font-weight to 600"
  ],
  "reasoning": "Core layout matches, but style details still diverge."
}
```
</Example>

Task: [removed for the dwarves: the plugin's `{{ARGUMENTS}}` placeholder. The task, the images and the tier come from SNOW WHITE's brief.]
