# nani-blast-radius

**In breve.** Solo per BRONTOLO della squadra dei nani, su mandato di BIANCANEVE o consiglio di EOLO. Mappa che cosa può rompere una modifica oltre il diff: trova chi dipende dalla parte cambiata, lo classifica (certo, probabile, improbabile, non verificato) e prova i casi certi e probabili eseguendo in sola lettura i loro controlli. BRONTOLO la usa prima di modifiche rischiose o cambi di firma, in fascia piena; o, con mandato di BIANCANEVE, in qualunque fascia quando la persona ha chiesto espressamente cosa può rompere una modifica. BRONTOLO riferisce e dà alternative, non corregge niente. Si affianca alle skill già precaricate nella sua scheda, senza sostituirle. Non lancia altri agenti.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). Modifiche: tolti `aliases` e `metadata` dal frontmatter (i crediti restano nel corpo); lo strumento MCP `ast_grep_search` del plugin neutralizzato; i controlli si eseguono solo in sola lettura; il rinvio alla skill `execute` del plugin sostituito dal giro dei nani (BIANCANEVE → GONGOLO); aggiunta la sezione per BRONTOLO; uso limitato alla fascia piena o alla richiesta esplicita della persona, come vuole la scheda di BRONTOLO.

## Come la usa BRONTOLO (prevale sul resto)

**Chi la usa.** Solo BRONTOLO 🟢. Solo sulla modifica indicata nel mandato.

**Quando parte.** Parte solo se la chiede BRONTOLO. Lo decide il mandato di BIANCANEVE ⚪, o un
consiglio di EOLO 🟡. Senza uno dei due, non si usa.

**Su cosa.** Prima di una modifica rischiosa. Prima di un cambio di firma, di forma dei dati, di
un comportamento che altro codice usa. Prima di un aggiornamento di dipendenza, di un valore di
configurazione cambiato, di una migrazione. O quando la persona chiede «cosa può rompere?».

**In che fascia.** Piena. Sotto la piena, solo se la persona ha chiesto espressamente «cosa può
rompere?» (scheda di BRONTOLO, «Quando giri»). La skill non fa entrare BRONTOLO in fascia media
per altre vie: sotto la piena il lavoro di GONGOLO 🟠 lo rivede BIANCANEVE ⚪, e in fascia media lo prova anche PISOLO 🟣. La fascia la
dice il mandato. Se il mandato non la dice, BRONTOLO la chiede prima di cominciare. Se la mappa tocca
migrazioni, configurazione e segreti, accesso e iscrizione, o soldi, BRONTOLO si ferma e lo dice:
la fascia sale a piena.

**Cosa prevale.** Questo ordine, dal più forte:

1. Le regole della squadra (SKILL.md della skill biancaneve-e-i-sette-nani: catena di controllo, tre fasce, regole di onestà).
2. La scheda di BRONTOLO.
3. Le skill della scheda di BRONTOLO, precaricate e su richiesta (`security-review` e le altre della
   tabella delle skill; lo strumento fratello `nani-security-reviewer` solo se il mandato o EOLO lo
   nomina), ognuna nel suo campo.
4. Questa skill.

Se questa skill dice una cosa diversa da uno di quelli sopra, vince quello sopra. Questa skill
aggiunge solo la mappa di chi dipende dalla modifica. Non sostituisce la revisione del codice.
Se la mappa tocca segreti o accesso, la revisione di sicurezza la fa `security-review`, non questa
skill.

**Sola lettura: cosa BRONTOLO può eseguire.**

- Ricerche: `grep -rn` (o `rg` se presente), `git grep`, `git log`, `git diff`, lettura di file.
- Controlli che non scrivono. L'elenco è chiuso:
  - controllo dei tipi senza uscita, con cache e uscite fuori dal repository (es.
    `tsc --noEmit --incremental false`; `mypy --cache-dir=<scratchpad>`;
    `CARGO_TARGET_DIR=<scratchpad> cargo check --locked --offline`; `go vet`);
  - prove unitarie esistenti in una forma che non scrive (es. `jest --ci`,
    `python -B -m pytest -p no:cacheprovider`), senza aggiornare istantanee e senza scrivere la
    copertura nel repository;
  - un comando che esercita il percorso senza scrivere niente: né file del progetto, né memoria,
    né database, né servizi esterni.
- Anche i controlli dell'elenco valgono solo così. Cache e cartelle di build dentro il repository
  contano come scrittura. Prima e dopo il controllo, BRONTOLO guarda `git status --porcelain`, e fa due confronti che partono dalla radice del repository. Prima: `touch "<cartella fuori>/prima"` e `git -C "$(git rev-parse --show-toplevel)" ls-files -o | sort > "<cartella fuori>/elenco-prima"`. Dopo, devono essere vuoti tutti e due: `find "$(git rev-parse --show-toplevel)" -cnewer "<cartella fuori>/prima" -not -name .git -not -path '*/.git/*'` e `git -C "$(git rev-parse --show-toplevel)" ls-files -o | sort | diff "<cartella fuori>/elenco-prima" -`. Il primo vede i file nuovi, riscritti o copiati con una data vecchia (una cartella nell'elenco vuol dire che lì un file è stato creato o tolto); il secondo nomina i file comparsi o spariti. Non guardano dentro `.git`. `git status` da solo non mostra le cartelle ignorate, dove cache e build scrivono. Se
  dopo è diverso da prima, lo dichiara nel referto.
- Niente compilazione dentro il progetto. Si compila solo se l'uscita va in una cartella
  temporanea fuori dal repository (es. `--outDir` o `CARGO_TARGET_DIR` sullo scratchpad). Se no,
  si segna «non verificato».
- Niente prove d'integrazione o e2e che toccano database, rete o servizi esterni.
- Prima di lanciare uno script del progetto (`npm run …`, `make …`), BRONTOLO ne legge la
  definizione e gli agganci pre/post. Se cancella o scrive, non lo esegue.
- Prima di eseguire un controllo, BRONTOLO si chiede: scrive qualcosa? Se scrive file del
  progetto, la memoria, un database o un servizio esterno, non lo esegue. Se non sa se scrive, lo
  segna «non verificato» e lo propone a BIANCANEVE ⚪.

**Cosa NON fa BRONTOLO con questa skill.**

- Non corregge niente. Non modifica codice, prove, configurazione, memoria.
- Non usa opzioni che riscrivono: niente `--fix`, `-u`, `--update-snapshots`, `--write`.
- Non installa dipendenze e non aggiorna i file di blocco delle versioni.
- Non esegue migrazioni, semi di dati, pubblicazioni, invii, chiamate che scrivono fuori.
- Non tocca i servizi esterni. Quelli sono di EOLO 🟡.
- Non lancia altri agenti o sottoagenti. Lavora da solo.
- Non cancella file né testo. Ciò che è superato si marca SUPERATO.
- Se un controllo serve ma non è sicuro in sola lettura, non lo esegue. Lo segna «non
  verificato», dice perché, e lo propone a BIANCANEVE ⚪.

**Le regole di onestà, qui.**

- Un dipendente «non trovato» non prova niente. La controprova: lo stesso setaccio deve trovare
  la definizione del simbolo cambiato. Si scrive quale controprova si è fatta.
- Il primo sospettato è lo strumento. Una ricerca che rispetta `.gitignore` salta file. Una
  ricerca testuale manca gli usi per nome costruito, i file generati, la configurazione.
- Si dichiara quanto si è guardato: cartelle, tipi di file, cosa è rimasto fuori.

**Come riferisce.** Nel referto di BRONTOLO, firmato «BRONTOLO 🟢»:

- La superficie cambiata, voce per voce.
- I conteggi: certi (diretti), probabili (indiretti), improbabili, non verificati. Nelle
  istruzioni d'origine sono «certain», «likely», «unlikely», «unverified». «Certo» vuol dire solo
  «chiama direttamente la superficie cambiata»: non è il grado A. Queste classi non coincidono
  con i gradi A–E.
- Per ogni impatto certo o probabile: il controllo eseguito, il comando, l'uscita vera.
- Ogni affermazione con il grado A–E. Un impatto provato adesso, con l'uscita, è A. Un impatto
  letto nel codice ma non eseguito è B o C. «Improbabile» non vuol dire «sicuro».
- Per ogni rottura seria, almeno un'alternativa: come fare la modifica senza rompere.
- Le correzioni non le fa lui: vanno a BIANCANEVE ⚪, che dà il mandato a GONGOLO 🟠.
- Il referto finisce con «quello che non ho potuto verificare da qui, e perché».

## Istruzioni d'origine (adattate)

Original credits from the source's metadata: impact-analysis from pstack by Lauren Tan
(https://github.com/cursor/plugins/tree/main/pstack); port pstack-claude by Michael Denyer
(https://github.com/michael-denyer/pstack-claude). [nani: licenza MIT di pstack in LICENSE-PSTACK.txt, nella cartella della skill.]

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
   [rimosso per i nani: lo strumento MCP `ast_grep_search` è del plugin; si usa una ricerca
   strutturale solo se già presente nell'ambiente, altrimenti lo si dichiara nel referto]
   to catch structural uses text search misses;
   follow re-exports one more hop than feels necessary.
3. **Classify each dependent**:
   - **certain** — calls the changed surface directly
   - **likely** — consumes a type or format the change touches
   - **unlikely** — shares a module but not the surface
4. **Prove what you can**: for every certain and likely impact, run the
   exact check that would catch the break — its test, its typecheck, its
   build, or a one-off command exercising the path — [adattato per i nani: only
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
  [rimosso per i nani: la skill `execute` del plugin] BIANCANEVE, who mandates GONGOLO.
