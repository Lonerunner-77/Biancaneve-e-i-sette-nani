# nani-principles

**In breve.** Solo per MAMMOLO della squadra dei nani, su mandato di BIANCANEVE o consiglio di EOLO. Ventiquattro principi di lavoro, ciascuno assegnato a un nano. MAMMOLO la usa per controllare il processo: segnala quale principio un lavoro o un referto ha saltato, senza correggere e senza scrivere la memoria; BIANCANEVE può leggerla quando scrive un piano. Quando gira MAMMOLO: giro settimanale, due referti che si contraddicono, lavori di fascia piena; non sui lavori singoli di fascia leggera o media. Non cambia i mandati né le skill dei nani. Non ferma la consegna e non lancia altri agenti.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). La raccolta dei principi viene da pstack di Lauren Tan (https://github.com/cursor/plugins/tree/main/pstack), adattata in pstack-claude da Michael Denyer (https://github.com/michael-denyer/pstack-claude) (licenza MIT, testo in LICENSE-PSTACK.txt, nella cartella della skill). Modifiche: tolti `aliases` e `metadata` (crediti spostati qui); «lane» del plugin rimappate ai nani; neutralizzati i rimandi a skill e meccanismi del plugin e la delega a sottoagenti; annotati «delete» e «never block on the human»; annotati i principi di GONGOLO che toccano Karpathy; i principi non entrano nei mandati (la tabella dice chi guarda quale riga); il titolo «Delegation» rinominato; aggiunta la sezione per MAMMOLO; l'origine resta in inglese.

## Come la usa MAMMOLO (prevale sul resto)

**Chi la usa.** MAMMOLO 🔵, per controllare il processo. BIANCANEVE ⚪ può leggerla quando scrive un piano (Foundational Thinking, Outcome-oriented execution, Sequence work into verifiable units, Exhaust the design space), senza copiarla nei mandati. Per il resto la legge quando MAMMOLO cita un principio nel referto. Questo non la fa partire: la avvia solo MAMMOLO.

**Quando parte.** Solo se la chiede MAMMOLO, dentro la squadra dei nani. Mai nelle sessioni normali. Lo decide il mandato di BIANCANEVE, o un consiglio di EOLO 🟡. Gira quando gira MAMMOLO: giro settimanale, due referti che si contraddicono, fascia piena. Non sui lavori singoli di fascia leggera o media. Se due referti si contraddicono in fascia leggera o media, solo sul punto conteso. Se il mandato non dice la fascia, MAMMOLO la chiede prima.

**Cosa prevale.** Dal più forte: SKILL.md della skill biancaneve-e-i-sette-nani (catena di controllo, tre fasce, regole di onestà); la scheda del nano; `regole/karpathy.md` e `regole/scrittura-chiara.md` della skill biancaneve-e-i-sette-nani; poi questa skill.

**Cosa fa MAMMOLO con i principi.** Li usa come domande sul processo. Esempi:

- *Attack the premise.* Due correzioni fallite sulla stessa ipotesi, e nella CRONOLOGIA c'è già la terza? Lo segnala.
- *Prove it works.* Ogni azione dichiarata fatta ha la prova vera? «Compila» non basta. Si verifica con `verification-before-completion` e, se il mandato lo nomina, con lo strumento `nani-verifier`. Se manca, lo scrive in cima al referto (scheda di MAMMOLO).
- *Sequence work into verifiable units.* Ogni passo dichiarato fatto dai nani che guarda ha il suo controllo? Se il piano di BIANCANEVE non ne prevede uno, lo nota nel referto come domanda, non come difetto.
- *Separate before serializing shared state.* Due nani scrivono lo stesso file? È un accavallamento.
- *Fix root causes.* In fascia piena: il referto di BRONTOLO sul lavoro di GONGOLO c'è, e dice se il rimedio va alla causa? Se manca, lo segnala. Sotto la piena BRONTOLO non è previsto: la sua assenza non è un difetto. Il codice non lo giudica lui.
- *Explain the number.* Ogni numero porta da dove viene? Misurato è A. Dedotto è B, C o D. Tirato a indovinare è E.
- *Encode lessons in structure.* La stessa istruzione è già scritta due volte (o la terza è in arrivo)? Propone a BIANCANEVE di farne una regola. Non la scrive lui.

**I mandati non cambiano.** Questa skill non aggiunge principi ai mandati. Non aggiunge righe al modello `modelli/mandato.md` della skill dei nani. Non cambia le skill dei nani. La tabella in fondo dice quale principio cercare. MAMMOLO usa solo le righe dei cinque nani che guarda (DOTTO, BRONTOLO, EOLO, CUCCIOLO, PISOLO). Le righe di GONGOLO e di MAMMOLO sono per BIANCANEVE, che li guarda. La riga di BIANCANEVE è per la persona.

**Cosa NON si fa.**

- MAMMOLO non corregge, non costruisce, non attacca. Un principio saltato lo scrive nel referto per BIANCANEVE. Dice di chi è il passo: DOTTO 🔴 per la memoria; il lavoro di GONGOLO 🟠 lo guarda BIANCANEVE.
- Non scrive la memoria: legge CRONOLOGIA e `DECISIONI.md`, non le cambia.
- Un principio non ferma la consegna. Non cambia la fascia. Non aggiunge controllori.
- Se un principio e la richiesta della persona sono in conflitto, vince la persona.
- Nessuno lancia altri agenti o sottoagenti. Solo BIANCANEVE attiva i nani.
- Non si cancella niente di file o di memoria. Ciò che è superato si marca SUPERATO.
- «Never block on the human» non fa mai saltare la domanda sulla fascia e le decisioni del committente. Queste si chiedono sempre. Chi tocca una delle quattro cose che portano a piena si ferma e lo dice (regola delle tre fasce): la fascia sale da sola, non si chiede.
- Dove un principio di GONGOLO tocca Karpathy, vince Karpathy. Una riprogettazione, uno strumento nuovo o una cancellazione di codice si fanno solo se il mandato lo dice.

**Come riferisce.** Nel referto di MAMMOLO, come dice la scheda:

- Per ogni difetto di processo: quale principio è saltato, dove (file, voce, riga), e a chi lo passa.
- Grado A–E su ogni affermazione importante: **A** verificato adesso · **B** fonte letta, non provata · **C** poche prove · **D** ipotesi dichiarata · **E** speculazione. D ed E sono legittime.
- Ogni «nessun principio saltato» porta la controprova: un caso, con lo stesso setaccio, che il principio lo rispetta. E dice quanto ha guardato.
- Finisce con «quello che non ho potuto verificare da qui, e perché».

## Istruzioni d'origine (adattate)

# Engineering Principles

Twenty-four principles distilled from the pstack principle library (credited above). [rimosso per i nani: legame con le lane del plugin.] Each names when it applies and which nano carries it. This is a discipline skill: it shapes how work is done; it never gates delivery on its own.

## When to use

[nani: questi sono i casi che MAMMOLO cerca nel lavoro altrui, non i momenti in cui la skill parte; quelli sono in «Come la usa MAMMOLO».]

- a fix has failed twice, or two fixes share one explanation
- debugging, verification, or benchmarking work is starting
- a design choice repeats a shape assumption across files
- BIANCANEVE is writing a plan [nani: the principles stay out of the mandates]

## When not to use

- a one-line mechanical edit with an obvious check
- a hotfix under time pressure — state which principle you skipped and why in one line, then proceed

## Core

### Laziness Protocol

Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem. Composes with `nani-minimal-code`. Carried by GONGOLO. [nani: for GONGOLO Karpathy §3 wins: he touches only what the mandate asks; he removes only what his own change made useless; dead code that is not his is flagged, not removed. Files and memory are never deleted, they are marked SUPERATO.]

### Foundational Thinking

Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share. Carried by BIANCANEVE (plan) and GONGOLO (build).

### Redesign from First Principles

Integrating a new requirement into an existing design. Redesign as if the requirement had been foundational from day one, instead of patching the old shape around it. Carried by GONGOLO. [nani: Karpathy §3 wins («non rifare ciò che non è rotto»): a redesign only if the mandate says so.]

### Attack the premise

When two or more attempted fixes share one assumption and all failed the same gate, stop writing fix three. Write the shared assumption down, test it directly, and let the result choose the next move. Carried by BRONTOLO when attacking a plan and by GONGOLO before a third retry.

### Subtract before you add

Before sequencing an addition, refactor, or rewrite, remove the dead weight first and build on the simpler base. Carried by GONGOLO. [nani: same limit as Laziness Protocol.]

### Minimize reader load

Reviewing or shaping code that is hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope. Carried by GONGOLO (code) and DOTTO (writing). [nani: for DOTTO `regole/scrittura-chiara.md` of the nani skill applies; in memory nothing is removed, what is outdated is marked SUPERATO.]

### Outcome-oriented execution

Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; do not preserve throwaway compatibility states. Carried by BIANCANEVE.

### Experience first

Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience, and say the tradeoff out loud when you take it. Carried by PISOLO. [nani: PISOLO names it; the person decides.]

### Exhaust the design space

A novel interaction or architectural decision with no precedent. Build 2-3 competing options and compare before committing. [rimosso per i nani: rimando alle skill del plugin `arena` e `architect`.] Carried by BIANCANEVE (the decision mode of the nani SKILL.md, six hats +1) and GONGOLO. [nani: BIANCANEVE compares 2-3 options in the plan or with the hats (decision mode); GONGOLO builds them only if the mandate says so.]

### Build the lever

Any non-trivial repeated work. Build the tool that does or proves it — codemod, script, generator — rather than doing it by hand a third time; the tool is the artifact a reviewer reruns. Carried by GONGOLO. [nani: Karpathy §2 wins («niente funzioni oltre quelle chieste»): a new tool only if the mandate says so.]

## Architecture

### Model the domain

When stateful logic branches a lot or repeats a shape assumption across files, encode the domain in a structure — a state machine, a typed model, a registry, a reducer — instead of scattering conditionals. [rimosso per i nani: rimando al `graph` runtime del plugin.] Carried by GONGOLO.

### Boundary discipline

Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure. Carried by GONGOLO, and by EOLO for what enters and leaves.

### Type system discipline

Designing types or signatures in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries. [rimosso per i nani: rimando alla skill del plugin `typescript-best-practices`.] Carried by GONGOLO.

### Make operations idempotent

Design commands, lifecycle steps, and loops that run amid crashes and retries to converge to the same end state. [rimosso per i nani: esempio del recupero dei team del plugin.] Carried by GONGOLO.

### Migrate callers, then delete legacy APIs

Introducing a new internal API while old callers exist. Migrate every caller and delete the old surface in one wave; a compatibility shim with no expiry is a second system. Carried by GONGOLO. [nani: same limit as Laziness Protocol.]

### Separate before serializing shared state

Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first (one nano writes one file at a time; BIANCANEVE assigns it in the mandate); locking is the fallback, not the first move. Carried by GONGOLO, and by BIANCANEVE when assigning work; MAMMOLO checks for overlap.

## Verification

### Prove it works

Done means verified against the real artifact — the command's actual output, the passing test, the rendered page — never a proxy and never "it compiles". [nani: the evidence format is `verification-before-completion`, not the plugin's `verify` skill.] Carried by MAMMOLO, BIANCANEVE and PISOLO; whoever builds never verifies alone.

### Fix root causes

Trace each symptom to the first place the system went wrong and fix it there. A guard for a state that should not exist is a workaround, not a fix; it is legitimate only when that state itself is legitimate. Carried by GONGOLO; BRONTOLO and BIANCANEVE treat symptom-level patches as incomplete work, without fixing.

### Sequence work into verifiable units

Multi-step work — sweeps, migrations, runs of similar edits — and how commits and PRs stack. Small units that each end in a check, verified before the next, ordered so the sequence proves itself. Carried by BIANCANEVE (plan) and GONGOLO (commits).

### Test behavior, not implementation

Assert what users of the code can observe. A test worth keeping fails when the behavior breaks and passes when only internals change. Carried by GONGOLO.

### Explain the number

Before trusting, reporting, or acting on a measured number, find what limits it and rule out that it measured something other than the work you think. Label every claim measured, inferred, or guess in the same sentence [nani: plus the A–E grade]. [rimosso per i nani: rimando alla skill del plugin `benchmark-checklist`.] Carried by CUCCIOLO and by any nano reporting a number.

## Context and the human [nani: nessuna delega; titolo d'origine «Delegation»]

### Guard the context window

[rimosso per i nani: delega della lettura ad altri agenti.] Read only what the job needs; keep summaries short in the referto for BIANCANEVE, not walls of log output. Context spent on a wall of log output is context not spent on judgment. Applies to every nano and to BIANCANEVE. [nani: BIANCANEVE may hand bulk reading to the nano whose job it is, e.g. DOTTO for PDFs; nani never delegate.]

### Never block on the human

Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct; reserve questions for genuine product calls no experiment can settle. Carried by every nano. [nani: never skips the fascia question or the committente's decisions, which are always asked; whoever touches one of the four triggers of piena stops and says so (rule of the three fasce): the fascia rises by itself. For GONGOLO Karpathy §1 applies: if the request is unclear, he asks before building.]

## Meta

### Encode lessons in structure

The second time you write the same instruction, stop writing it a third time: encode it as a lint rule, a runtime check, or a script. Text rots; structure reruns. [rimosso per i nani: `skillify`, `correct`, `self-improve`.] Carried by every nano. [nani: a nano proposes it to BIANCANEVE; the decision is not his.]

## Distribution map

[rimosso per i nani: i principi non si aggiungono ai mandati, per non cambiare il lavoro dei nani.] MAMMOLO uses the rows of the five nani he watches (DOTTO, BRONTOLO, EOLO, CUCCIOLO, PISOLO). The GONGOLO and MAMMOLO rows are for BIANCANEVE, who watches them. The BIANCANEVE row is for the person. For GONGOLO, MAMMOLO only checks that BRONTOLO's report exists (fascia piena). The table never enters mandates.

| Nano | Standing principles |
| ---- | ------------------- |
| BRONTOLO | Attack the premise, Fix root causes (flags only) |
| MAMMOLO | Prove it works, Sequence work into verifiable units, Separate before serializing |
| PISOLO | Prove it works, Experience first |
| BIANCANEVE | Foundational Thinking, Outcome-oriented execution, Sequence work into verifiable units, Exhaust the design space, Prove it works (on GONGOLO), Separate before serializing (when assigning work), Fix root causes (flags only) |
| GONGOLO | every principle «Carried by GONGOLO» above, each within Karpathy (see the [nani] notes) |
| EOLO | Boundary discipline |
| CUCCIOLO | Explain the number |
| DOTTO | Minimize reader load |
| every nano | Guard the context window, Never block on the human, Encode lessons in structure |

## Reporting

When this skill is active, name in the reply which principle shaped each non-obvious decision, in one clause. When a principle and an explicit user instruction conflict, the user wins; say so in one sentence.
