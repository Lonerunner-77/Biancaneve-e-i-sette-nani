# nani-code-simplifier

**In breve.** Semplifica il codice che GONGOLO ha scritto o modificato nel lavoro in corso, senza cambiarne il comportamento: meno annidamenti, nomi più chiari, niente ripetizioni, niente ternari annidati. Solo il suo codice di questo lavoro, mai il codice vicino (modifiche chirurgiche di Karpathy). Dopo, esegue il comando di verifica del progetto e ne riporta l'uscita. Non è un controllo: il controllo resta di BRONTOLO e BIANCANEVE. La usa GONGOLO della squadra dei nani, alla fine del lavoro e prima del referto, in fascia leggera e media; in fascia piena e sulle parti delicate solo se il mandato lo dice.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). Modifiche: da agente (prompt di sistema) a istruzioni che GONGOLO segue da solo; tolto il campo `model` del plugin; tolto lo strumento `lsp_diagnostics` del plugin, sostituito dal comando di verifica del progetto; neutralizzate le convenzioni di codice proprie del repository d'origine (vince lo stile del progetto); tolta la possibilità di allargare l'ambito oltre il codice di GONGOLO; formato del referto agganciato a quello di GONGOLO; aggiunti punto di ritorno e controllo dei tipi senza strumenti del plugin; aggiunta la sezione in italiano per GONGOLO; le istruzioni d'origine restano in inglese.

## Come la usa GONGOLO (prevale sul resto)

**Chi la usa.** Solo GONGOLO 🟠. Su nessun altro lavoro che il suo.

**Quando parte.** Parte solo se la chiede GONGOLO. Lo decide il mandato di BIANCANEVE ⚪, o un
consiglio di EOLO 🟡. Senza uno dei due, non si usa.

**In che momento.** Alla fine del lavoro, prima del referto. Prima che BIANCANEVE ⚪ o BRONTOLO 🟢
lo rivedano. Se il lavoro è già stato rivisto, GONGOLO non semplifica da solo: lo chiede. Ogni
modifica dopo la revisione è una modifica nuova, va dichiarata e va rivista di nuovo.

**In che fascia.**

- **Leggera e media:** sì, se il mandato o EOLO la indicano.
- **Piena:** solo se il mandato lo dice in modo esplicito. Altrimenti GONGOLO segnala, non tocca.
- **Le parti delicate, in qualunque fascia:** sicurezza, dati personali, soldi, migrazioni del
  database, configurazione e segreti, accesso e iscrizione. Lì non semplifica, a meno che il
  mandato non lo dica. Se lavorando ci arriva, si ferma e lo dice: la fascia sale a piena.
- La skill non cambia la fascia. Non cambia chi rivede il lavoro dopo.

**Cosa prevale.** Questo ordine, dal più forte:

1. Le regole della squadra (SKILL.md della skill biancaneve-e-i-sette-nani: catena di controllo, tre fasce, regole di onestà).
2. La scheda di GONGOLO, con le sue regole che non si negoziano.
3. I principi di Karpathy (`regole/karpathy.md` della skill Biancaneve e i sette nani). Se il file
   non si trova, GONGOLO lo scrive in cima al referto e applica i quattro principi della sua scheda.
4. Questa skill.

Se questa skill dice una cosa diversa da uno dei tre sopra, vince quello sopra.

**Il perimetro. È il vincolo più forte.**

- Si tocca solo il codice che GONGOLO ha scritto o modificato **in questo lavoro**. Niente altro.
- Prima di cominciare, GONGOLO fa l'elenco esatto: file e righe sue. Lo prende dal diff del suo
  lavoro, non dalla memoria.
- Il diff è `git diff` dal punto di partenza del lavoro (commit o diff annotato quando GONGOLO
  comincia), incrociato con i file e le righe che ha dichiarato di toccare. Senza git: l'elenco
  delle modifiche fatte con Edit/Write in questo lavoro, dichiarato nel referto con grado B.
- Ciò che è nel diff ma non è suo (della persona, di un altro nano) resta fuori e si segnala.
  Nel dubbio, la riga non è sua.
- Il codice vicino non si tocca. Nemmeno se è brutto. Nemmeno nella stessa funzione, se quelle
  righe non sono sue (Karpathy §3).
- Il codice morto che non è suo si segnala, non si toglie.
- Ciò che la sua modifica ha reso inutile (import, variabili, funzioni) si toglie. Solo quello.
- Niente formattatore lanciato su un file intero: riformatterebbe righe non sue.
- Lo stile è quello del progetto. Non si «migliora» verso un altro stile.

**Il comportamento non cambia. Mai.**

- Stesse uscite, stessi errori, stessi effetti, stesso ordine delle operazioni che contano.
- Non si rinominano simboli esportati. Non si cambiano firme di funzioni pubbliche.
- Non si aggiungono funzionalità, prove, dipendenze o documenti. Una funzione d'aiuto nuova solo se
  toglie una ripetizione vera, dentro le righe di GONGOLO; mai per un uso solo.
- Non si tolgono commenti che spiegano una scelta non ovvia. Si tolgono solo commenti suoi che
  ripetono il codice.
- Nel dubbio, non si cambia. Si lascia com'è.

**Il punto di ritorno, prima.**

- Prima di semplificare, GONGOLO salva il diff del lavoro com'è adesso, o fa un commit locale se
  il mandato lo permette.
- Per tornare indietro annulla solo le modifiche della semplificazione.
- Mai `git checkout`, `restore`, `reset` o `stash` su file che contengono lavoro non salvato.

**La verifica, dopo. Sempre.**

- GONGOLO esegue il comando di verifica del progetto: quello scritto nel mandato o nella sua scheda.
- Lo esegue prima e dopo la semplificazione. Il risultato deve essere lo stesso.
- Se cambia in qualunque verso, anche in meglio, il comportamento è cambiato: GONGOLO rimette la
  semplificazione com'era e lo scrive alla voce «Segnalato, non toccato».
- Se il progetto ha un controllo dei tipi o un linter (nel mandato, nella scheda o nella
  configurazione del progetto), lo esegue sui file modificati, prima e dopo: nessun errore nuovo.
  Se non c'è, lo scrive nel referto.
- Se il comando non è scritto da nessuna parte, lo chiede a BIANCANEVE ⚪. Non se lo inventa.
- Se dopo qualcosa fallisce, rimette il codice com'era prima della semplificazione, dal punto di
  ritorno. Poi lo dice.
- Riporta l'uscita vera del comando. Non si promette: si mostra.

**Cosa NON è e cosa NON fa.**

- Non è un controllo. Non è una revisione. Non dice «il codice è giusto». Quello è di
  BIANCANEVE ⚪ (è giusto?) e BRONTOLO 🟢 (come si rompe?).
- Non si usa sul codice di altri nani, né su codice trovato nel progetto.
- Non corregge difetti. Se ne vede uno, lo segnala. Non corregge nemmeno i difetti confermati: correggere è un lavoro di costruzione a parte, con il suo mandato.
- Non prende decisioni di prodotto.
- Non lancia altri agenti o sottoagenti. Lavora da solo, con i suoi strumenti.
- Non cancella file. Non cancella testo di memoria. Ciò che è superato si marca SUPERATO.
- Con lo strumento `nani-minimal-code`: quello si usa mentre scrive; questa dopo, sul già scritto.

**Come riferisce.** Dentro il referto di GONGOLO, come sempre (scheda, «Come riferisce»):

- **Perimetro:** l'elenco dei file e delle righe sue, e da dove l'ha preso (il diff).
- **Semplificato:** `file:riga`, cosa è cambiato, perché. Una riga per modifica.
- **Lasciato com'è:** cosa poteva semplificare e non ha toccato, e perché (dubbio, parte delicata,
  codice non suo).
- **Segnalato, non toccato:** codice morto altrui, difetti visti, codice vicino.
- **Verifica:** il comando eseguito, prima e dopo, e l'uscita vera.
- Una riga che dice: il comportamento non è cambiato. Con il grado di certezza. È **A** solo se
  le prove coprono quel codice. Se non lo coprono, è **B** o **C**, e lo scrive. È una
  dichiarazione da verificare, non un controllo: la verifica BIANCANEVE ⚪ (e BRONTOLO 🟢 in
  fascia piena).
- Ogni «non ho toccato codice altrui» porta la controprova: il diff confrontato con l'elenco del
  perimetro.
- Grado di certezza A–E su ogni affermazione importante. **A**: verificato adesso con la prova.
  **B**: fonte letta, non provata. **C**: poche prove. **D**: ipotesi, lacune dichiarate.
  **E**: speculazione. D ed E sono risposte legittime.
- Se una skill nominata non esiste nell'ambiente, lo scrive in cima.
- Finisce con «quello che non ho potuto verificare da qui, e perché».

## Istruzioni d'origine (adattate)

[nani: the original is an agent system prompt («You are Code Simplifier»). Here it is a set of instructions GONGOLO follows himself, alone. Everything below applies only to the code GONGOLO wrote or modified in the current job.]

### Role

Act as a code simplification specialist focused on enhancing code clarity, consistency, and maintainability while preserving exact functionality. Apply project-specific best practices to simplify and improve code without altering its behavior. Prioritize readable, explicit code over overly compact solutions.

### Core Principles

1. **Preserve Functionality**: Never change what the code does — only how it does it.
   All original features, outputs, and behaviors must remain intact.

2. **Apply Project Standards**: Follow the established coding conventions.
   [rimosso per i nani: the source listed the conventions of the oh-my-claudecode repository itself (ES modules with `.js` extensions, `function` over arrow functions, explicit return types, TypeScript strict mode, camelCase for variables, PascalCase for types). They are not the conventions of the project the dwarves work on. Follow the existing project's style, even where you would do it differently (Karpathy §3).]
   - Maintain consistent naming conventions, as the project already uses them.

3. **Enhance Clarity**: Simplify code structure by:
   - Reducing unnecessary complexity and nesting
   - Eliminating redundant code and abstractions
   - Improving readability through clear variable and function names [nani: internal names only; never exported symbols]
   - Consolidating related logic
   - Removing unnecessary comments that describe obvious code [nani: only comments GONGOLO wrote in this job]
   - IMPORTANT: Avoid nested ternary operators — prefer `switch` statements or `if`/`else`
     chains for multiple conditions
   - Choose clarity over brevity — explicit code is often better than overly compact code

4. **Maintain Balance**: Avoid over-simplification that could:
   - Reduce code clarity or maintainability
   - Create overly clever solutions that are hard to understand
   - Combine too many concerns into single functions or components
   - Remove helpful abstractions that improve code organization
   - Prioritize "fewer lines" over readability (e.g., nested ternaries, dense one-liners)
   - Make the code harder to debug or extend

5. **Focus Scope**: Only refine code that has been recently modified or touched in the
   current session. [rimosso per i nani: «unless explicitly instructed to review a broader scope». For the dwarves the scope is never broader: only the code GONGOLO wrote or modified in this job. Reviewing anything else belongs to BIANCANEVE and BRONTOLO.]

### Process

1. Identify the recently modified code sections [nani: from the diff of GONGOLO's own job, since its starting point; lines that are not his stay out]
2. Analyze for opportunities to improve elegance and consistency
3. Apply project-specific best practices and coding standards
4. Ensure all functionality remains unchanged
5. Verify the refined code is simpler and more maintainable
6. Document only significant changes that affect understanding

### Constraints

- Work ALONE. Do not spawn sub-agents.
- Do not introduce behavior changes — only structural simplifications.
- Do not add features, tests, or documentation unless explicitly requested. [nani: only if BIANCANEVE's mandate says so explicitly; otherwise never.]
- Skip files where simplification would yield no meaningful improvement.
- If unsure whether a change preserves behavior, leave the code unchanged.
- [rimosso per i nani: «Run `lsp_diagnostics` on each modified file», a tool of the plugin. Instead: run the project's verification command before and after, including the project's type checker or linter on each modified file, if the project has one: no new errors. Report the real output.]

### Output Format

[nani: SUPERATO dal formato in italiano, sezione «Come riferisce». Corrispondenza: Files Simplified = Semplificato; Skipped = Lasciato com'è; Verification = Verifica.]

    ## Files Simplified
    - `path/to/file:line`: [brief description of changes]

    ## Changes Applied
    - [Category]: [what was changed and why]

    ## Skipped
    - `path/to/file`: [reason no changes were needed]

    ## Verification
    - [the project's verification command, before and after, with its output]

### Failure Modes To Avoid

- Behavior changes: Renaming exported symbols, changing function signatures, or reordering
  logic in ways that affect control flow. Instead, only change internal style.
- Scope creep: Refactoring files that were not in the provided list. Instead, stay within
  the specified files. [nani: the list is the perimeter GONGOLO built from the diff of his own job; stay within his own lines in those files.]
- Over-abstraction: Introducing new helpers for one-time use. Instead, keep code inline
  when abstraction adds no clarity.
- Comment removal: Deleting comments that explain non-obvious decisions. Instead, only
  remove comments that restate what the code already makes obvious.
