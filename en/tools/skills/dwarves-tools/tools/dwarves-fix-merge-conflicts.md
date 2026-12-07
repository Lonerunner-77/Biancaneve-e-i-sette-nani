# dwarves-fix-merge-conflicts

**In short.** Resolves merge conflicts between branches without interactive commands: it starts the merge on the updated base, reads each side's intent from the commits, composes both, runs the project's verification command on the resolved tree and reports it. No force-pushes, no rewriting the history of other people's branches, no lost changes: when in doubt it stops and asks. Used by HAPPY of the dwarves' team, as building work, in the tier the brief sets (light, medium or full; it goes up to full if the conflicting files touch migrations, configuration and secrets, access or money). Who reviews the resolution depends on the tier (HAPPY's card); in full tier the code review belongs to GRUMPY.

Derived from oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, MIT license (text in LICENSE-OMC.txt, in the dwarves-tools skill folder). Changes: removed the plugin fields `aliases` and `metadata` (the credits they held are given below); removed the push with `--force-with-lease` (no force-pushes for the dwarves); rebase limited to HAPPY's own branches that were never pushed; neutralised the pointers to the plugin's `babysit` and `why` skills; incompatible intents are not settled alone: he asks; added safeguards for ignored files and `assume-unchanged` files, a pinned base SHA, a merge that always stops before the commit (`--no-ff`), a copy of the work before aborting, secrets kept out of the report, generated files only on a brief; added «[dwarves: …]» notes; added the section for HAPPY; the original instructions stay in English.

The source states, in its metadata, that it comes in turn from pstack (Lauren Tan, https://github.com/cursor/plugins/tree/main/pstack), ported by Michael Denyer (https://github.com/michael-denyer/pstack-claude); MIT license, text in LICENSE-PSTACK.txt, in the skill folder.

## How HAPPY uses it (overrides the rest)

**Who uses it.** Only HAPPY 🟠. It is building work.

**When it starts.** Only if HAPPY asks for it. That is decided by SNOW WHITE ⚪'s brief, or by advice from SNEEZY 🟡. Without one of the two, it is not used.

**In which tier.** The brief sets it. If the brief does not set it, HAPPY asks for it before starting. When in doubt, go up. If a conflicting file touches database migrations, configuration and secrets, access and sign-up, or money, HAPPY stops and says so: the tier goes up to full. A merge on a branch that is going to be released is also full tier.

**What prevails.** Strongest first: the team rules (SKILL.md of the snow-white-and-the-seven-dwarfs skill: chain of checks, three tiers, honesty rules); HAPPY's card (`cards/happy-orange.md` in the snow-white-and-the-seven-dwarfs skill); Karpathy's principles (`rules/karpathy.md`, in the same skill); this skill.

**Before starting.**

- He checks `git status`. The working tree must be clean. If there are unsaved changes, he stops and asks. He does not set them aside on his own, and does not discard them.
- He checks who owns the branch. HAPPY resolves only on the branch named in his brief. If the branch belongs to others or is shared, he does not resolve: he reports it to SNOW WHITE ⚪.
- He notes the starting SHA (`git rev-parse HEAD`). It is needed to go back and for the report.
- He checks the project's verification command. If neither the brief nor the card names it, he asks for it before starting. He does not make one up.
- He runs the verification on the starting SHA, before the merge, and notes the result. That way he can tell failures that were already there from failures caused by the resolution.
- He checks the remote's name with `git remote` (names only: `git remote -v` can print a token inside the address). If it is not `origin`, he uses the one shown.
- **Files flagged `assume-unchanged` or `skip-worktree`:** `git status` does not show their local changes, and the merge can overwrite them. `git -C "$(git rev-parse --show-toplevel)" ls-files -v | grep '^[a-zS]'` must be empty (it starts from the root, whichever folder it is run from). If it names a file, HAPPY stops and asks.
- **The fetch names the branch and must succeed:** `git fetch <remote> <base>`, exit code 0. A failed fetch leaves `FETCH_HEAD` empty or stale, and the merge answers «Already up to date» even when that is not true.
- **Ignored files: `git status` does not show them, and git overwrites them without warning.** After the fetch and before the merge, HAPPY runs this check, all in a single call (it also works with `sh`, and covers the whole repository whichever folder it is run from):

  ```sh
  B=$(git rev-parse --verify -q 'FETCH_HEAD^{commit}') || { echo "STOP: FETCH_HEAD invalid or empty"; exit 2; }
  T=$(git rev-parse --show-toplevel) || { echo "STOP: cannot find the repository root"; exit 2; }
  [ "$(git -C "$T" ls-files -z -oi --exclude-standard --directory | tr -cd '\n' | wc -c)" -eq 0 ] || { echo "STOP: an ignored file has a newline in its name"; exit 2; }
  git -C "$T" ls-files -z -oi --exclude-standard --directory | tr '\0' '\n' | {
    n=0
    while IFS= read -r f; do
      p=${f%/}
      if git rev-parse -q --verify "$B:$p" >/dev/null 2>&1; then echo "COLLISION: $f"; n=1; continue; fi
      while case $p in */*) true;; *) false;; esac; do
        p=${p%/*}
        if [ "$(git cat-file -t "$B:$p" 2>/dev/null)" = blob ]; then echo "COLLISION: $f (the base has the file $p)"; n=1; break; fi
      done
    done
    exit $n
  } && echo "NO COLLISION. BASE=$B"
  ```

  It also catches a file swapped with a folder (an ignored file `cache` and a folder `cache/` in the base) and the base's submodules. If it prints «COLLISION» or «STOP», HAPPY stops and asks: the merge would overwrite that file and an `--abort` would not bring it back. If it prints «NO COLLISION», he notes the SHA written after `BASE=`: it is the base he merges, and it goes in the report.

**No interactive commands.**

- Never `git rebase -i`, never `git add -i` or `-p`, never `git mergetool`.
- Every commit has its message inline: `git commit -m "…"`.
- For `git rebase --continue` he uses `GIT_EDITOR=true`, so no editor opens.
- For the merge he uses `git merge --no-ff --no-commit --no-edit <base SHA>`, with the SHA noted by the ignored-files check written out in full (a new call does not remember variables, and `FETCH_HEAD` can change). That way the merge stops before the commit, with or without conflicts, and does not open the editor. Without `--no-ff`, when the branch can only fast-forward, git moves HEAD without stopping and there is nothing left to abort.
- He closes the merge with `git commit -m "…"` (the message states the two intents). He does not use `git merge --continue`.

**What he does NOT do.**

- He does not force-push. Ever: neither `--force` nor `--force-with-lease`.
- He does not rewrite the history of other people's branches. No rebase, amend or reset on branches that are not his.
- He rebases only on a branch of his own that was never pushed, and only if the brief allows it. Otherwise he resolves with a merge commit.
- He does not lose changes. Never «all ours» or «all theirs» (`-X ours`, `-X theirs`, `checkout --ours/--theirs` on a whole file).
- He does not use `git reset --hard`, `git clean`, `git stash drop`, and does not delete branches.
- He does not choose on his own between two incompatible intents. He stops and asks SNOW WHITE ⚪: it may be a product decision.
- He does not push without a brief. If the brief says push, it is a normal push, with the output masked because an error can print the remote's token: `git push <remote> <branch> 2>&1 | sed -E 's#//[^/]*@#//***@#'`.
- He does not review his own work. Who reviews depends on the tier (HAPPY's card): light, SNOW WHITE ⚪; medium, SNOW WHITE ⚪ + SLEEPY 🟣; full, GRUMPY 🟢 as well, who is responsible for the code review of the resolution.
- Does not launch other agents or subagents. He works alone, with his own tools.
- He does not delete files or memory text. Whatever is superseded is marked SUPERSEDED.
- Modify/delete conflict (one side removed a file the other side changed): he does not decide on his own. He reports the two intents and asks SNOW WHITE ⚪. If SNOW WHITE ⚪ confirms the file must go, the deletion is the one already decided by one side of the merge, not HAPPY's choice; the rule against deleting (files and memory text) still holds for everything else.
- He does not create test files in the working tree.
- **He keeps secrets out of the report.** If a conflicting file is a configuration file or may contain secrets, he does not use `git log --merge -p` or `git show` on that file: he uses `git log --merge --stat -- <file>` and reads the commit messages. During a rebase `--merge` does not work: he uses `git log --stat -1 REBASE_HEAD -- <file>` and `git log --stat HEAD -- <file>`. Before using `-p` on any file, he counts the secret shapes. In a merge: `{ git log --merge -p -- <file> 2>/dev/null || echo 'secret: count failed'; } | grep -ciE -e 'sk_(live|test)_|sk-[A-Za-z0-9_-]{10,}|AKIA|gh[pousr]_|eyJ[A-Za-z0-9_-]{8,}\.|://[^/:@ ]+:[^/@ ]+@|PRIVATE KEY|passw|secret|token'`. In a rebase: `{ git show REBASE_HEAD -- <file>; git log -p HEAD -- <file>; } | grep -ciE -e 'sk_(live|test)_|sk-[A-Za-z0-9_-]{10,}|AKIA|gh[pousr]_|eyJ[A-Za-z0-9_-]{8,}\.|://[^/:@ ]+:[^/@ ]+@|PRIVATE KEY|passw|secret|token'`. If it does not return 0, the file is treated as a secrets file. The first form never gives a false zero: if the command fails, it counts 1. **The count is repeated every time, right before each `-p`:** after `git add` of a resolved file, `git log --merge -p -- <file>` no longer limits itself to that file and shows every file in the merge, secrets included. After `git add`, the intents are re-read with the explicit range: `git log -p HEAD...MERGE_HEAD -- <file>`. In the report he writes `file:line` and the kind of value, never the value.

**When in doubt, he stops.** If one side's intent is unclear, he stops and asks. If the intent analysis, the resolution or the verification cannot be completed, he aborts (`git merge --abort` or `git rebase --abort`). **Before aborting he saves the work already done**, outside the repository, in the folder named in the brief (if there is none, he asks for one; a temporary folder may disappear): `git diff --binary HEAD > "<folder>/resolution.patch"`, plus a copy of the files already resolved; for a rebase he also notes `git rev-parse HEAD ORIG_HEAD`. In the report he writes where the copy is, and nothing else: the copy may contain secrets, so it is not attached or quoted. At the end of the job he reminds the person that it exists. Then he checks that HEAD is back on the starting SHA, and reports. If he stops to ask and leaves the merge open, or if aborting is not safe, he says so in the report.

**Generated files.** He regenerates lock files and the like only with the command written in the brief, and states that it goes on the network. Where possible, without install scripts (for example `npm install --package-lock-only --ignore-scripts`). If the brief does not give the command, he stops and asks.

**After the resolution.** First he reads the definition of the verification command and its hooks (pre and post) in the merged tree: if the merge changed them, he tells SNOW WHITE ⚪ before running them, because that is code that came from the base. Then he runs the project's verification command (the one in the brief or the card). In the report he gives the command and its output, next to the result on the starting SHA. No promises: he shows it.

**How he reports.**

- Branch, base, starting SHA, SHA of the merged base, final SHA.
- List of conflicting files. For each one: what the base wanted, what the branch wanted, and how he composed them.
- The generated files he regenerated, with the command used and the network use stated.
- The result of the ignored-files check, and where the copy of the work is if he aborted.
- Every point where he stopped to ask, and the answer he got.
- If he stopped mid-integration: the active `MERGE_HEAD`/`REBASE_HEAD` and the list of files still in conflict.
- The verification command run, and its output (before and after the merge).
- Certainty grade A–E on every important claim. **A**: verified just now with evidence. **B**: source read, not tested. **C**: little evidence. **D**: hypothesis, gaps stated. **E**: speculation. D and E are legitimate answers.
- Every «there are no other conflicts» comes with its counter-check: for example an empty `git diff --name-only --diff-filter=U`, and an empty `grep` for the `<<<<<<<` markers. The counter-check of the grep is done on the conflicting files before resolving them (it must find the markers), or on a file outside the repository (temporary folder); never on test files in the working tree. He says how much he actually looked at.
- If a named skill does not exist in the environment, he writes so at the top.
- It ends with «what I could not verify from here, and why».

## Original instructions (adapted)

# Fix Merge Conflicts

A conflict is two intents meeting in one file. Resolution that flattens
either intent is a bug with a clean git status.

## Workflow

1. **Establish ownership**: you resolve conflicts on a branch you own, against
   a base others own. Conflicts on a shared branch get reported to the
   owner, not resolved unilaterally.
   [dwarves: «reported to the owner» means reported to SNOW WHITE in HAPPY's report.]
2. **Start the approved integration first**: fetch the remote base
   (`git fetch origin <base>`) and merge the fetched SHA — `git merge
   FETCH_HEAD` (or the project's rebase convention, when the caller has not
   constrained it) — so the conflicts you inspect match what GitHub
   reported; a local base ref can be absent or behind `origin/<base>`, and
   `git merge` never refreshes it implicitly. A `mergeable: conflicting`
   answer from the remote, or a clean local branch, has no `MERGE_HEAD` —
   `git log --merge` before integrating exits 128.
   [dwarves: rebase only on HAPPY's own branch that was never pushed, and only if the brief allows it; otherwise merge. Working tree must be clean before starting. The caller = SNOW WHITE's brief (see step 3). If the remote is not `origin`, use the one shown by `git remote` (names only: `-v` can print a token). The fetch names the branch and must exit 0. Before merging, run the checks of «Before starting» (assume-unchanged files; ignored files that collide with the base, file/directory swaps included) and note the base SHA they print. Merge with `git merge --no-ff --no-commit --no-edit <base SHA>` so the merge always stops before the commit and no editor opens.]
3. **Read both intents**: `git log --merge -p -- <file>` for each conflicted
   file once the merge is in progress — what did each side change and why
   (commit messages are evidence). Conflict markers show the what; the
   commits show the why. On the rebase path there is no `MERGE_HEAD` —
   `git log --merge` reads nothing there; read the topic side with
   `git show REBASE_HEAD -- <file>` (the dotted range `REBASE_HEAD..HEAD`
   excludes the topic commit itself, so it shows only the base side) and
   the base side with `git log -p HEAD -- <file>` until the rebase
   continues. When the caller forbids starting an integration at all (e.g.
   read-only inspection), compare explicit ranges instead:
   `git log -p <base>...HEAD -- <file>`.
   [dwarves: "caller" = SNOW WHITE's brief. If the brief only asks to look, HAPPY does not start the integration and uses the explicit ranges. On configuration or secret files never use `-p` or `git show`: use `git log --merge --stat -- <file>` (during a rebase: `git log --stat -1 REBASE_HEAD -- <file>` and `git log --stat HEAD -- <file>`), so no value is printed. On any other file, count secret shapes before using `-p` (see «What he does NOT do»).]
4. **Resolve**: the default is both-intent-preserving — base side's change
   and branch side's change both survive, composed. When the intents are
   genuinely incompatible, the base (upstream) intent wins on shared
   surfaces and the branch adapts, and the override is reported with its
   reason.
   [dwarves: HAPPY does not apply this override on his own. When intents are genuinely incompatible he stops, reports both intents and the proposed override with its reason, and asks SNOW WHITE before choosing.]
5. **Validate**: run the project's checks (build/test/lint at minimum) on
   the resolved tree. A resolution that compiles but breaks a test took the
   wrong side somewhere.
   If intent analysis, resolution, or validation cannot complete after a
   merge starts, run `git merge --abort`; after a rebase starts, run
   `git rebase --abort`. If abort is unsafe or unavailable, stop and hand off
   the repository with the active `MERGE_HEAD`/`REBASE_HEAD` and conflict list
   explicitly reported.
   [dwarves: before any abort, save the work done outside the repository (`git diff --binary HEAD > "<folder>/resolution.patch"`, see «When in doubt, he stops»). Read the definition of the verification command in the merged tree before running it. The project's verification command and its output go in the report.]
6. **Finalize**: for a rebase, stage each resolved file and run
   `git rebase --continue` repeatedly until `git status` shows no active
   rebase. Validate that final tree before pushing. Then commit the resolution with a message naming what each side
   wanted. No force-push to shared branches, ever [dwarves: no force-push of any kind, on any branch]; [removed for the dwarves: «a rebased own-branch uses `--force-with-lease`» — the dwarves do not force-push, of any kind] [removed for the dwarves: an exception tied to the plugin's `babysit` skill, which the dwarves do not have] [dwarves: merge-commit resolution is the default path, and the only path once the branch has been pushed.]
   [dwarves: use `GIT_EDITOR=true git rebase --continue` and `git commit -m` so no editor opens (not `git merge --continue`); push only if the brief says so, never forced.]

## Rules

- Never resolve by "take ours/theirs" wholesale; that is choosing a winner,
  not resolving.
- Generated files (lockfiles, snapshots) regenerate rather than
  hand-merge. [dwarves: only with the command written in the brief, network declared, without install scripts where possible; otherwise stop and ask.]
- The resolution commit's message states the two intents it composed —
  the next archaeologist [removed for the dwarves: pointer to the plugin's `why` skill] will need it.
