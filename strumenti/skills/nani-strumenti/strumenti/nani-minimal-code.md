# nani-minimal-code

**In breve.** Disciplina del codice minimo mentre si costruisce (scala YAGNI): prima chiedersi se la modifica serve, riusare prima di scrivere, scala delle dipendenze, la modifica più corta che è corretta, e le cose che non si tolgono mai (controlli ai confini di fiducia, protezione dei dati, sicurezza, accessibilità, ciò che è stato chiesto). La usa GONGOLO della squadra dei nani, in tutte e tre le fasce (leggera, media, piena), mentre scrive il codice del suo mandato; si affianca ai principi di Karpathy e dove si sovrappone rimanda a loro. Non è una revisione e non serve a controllare il lavoro di altri.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). Modifiche: tolto il campo `level` del plugin; neutralizzato il rimando alla skill del plugin `ai-slop-cleaner`; «reviewing a proposed diff» adattato alla sola modifica pianificata da GONGOLO; aggiunte note «[nani: …]» su riuso ed estrazione, causa comune e verifica finale; aggiunta la sezione in italiano per GONGOLO, con i rimandi a `regole/karpathy.md` e alla scheda di GONGOLO (`schede/gongolo-arancione.md`), entrambi nella skill biancaneve-e-i-sette-nani; le istruzioni d'origine restano in inglese.

## Come la usa GONGOLO (prevale sul resto)

**Chi la usa.** Solo GONGOLO 🟠. Solo mentre costruisce il lavoro del suo mandato.

**Quando parte.** Parte solo se la chiede GONGOLO. Lo decide il mandato di BIANCANEVE ⚪, o un
consiglio di EOLO 🟡. Senza uno dei due, non si usa.

**In che fascia.** In tutte e tre: leggera, media, piena. La fascia la dice il mandato. Se il
mandato non la dice, GONGOLO la chiede prima di cominciare. La skill non cambia la fascia e non
cambia chi rivede il lavoro dopo.

**Cosa prevale.** Questo ordine, dal più forte:

1. Le regole della squadra (SKILL.md della skill biancaneve-e-i-sette-nani: catena di controllo, tre fasce, regole di onestà).
2. La scheda di GONGOLO (`schede/gongolo-arancione.md` nella skill biancaneve-e-i-sette-nani), con
   le sue regole che non si negoziano.
3. I principi di Karpathy (`regole/karpathy.md` nella skill biancaneve-e-i-sette-nani).
4. Questa skill.

Se questa skill dice una cosa diversa da uno dei tre sopra, vince quello sopra.

**Dove si sovrappone a Karpathy, si segue Karpathy.** Non si ripete qui.

- «Existence first» e «nessuna generalità ipotetica»: è Karpathy §2, *Prima la semplicità*.
- «Understand before minimizing»: è Karpathy §1, *Pensa prima di costruire*, e Karpathy §3, *Modifiche
  chirurgiche*.
- «Ogni riga aggiunta si guadagna il posto»: è la prova di Karpathy §3.
- «I test passano, il comportamento non cambia»: è Karpathy §4, *Lavoro guidato dall'obiettivo*.

**Cosa aggiunge questa skill, e basta.**

- **Riusa prima di scrivere.** Cerca un aiuto, un tipo, uno schema che esiste già. Lo riusa dov'è,
  senza spostare né estrarre codice altrui. Estrae un aiuto in un posto comune solo se il mandato
  lo copre e tocca solo codice di GONGOLO. Altrimenti segnala il doppione a BIANCANEVE ⚪
  (Karpathy §3).
- **La scala delle dipendenze.** Prima la libreria standard. Poi ciò che la piattaforma già fa.
  Poi una dipendenza già installata. Il codice scritto a mano viene per ultimo.
- **Noioso, non furbo.** Codice ovvio batte codice ingegnoso.
- **Segna il soffitto.** Una semplificazione voluta porta un commento breve: il limite accettato,
  e cosa giustificherebbe cambiarla.
- **La causa, non i sintomi.** Un difetto si corregge dove nasce, una volta sola. Vale solo dentro
  il mandato. Se la causa sta in codice condiviso fuori mandato, la segnala e non la corregge.
- **Le cose che non si tolgono mai.** Sono l'elenco «Non-Negotiables» qui sotto.

**Con gli altri strumenti di GONGOLO.** Mentre scrive usa questa. A lavoro finito, se il mandato lo
dice, usa nani-code-simplifier. Dove le due dicono cose diverse sul codice già scritto, prevale
nani-code-simplifier, che è limitata al codice di GONGOLO.

**Cosa NON fa GONGOLO con questa skill.**

- Non la usa per controllare il lavoro di altri. Controllare è di BIANCANEVE ⚪, di PISOLO 🟣 in
  fascia media e di BRONTOLO 🟢 in fascia piena.
- Non chiama «revisione» il suo controllo finale. È la verifica prima del referto, come già dice
  la sua scheda. La revisione la chiede e la riceve, non se la fa.
- Non lancia altri agenti o sottoagenti. Lavora da solo, con i suoi strumenti.
- Non accorcia le prove richieste da test-driven-development (precaricata nella scheda). Le prove
  non contano fra le righe da ridurre. Dove le due si sovrappongono, prevale test-driven-development.
- Non aggiunge una dipendenza nuova senza motivarla prima: perché serve, cosa fa, cosa costa, cosa
  succede se sparisce (scheda di GONGOLO, regola sulle dipendenze nuove). La scala delle dipendenze non scavalca questa regola.
- Non corregge un difetto che non è stato confermato. «La causa, non i sintomi» vale solo sui
  difetti confermati.
- Non toglie codice morto che non è suo. Lo segnala (Karpathy §3).
- Non cancella testo di memoria né file. Ciò che è superato si marca SUPERATO.
- Non accorcia mai una delle cose che non si tolgono. Se accorciare toccherebbe sicurezza, dati
  personali, soldi, migrazioni, configurazione e segreti, accesso e iscrizione, pubblicazione: si ferma e lo dice
  a BIANCANEVE ⚪. La fascia sale a piena per la scheda di GONGOLO e la regola delle tre fasce dei nani, non per scelta
  di questa skill.
- Non riduce ciò che il mandato chiede. Se il mandato chiede una cosa ampia, la scelta del mandato
  vince. Se il mandato è ambiguo, chiede a BIANCANEVE ⚪.
- Non prende decisioni di prodotto per accorciare. Se togliere una parte è una scelta di prodotto,
  la chiede.

**Come riferisce.** Nel referto di GONGOLO, come sempre (scheda, «Come riferisce»):

- Cosa ha toccato, quali file, quante righe, quale prova ha eseguito, e l'uscita della prova.
- Cosa ha riusato invece di scrivere, e dove l'ha trovato.
- Quale gradino della scala delle dipendenze ha usato, e perché non quello prima.
- Ogni soffitto segnato nel codice: dove, e quale limite.
- L'elenco delle cose che non si tolgono (validazione ai confini, gestione errori contro la perdita
  di dati, sicurezza, accessibilità, ciò che è stato chiesto) che la modifica tocca o lascia, con
  file e riga. È una dichiarazione da far verificare a chi rivede (BIANCANEVE ⚪; in fascia piena
  BRONTOLO 🟢). Non è un verdetto.
- Grado di certezza A–E su ogni affermazione importante. **A**: verificato adesso con la prova.
  **B**: fonte letta, non provata. **C**: poche prove. **D**: ipotesi, lacune dichiarate.
  **E**: speculazione. D ed E sono risposte legittime.
- Ogni «non c'è un aiuto da riusare» porta la controprova: un aiuto che invece si trova con la
  stessa ricerca. E dice quanta parte del progetto ha cercato davvero.
- Se una skill nominata non esiste nell'ambiente, lo scrive in cima.
- Finisce con «quello che non ho potuto verificare da qui, e perché».

## Istruzioni d'origine (adattate)

# Minimal Code Discipline

Use this skill to apply a minimal-code (YAGNI-ladder) discipline while planning and writing code changes. It keeps diffs small and obviously correct without sacrificing the checks that keep users safe.

[rimosso per i nani: rimando alla skill del plugin `ai-slop-cleaner`, che i nani non hanno e non invocano. In sostanza: this skill keeps slop from being written, instead of cleaning it after it lands.]

## When to Use

Use this skill when:
- the user asks for a minimal, lean, YAGNI, or smallest-possible-diff implementation
- a plan or in-flight change is growing beyond the stated request
- writing new code where scope creep, reinvented helpers, or speculative generality are likely
- planning GONGOLO's own diff for size before implementation [nani: adapted from «reviewing a proposed diff»; reviewing anyone's work, GONGOLO's included, belongs to BIANCANEVE, PISOLO and BRONTOLO]

## When Not to Use

Do not use this skill when:
- the user explicitly asks for a broad, feature-rich, or future-proofed build (their explicit scope wins)
- the task is exploratory scaffolding the user has marked as throwaway
- minimization pressure would touch protected behavior (see Non-Negotiables)

## The Discipline

**Existence first.** Ask whether the change needs to exist at all; skip work that serves only a speculative future need.

**Reuse before writing.** Search the codebase for an existing helper, type, or pattern before writing anything new. Never copy a helper that already lives a few files away — reuse it or extract it to one shared location.
[nani: riusare sì; estrarre o spostare codice esistente che non è di GONGOLO no, salvo mandato esplicito: lo segnala a BIANCANEVE (Karpathy §3). Se l'estrazione cambia chi chiama, la fascia va almeno a media.]

**Dependency ladder.** Reach for the standard library first, then platform-native capability, then an already-installed dependency. Hand-written code is the last resort. Do not introduce a new dependency when a few lines of code suffice, unless the user explicitly requested or approved it.

**Understand before minimizing.** Read the affected code and follow its execution path first. Ship the shortest correct diff once the problem is understood — code you never write never breaks.

**Boring over clever.** Prefer boring, obviously-correct code over clever code.

**Mark the ceiling.** Record deliberate simplifications with a short comment naming the accepted limit and what would justify replacing it.

**Root cause, not symptoms.** Fix bugs at the root cause shared by every caller, not with a separate patch for each reported symptom.
[nani: solo su difetti confermati e dentro il mandato; se la causa sta in codice condiviso fuori mandato, la segnala, non la corregge.]

## Non-Negotiables

Never minimize away:
- validation wherever a trust boundary is crossed
- error handling that guards against data loss
- security controls
- accessibility fundamentals
- scope the user explicitly requested

## Verification

[nani: è la lista di ciò che GONGOLO dichiara nel referto e del comando di verifica eseguito (scheda di GONGOLO, regola «Prima di dire che hai finito»), non un controllo né un'approvazione: il giudizio resta a BIANCANEVE, a PISOLO in media e a BRONTOLO in piena.]

Before reporting completion, confirm:
- every added line earns its place (no speculative generality, no duplicate helpers)
- the diff is the shortest one that correctly solves the stated problem
- non-negotiables are intact
- tests still pass and behavior is unchanged except as requested
