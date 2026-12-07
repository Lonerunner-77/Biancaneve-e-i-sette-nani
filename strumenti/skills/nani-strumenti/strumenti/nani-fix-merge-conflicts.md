# nani-fix-merge-conflicts

**In breve.** Risolve i conflitti di unione fra rami senza comandi interattivi: avvia l'unione sulla base aggiornata, legge dai commit l'intenzione di ciascun lato, le compone tutte e due, esegue il comando di verifica del progetto sull'albero risolto e lo riporta. Niente push forzati, niente riscrittura della storia di rami altrui, niente modifiche perse: nel dubbio si ferma e chiede. La usa GONGOLO della squadra dei nani, come lavoro di costruzione, nella fascia che dice il mandato (leggera, media o piena; sale a piena se i file in conflitto toccano migrazioni, configurazione e segreti, accesso o soldi). Chi rivede la risoluzione segue la fascia (scheda di GONGOLO); in fascia piena la revisione del codice è di BRONTOLO.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). Modifiche: tolti i campi del plugin `aliases` e `metadata` (i crediti che contenevano sono riportati qui sotto); tolto il push con `--force-with-lease` (niente push forzati per i nani); il rebase limitato ai rami di GONGOLO mai pubblicati; neutralizzati i rimandi alle skill del plugin `babysit` e `why`; gli intenti incompatibili non si decidono da soli: si chiede; aggiunte le salvaguardie su file ignorati e file `assume-unchanged`, SHA della base fissato, unione sempre ferma prima del commit (`--no-ff`), copia del lavoro prima di interrompere, segreti fuori dal referto, file generati solo su mandato; aggiunte note «[nani: …]»; aggiunta la sezione in italiano per GONGOLO; le istruzioni d'origine restano in inglese.

La fonte dichiara, nei suoi metadati, di venire a sua volta da pstack (Lauren Tan, https://github.com/cursor/plugins/tree/main/pstack), portato da Michael Denyer (https://github.com/michael-denyer/pstack-claude); licenza MIT, testo in LICENSE-PSTACK.txt, nella cartella della skill.

## Come la usa GONGOLO (prevale sul resto)

**Chi la usa.** Solo GONGOLO 🟠. È lavoro di costruzione.

**Quando parte.** Solo se la chiede GONGOLO. Lo decide il mandato di BIANCANEVE ⚪, o un consiglio di EOLO 🟡. Senza uno dei due, non si usa.

**In che fascia.** La dice il mandato. Se il mandato non la dice, GONGOLO la chiede prima di cominciare. Nel dubbio si sale. Se un file in conflitto tocca migrazioni del database, configurazione e segreti, accesso e iscrizione, o soldi, GONGOLO si ferma e lo dice: la fascia sale a piena. Anche un'unione su un ramo che va in pubblicazione è fascia piena.

**Cosa prevale.** Dal più forte: le regole della squadra (SKILL.md della skill biancaneve-e-i-sette-nani: catena di controllo, tre fasce, regole di onestà); la scheda di GONGOLO (`schede/gongolo-arancione.md` nella skill biancaneve-e-i-sette-nani); i principi di Karpathy (`regole/karpathy.md`, nella stessa skill); questa skill.

**Prima di cominciare.**

- Controlla `git status`. L'albero di lavoro deve essere pulito. Se ci sono modifiche non salvate, si ferma e chiede. Non le mette da parte da solo, non le scarta.
- Controlla di chi è il ramo. GONGOLO risolve solo sul ramo del suo mandato. Se il ramo è di altri o condiviso, non risolve: lo riferisce a BIANCANEVE ⚪.
- Annota lo SHA di partenza (`git rev-parse HEAD`). Serve per tornare indietro e per il referto.
- Controlla il comando di verifica del progetto. Se né il mandato né la scheda lo indicano, lo chiede prima di cominciare. Non se ne inventa uno.
- Esegue la verifica sullo SHA di partenza, prima dell'unione, e ne annota l'esito. Così distingue i fallimenti già presenti da quelli della risoluzione.
- Controlla il nome del remoto con `git remote` (solo i nomi: `git remote -v` può stampare un token dentro l'indirizzo). Se non è `origin`, usa quello indicato.
- **File con il segno `assume-unchanged` o `skip-worktree`:** `git status` non mostra le loro modifiche locali, e l'unione può sovrascriverle. `git -C "$(git rev-parse --show-toplevel)" ls-files -v | grep '^[a-zS]'` deve essere vuoto (parte dalla radice, da qualunque cartella lo si lanci). Se nomina un file, GONGOLO si ferma e chiede.
- **Il fetch nomina il ramo e deve riuscire:** `git fetch <remoto> <base>`, uscita 0. Un fetch fallito lascia `FETCH_HEAD` vuoto o vecchio, e l'unione risponde «Already up to date» anche se non è vero.
- **File ignorati: `git status` non li mostra, e git li sovrascrive senza avvisare.** Dopo il fetch e prima dell'unione GONGOLO esegue questo controllo, tutto in una chiamata sola (funziona anche con `sh`, e guarda tutto il repository da qualunque cartella lo si lanci):

  ```sh
  B=$(git rev-parse --verify -q 'FETCH_HEAD^{commit}') || { echo "FERMO: FETCH_HEAD non valido o vuoto"; exit 2; }
  T=$(git rev-parse --show-toplevel) || { echo "FERMO: non trovo la radice del repository"; exit 2; }
  [ "$(git -C "$T" ls-files -z -oi --exclude-standard --directory | tr -cd '\n' | wc -c)" -eq 0 ] || { echo "FERMO: un file ignorato ha un a capo nel nome"; exit 2; }
  git -C "$T" ls-files -z -oi --exclude-standard --directory | tr '\0' '\n' | {
    n=0
    while IFS= read -r f; do
      p=${f%/}
      if git rev-parse -q --verify "$B:$p" >/dev/null 2>&1; then echo "COLLISIONE: $f"; n=1; continue; fi
      while case $p in */*) true;; *) false;; esac; do
        p=${p%/*}
        if [ "$(git cat-file -t "$B:$p" 2>/dev/null)" = blob ]; then echo "COLLISIONE: $f (la base ha il file $p)"; n=1; break; fi
      done
    done
    exit $n
  } && echo "NESSUNA COLLISIONE. BASE=$B"
  ```

  Guarda anche lo scambio fra file e cartella (un file ignorato `cache` e una cartella `cache/` nella base) e i sottomoduli della base. Se stampa «COLLISIONE» o «FERMO», GONGOLO si ferma e chiede: l'unione sovrascriverebbe quel file e un `--abort` non lo restituirebbe. Se stampa «NESSUNA COLLISIONE», annota lo SHA scritto dopo `BASE=`: è la base che unisce, e va nel referto.

**Niente comandi interattivi.**

- Mai `git rebase -i`, mai `git add -i` o `-p`, mai `git mergetool`.
- Ogni commit ha il messaggio in riga: `git commit -m "…"`.
- Per `git rebase --continue` usa `GIT_EDITOR=true`, così non si apre un editor.
- Per l'unione usa `git merge --no-ff --no-commit --no-edit <SHA della base>`, con lo SHA annotato dal controllo sui file ignorati scritto per intero (una chiamata nuova non ricorda le variabili, e `FETCH_HEAD` può cambiare). Così l'unione si ferma prima del commit, con o senza conflitti, e non apre l'editor. Senza `--no-ff`, quando il ramo può solo avanzare, git sposta HEAD senza fermarsi e non c'è più niente da interrompere.
- Chiude l'unione con `git commit -m "…"` (il messaggio dice le due intenzioni). Non usa `git merge --continue`.

**Cosa NON fa.**

- Non fa push forzati. Mai: né `--force`, né `--force-with-lease`.
- Non riscrive la storia di rami altrui. Niente rebase, amend o reset su rami che non sono suoi.
- Fa rebase solo su un ramo suo mai pubblicato, e solo se il mandato lo permette. Altrimenti risolve con un commit di unione.
- Non perde modifiche. Mai «tutto nostro» o «tutto loro» (`-X ours`, `-X theirs`, `checkout --ours/--theirs` su un file intero).
- Non usa `git reset --hard`, `git clean`, `git stash drop`, né cancella rami.
- Non sceglie da solo fra due intenzioni incompatibili. Si ferma e chiede a BIANCANEVE ⚪: può essere una decisione di prodotto.
- Non fa push senza mandato. Se il mandato dice push, è un push normale, con l'uscita mascherata perché un errore può stampare il token del remoto: `git push <remoto> <ramo> 2>&1 | sed -E 's#//[^/]*@#//***@#'`.
- Non si rivede da solo. Chi rivede segue la fascia (scheda di GONGOLO): leggera BIANCANEVE ⚪; media BIANCANEVE ⚪ + PISOLO 🟣; piena anche BRONTOLO 🟢, a cui spetta la revisione del codice della risoluzione.
- Non lancia altri agenti o sottoagenti. Lavora da solo, con i suoi strumenti.
- Non cancella file o testo di memoria. Ciò che è superato si marca SUPERATO.
- Conflitto modifica/cancellazione (un lato ha tolto un file che l'altro ha modificato): non decide da solo. Riporta le due intenzioni e chiede a BIANCANEVE ⚪. Se BIANCANEVE ⚪ conferma che il file va tolto, la cancellazione è quella già decisa da un lato dell'unione, non una scelta di GONGOLO; la regola sul non cancellare (file e testo di memoria) resta per tutto il resto.
- Non crea file di prova nell'albero di lavoro.
- **Non porta segreti nel referto.** Se un file in conflitto è di configurazione o può contenere segreti, non usa `git log --merge -p` né `git show` su quel file: usa `git log --merge --stat -- <file>` e legge i messaggi dei commit. Durante un rebase `--merge` non funziona: usa `git log --stat -1 REBASE_HEAD -- <file>` e `git log --stat HEAD -- <file>`. Prima di usare `-p` su un file qualunque, conta le forme di segreto. Nell'unione: `{ git log --merge -p -- <file> 2>/dev/null || echo 'secret: conteggio fallito'; } | grep -ciE -e 'sk_(live|test)_|sk-[A-Za-z0-9_-]{10,}|AKIA|gh[pousr]_|eyJ[A-Za-z0-9_-]{8,}\.|://[^/:@ ]+:[^/@ ]+@|PRIVATE KEY|passw|secret|token'`. Nel rebase: `{ git show REBASE_HEAD -- <file>; git log -p HEAD -- <file>; } | grep -ciE -e 'sk_(live|test)_|sk-[A-Za-z0-9_-]{10,}|AKIA|gh[pousr]_|eyJ[A-Za-z0-9_-]{8,}\.|://[^/:@ ]+:[^/@ ]+@|PRIVATE KEY|passw|secret|token'`. Se non dà 0, il file si tratta come file di segreti. La prima forma non dà mai un falso zero: se il comando fallisce, conta 1. **Il conteggio si ripete ogni volta, subito prima di ogni `-p`:** dopo `git add` di un file risolto, `git log --merge -p -- <file>` non si limita più a quel file e mostra tutti i file dell'unione, segreti compresi. Dopo `git add` le intenzioni si rileggono con l'intervallo esplicito: `git log -p HEAD...MERGE_HEAD -- <file>`. Nel referto scrive `file:riga` e il tipo di valore, mai il valore.

**Nel dubbio si ferma.** Se l'intenzione di un lato non è chiara, si ferma e chiede. Se l'analisi delle intenzioni, la risoluzione o la verifica non si possono completare, interrompe (`git merge --abort` o `git rebase --abort`). **Prima di interrompere salva il lavoro già fatto**, fuori dal repository, nella cartella indicata dal mandato (se manca, la chiede; una cartella temporanea può sparire): `git diff --binary HEAD > "<cartella>/risoluzione.patch"`, più una copia dei file già risolti; per un rebase annota anche `git rev-parse HEAD ORIG_HEAD`. Scrive nel referto dove sta la copia, e nient'altro: la copia può contenere segreti, non si allega e non si cita. A fine lavoro ricorda alla persona che esiste. Poi controlla che HEAD sia tornato allo SHA di partenza, e riferisce. Se si ferma a chiedere lasciando l'unione aperta, o se interrompere non è sicuro, lo dice nel referto.

**File generati.** Rigenera lockfile e simili solo con il comando scritto nel mandato, e dichiara che va in rete. Dove si può, senza script d'installazione (per esempio `npm install --package-lock-only --ignore-scripts`). Se il mandato non dà il comando, si ferma e chiede.

**Dopo la risoluzione.** Prima legge la definizione del comando di verifica e dei suoi agganci (pre e post) nell'albero unito: se l'unione li ha cambiati, lo dice a BIANCANEVE ⚪ prima di lanciarli, perché è codice arrivato dalla base. Poi esegue il comando di verifica del progetto (quello del mandato o della scheda). Riporta nel referto il comando e l'uscita, accanto all'esito sullo SHA di partenza. Non si promette: si mostra.

**Come riferisce.**

- Ramo, base, SHA di partenza, SHA della base unita, SHA finale.
- Elenco dei file in conflitto. Per ciascuno: cosa voleva la base, cosa voleva il ramo, e come le ha composte.
- I file generati rigenerati, con il comando usato e la rete dichiarata.
- L'esito del controllo sui file ignorati, e dove sta la copia del lavoro se ha interrotto.
- Ogni punto dove si è fermato a chiedere, e la risposta ricevuta.
- Se si è fermato a integrazione in corso: `MERGE_HEAD`/`REBASE_HEAD` attivo ed elenco dei file ancora in conflitto.
- Il comando di verifica eseguito, e l'uscita (prima e dopo l'unione).
- Grado di certezza A–E su ogni affermazione importante. **A**: verificato adesso con la prova. **B**: fonte letta, non provata. **C**: poche prove. **D**: ipotesi, lacune dichiarate. **E**: speculazione. D ed E sono risposte legittime.
- Ogni «non ci sono altri conflitti» porta la controprova: per esempio `git diff --name-only --diff-filter=U` vuoto, e `grep` dei segni `<<<<<<<` vuoto. La controprova del grep si fa sui file in conflitto prima di risolverli (deve trovare i segni), oppure su un file fuori dal repository (cartella temporanea); mai su file di prova nell'albero di lavoro. Dice quanto ha guardato davvero.
- Se una skill nominata non esiste nell'ambiente, lo scrive in cima.
- Finisce con «quello che non ho potuto verificare da qui, e perché».

## Istruzioni d'origine (adattate)

# Fix Merge Conflicts

A conflict is two intents meeting in one file. Resolution that flattens
either intent is a bug with a clean git status.

## Workflow

1. **Establish ownership**: you resolve conflicts on a branch you own, against
   a base others own. Conflicts on a shared branch get reported to the
   owner, not resolved unilaterally.
   [nani: «reported to the owner» means reported to BIANCANEVE in GONGOLO's referto.]
2. **Start the approved integration first**: fetch the remote base
   (`git fetch origin <base>`) and merge the fetched SHA — `git merge
   FETCH_HEAD` (or the project's rebase convention, when the caller has not
   constrained it) — so the conflicts you inspect match what GitHub
   reported; a local base ref can be absent or behind `origin/<base>`, and
   `git merge` never refreshes it implicitly. A `mergeable: conflicting`
   answer from the remote, or a clean local branch, has no `MERGE_HEAD` —
   `git log --merge` before integrating exits 128.
   [nani: rebase only on GONGOLO's own branch that was never pushed, and only if the mandate allows it; otherwise merge. Working tree must be clean before starting. The caller = BIANCANEVE's mandate (see step 3). If the remote is not `origin`, use the one shown by `git remote` (names only: `-v` can print a token). The fetch names the branch and must exit 0. Before merging, run the checks of «Prima di cominciare» (assume-unchanged files; ignored files that collide with the base, file/directory swaps included) and note the base SHA they print. Merge with `git merge --no-ff --no-commit --no-edit <base SHA>` so the merge always stops before the commit and no editor opens.]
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
   [nani: "caller" = BIANCANEVE's mandate. If the mandate only asks to look, GONGOLO does not start the integration and uses the explicit ranges. On configuration or secret files never use `-p` or `git show`: use `git log --merge --stat -- <file>` (during a rebase: `git log --stat -1 REBASE_HEAD -- <file>` and `git log --stat HEAD -- <file>`), so no value is printed. On any other file, count secret shapes before using `-p` (see «Cosa NON fa»).]
4. **Resolve**: the default is both-intent-preserving — base side's change
   and branch side's change both survive, composed. When the intents are
   genuinely incompatible, the base (upstream) intent wins on shared
   surfaces and the branch adapts, and the override is reported with its
   reason.
   [nani: GONGOLO does not apply this override on his own. When intents are genuinely incompatible he stops, reports both intents and the proposed override with its reason, and asks BIANCANEVE before choosing.]
5. **Validate**: run the project's checks (build/test/lint at minimum) on
   the resolved tree. A resolution that compiles but breaks a test took the
   wrong side somewhere.
   If intent analysis, resolution, or validation cannot complete after a
   merge starts, run `git merge --abort`; after a rebase starts, run
   `git rebase --abort`. If abort is unsafe or unavailable, stop and hand off
   the repository with the active `MERGE_HEAD`/`REBASE_HEAD` and conflict list
   explicitly reported.
   [nani: before any abort, save the work done outside the repository (`git diff --binary HEAD > "<folder>/risoluzione.patch"`, see «Nel dubbio si ferma»). Read the definition of the verification command in the merged tree before running it. The project's verification command and its output go in the referto.]
6. **Finalize**: for a rebase, stage each resolved file and run
   `git rebase --continue` repeatedly until `git status` shows no active
   rebase. Validate that final tree before pushing. Then commit the resolution with a message naming what each side
   wanted. No force-push to shared branches, ever [nani: no force-push of any kind, on any branch]; [rimosso per i nani: «a rebased own-branch uses `--force-with-lease`» — i nani non fanno push forzati, di nessun tipo] [rimosso per i nani: eccezione legata alla skill del plugin `babysit`, che i nani non hanno] [nani: merge-commit resolution is the default path, and the only path once the branch has been pushed.]
   [nani: use `GIT_EDITOR=true git rebase --continue` and `git commit -m` so no editor opens (not `git merge --continue`); push only if the mandate says so, never forced.]

## Rules

- Never resolve by "take ours/theirs" wholesale; that is choosing a winner,
  not resolving.
- Generated files (lockfiles, snapshots) regenerate rather than
  hand-merge. [nani: only with the command written in the mandate, network declared, without install scripts where possible; otherwise stop and ask.]
- The resolution commit's message states the two intents it composed —
  the next archaeologist [rimosso per i nani: rimando alla skill del plugin `why`] will need it.
