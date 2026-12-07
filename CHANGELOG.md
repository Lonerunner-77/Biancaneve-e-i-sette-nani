# Cronologia

## 1.19.1 — 7 dicembre 2026

- **BRONTOLO (GRUMPY):** ogni difetto porta la prova eseguita che lo mostra, e i difetti rispetto alla
  specifica stanno separati dalle osservazioni fuori specifica. È il formato del revisore a contesto
  pulito che ha funzionato nella prova del 7 dicembre.
- **Repository rinominato** in `Biancaneve-e-i-sette-nani-the-perfect-agent-s-team`: link dei README,
  comandi di installazione e `plugin.json` aggiornati (il vecchio indirizzo reindirizza). Skill e zip invariati.

## 1.19.0 — 7 dicembre 2026 (con `nani-strumenti` e `dwarves-tools` 1.2.1)

- **I cappelli in un file a parte.** La sezione «In modalità decisoria» di ogni scheda (in inglese «In
  decision mode») passa in `regole/cappelli/<scheda>.md` (in inglese `rules/hats/<card>.md`), con il
  testo identico. Nella scheda restano il nome del cappello e un richiamo forte: leggerlo prima di
  cominciare, solo in modalità decisoria. In modalità operativa le sette schede pesano circa 13.500
  caratteri in meno.
- **L'avviso di BIANCANEVE.** Quando nel lavoro non c'è codice da fare, prima di cominciare lo dice e
  propone la modalità decisoria: «Qui non c'è codice da fare: è una decisione? Se sì, attivo i
  cappelli». Nell'avvio rapido (§0), in §2 e nella sua scheda.
- **Controllo di coerenza, `scripts/coerenza.py`,** chiamato anche da `scripts/check.py`: le skill
  precaricate (campo `skills:`, riga «Skill — attive», riga «Precaricate», tabella di
  `regole/skill-dei-nani.md`) devono coincidere; ogni rimando a un paragrafo (§) e a un file della
  skill deve portare a qualcosa che esiste. Si può lanciare su qualunque copia della skill.
- **Corretto:** CUCCIOLO (DOPEY) aveva tre elenchi diversi di skill precaricate. Ora la riga «attive»
  e la tabella dicono `forecast` · `financial-statements`, come il campo `skills:` che le carica davvero;
  `cash-flow-snapshot` e `idea-business-app-validator` passano fra quelle su richiesta.
- **Tolta** in `regole/memoria.md` (§9.2) la riga «La regola è anche tecnica»: DOTTO ha il terminale,
  quindi la regola di non cancellare è di comportamento, e la scheda lo dice già («nemmeno con un
  comando del terminale»).
- **Dopo il secondo controllo indipendente:** `coerenza.py` ora legge anche la riga «Precaricate»
  scritta come punto elenco, la vuole uguale al campo `skills:` su tutto il paragrafo, controlla i
  rimandi «§N» contro `SKILL.md` (e «`regole/x.md` §N» contro quel file) e accetta `skills: [a, b]`;
  i limiti che restano sono scritti in cima al file. Il richiamo al cappello nomina la skill («se il
  percorso è diverso, cercalo per nome»), perché l'agente lavora nella cartella del progetto. Il
  mandato di una riga ha la modalità. Corretti in `CONSUMO.md` i numeri di `nani-strumenti` (erano della
  1.17). README: `cappelli` e `coerenza.py`. `__pycache__/` in `.gitignore`.
- **`nani-strumenti` / `dwarves-tools` 1.2.1:** il costo di uno strumento nell'indice era quello di prima
  della 1.18.0; ora è misurato sui file (1.400–7.200 token; in inglese 1.200–6.200). Nient'altro cambia.

## 1.18.0 — 7 dicembre 2026 (con `nani-strumenti` e `dwarves-tools` 1.2.0)

- **Niente dati superati nella skill.** Tolte le parti marcate SUPERATA, che venivano lette e
  consumavano token: la tabella in archivio in fondo a `regole/skill-eolo.md` (in inglese
  `rules/sneezy-skills.md`); negli strumenti `nani-…` / `dwarves-…`, le righe d'origine barrate
  (`git log -p`, le impostazioni di sforzo del plugin, il formato di uscita in inglese di
  `nani-code-simplifier`), sostituite da una riga «[rimosso per i nani: …]». Restano le regole che
  dicono di marcare SUPERATO nei registri del progetto: sono regole, non dati superati.
- **`nani-strumenti` consigliata, non più facoltativa.** Nel README si installa subito dopo la skill
  principale (comando in più per Claude Code, zip in più per claude.ai) e si dice cosa perde ogni nano
  senza. All'avvio, se manca, EOLO lo dice alla persona una volta. Non è obbligatoria: la squadra
  funziona anche senza. L'indice della skill dice a cosa serve e quanto costa in token.

## 1.17.0 — 7 dicembre 2026

- **EOLO più leggero e più chiaro.** La scheda di EOLO (in inglese SNEEZY) passa da 15.856 a 11.408
  caratteri. L'inizio dice in tre punti cosa fa. Un richiamo forte, «Prima di ogni lavoro», gli dice di
  leggere sempre `regole/skill-dei-nani.md`, gli mette davanti la tabella degli strumenti di
  `nani-strumenti` da consigliare a ogni nano e gli chiede di guardare il costo in token (`CONSUMO.md`)
  prima di consigliare.
- **File nuovo `regole/skill-eolo.md`** (in inglese `rules/sneezy-skills.md`): la lista da assegnare
  all'occorrenza e le skill di EOLO con le loro condizioni. Lo legge solo EOLO, solo quando serve. In
  fondo, in archivio, la tabella che ripeteva `regole/skill-dei-nani.md`, marcata SUPERATA.
- Corretto il nome della regola di GONGOLO nella vecchia tabella (`CLAUDE-carpathy.md` → `regole/karpathy.md`).
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.16.0 — 7 dicembre 2026

- **Skill a strati, per consumare meno.** `SKILL.md` tiene solo il nucleo (avvio, ruoli, modalità, catena
  di controllo, fasce, regole di onestà, mandato e referto, dove gira); tre parti passano in file letti
  quando servono, e al loro posto resta un riassunto con le regole che valgono sempre:
  §8 in `regole/skill-dei-nani.md` (la legge EOLO prima di ogni lavoro), §9 in `regole/memoria.md`
  (la prima volta in un progetto e prima di un handoff), §10–§13 in `regole/altri-usi.md`.
  Stessa cosa nell'edizione inglese (`rules/dwarves-skills.md`, `rules/memory.md`, `rules/other-uses.md`).
  `SKILL.md` passa da circa 30.000 a circa 16.500 caratteri.
- **`CONSUMO.md`** (in inglese `CONSUMPTION.md`) dentro la skill, quindi anche nello zip: quanti token costa
  ogni parte, file per file, e come spendere meno.
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole; i numeri dei paragrafi non cambiano.

## 1.15.0 — 6 dicembre 2026

- **Edizione inglese.** Nuova cartella `en/` con la skill `snow-white-and-the-seven-dwarfs`, i sette
  agenti (`en/agents/`) e un plugin a sé (`en/.claude-plugin/plugin.json`), elencato nel catalogo.
  Stesse regole e stessa versione dell'edizione italiana; i nani hanno i nomi inglesi (SNOW WHITE,
  DOC, GRUMPY, BASHFUL, HAPPY, SNEEZY, SLEEPY, DOPEY), anche nei file delle schede (`doc-red.md`…). Cartelle e
  file hanno nomi inglesi (`cards/`, `templates/`, `rules/`, `STATUS.md`, `LOG.md`, `DECISIONS.md`).
  Nuovo zip `dist/snow-white-and-the-seven-dwarfs.zip`.
- **README in due lingue.** `README.en.md` completo in inglese; il README italiano ha il collegamento
  alla versione inglese e la sezione «Quale edizione». Si installa una sola edizione.
- **Controlli.** `scripts/build.sh` genera anche `en/agents/` e il nuovo zip; `scripts/check.py`
  controlla la skill inglese, che le due edizioni abbiano gli stessi nani e la stessa versione, e
  che ci siano tutti e due i README.
- **`nani-strumenti` in inglese:** `dwarves-tools` (1.1.2) in `en/tools/`, plugin a sé nel catalogo e zip
  `dist/dwarves-tools.zip`; gli strumenti si chiamano `dwarves-verifier` e così via.
- **Repository nuova e pubblica.** La repository è stata ricreata con i soli file attuali, senza la
  storia precedente, per togliere dati personali da un vecchio commit. La licenza resta proprietaria, con
  un punto nuovo: l'uso personale è gratuito (anche per nani-strumenti).
- **Donazioni:** sezione «Sostieni il progetto» / «Support the project» nei due README, con il link Revolut.

## 1.14.0 — 6 dicembre 2026

- **BIANCANEVE di guardia:** file nuovo `regole/di-guardia.md`, che segue l'articolo «Building always-on agents» (claude.com, 13 novembre 2026). I nani tengono d'occhio l'attività e a ogni giro decidono se intervenire (criteri per intervenire, non intervenire, preparare e chiedere). I cinque pezzi della guida (casella degli eventi, sveglie, memoria, permessi, uscita) e dove stanno nei nani. La memoria nei quattro tipi della guida (istruzioni, note, «Già detto» in fondo a STATO, avanzamento dei compiti con un indice), il riordino della memoria nel giro di MAMMOLO, le chiamate rimandate, i tre modi in cui finisce un giro e «partire silenziosi». Primo passo: il giro pieno settimanale di MAMMOLO come attività pianificata, attivata solo col sì della persona. Richiamo nella skill (§7), nelle schede di DOTTO e MAMMOLO e nel modello `memoria/STATO.md`.
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.13.0 — 6 dicembre 2026

- **Quarta regola di onestà, «Non si inventa nulla»:** né fatti, né titoli, citazioni, date, nomi, numeri o fonti; ciò che non è verificato si scrive «non verificato» oppure si toglie, e un titolo tradotto a memoria è un'invenzione anche quando il libro esiste. Nella skill (§5, ora «quattro regole»), in ogni scheda, nel modello `CLAUDE-progetto-nani.md` e nello strumento `nani-visual-verdict` (`nani-strumenti` 1.1.2).
- **Lo SCOPO, sempre:** BIANCANEVE lo chiede a ogni lavoro (o lo propone in una riga e chiede il sì), DOTTO lo registra in cima a STATO con la data e tiene il vecchio se cambia; il mandato di una riga finisce con «SCOPO: …». Nella skill (§0), nelle schede di BIANCANEVE e DOTTO, nel modello `mandato.md`.
- **MAMMOLO, due giri:** un giro rapido a ogni fine sessione e PAUSA (a campione: azioni dichiarate, riga della certezza, registri, handoff, ASK, dipendenze; guarda e segnala, non rifà) e il giro pieno una volta a settimana, quando due referti si contraddicono e sui lavori di fascia piena.
- **KAIZEN, la parte «Risparmio» la dà MAMMOLO**, che vede tutto il processo: il fatto, quanto è costato a stima, cosa fare la prossima volta. DOTTO scrive la voce; l'efficacia resta prima del risparmio. Nella skill, nelle schede di DOTTO e MAMMOLO, nei modelli `handoff.md` e `CLAUDE-progetto-nani.md`.
- **MAMMOLO, il piano a ritroso («lo scalatore al contrario»):** dallo SCOPO si scende un passo alla volta fino al primo passo da fare oggi, poi il piano si segue dal basso; per ogni passo cosa e chi, quale passo rende possibile, come si vede che è fatto. Lo propone a BIANCANEVE, non assegna.
- **Nessuna dipendenza nuova senza motivarla prima** ora vale anche per EOLO (per GONGOLO c'era già): perché serve, cosa fa, cosa costa, cosa succede se sparisce. MAMMOLO controlla che le quattro righe ci siano.
- **I cappelli secondo De Bono, con i pensatori che li completano:** ogni scheda descrive il suo cappello secondo «Sei cappelli per pensare» (1985) e aggiunge idee di altri autori, con titoli originali e anni di prima edizione controllati. Il Blu apre e chiude ogni sequenza: nuovo blocco di apertura nel modello `referto-cappelli.md`, tabella dei cappelli («0 e 7») e scheda di BIANCANEVE. Nel +1 dei numeri, Jim Simons.
- **CUCCIOLO:** costi marginali ed EBITDA; i confronti in generale, e quelli online insieme a EOLO (che porta le offerte con fonte e data); efficacia ed efficienza, in quest'ordine.
- **Come si scrive un difetto:** sigla e tre righe (dove · cosa si vede · cosa dovrebbe succedere); un candidato smentito non si cancella, si marca FALSO ALLARME. Nella skill (§6), nel modello `referto-unico.md`, nelle schede di BRONTOLO e PISOLO.
- **Due copie dello stesso nano**, se serve, su parti diverse del lavoro (skill §0).
- **EOLO:** inizio della scheda riscritto più chiaro; le skill `firecrawl-build`, `-search`, `-scrape`, `-interact` (per scrivere codice che usa Firecrawl) vanno a GONGOLO all'occorrenza (tabella di EOLO e riga Skill di GONGOLO), `firecrawl-build-onboarding` resta a EOLO; per X, Reddit e YouTube prima Firecrawl e poi `agent-reach`, che copia il login dal Chrome (account secondario, solo col sì).
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.12.0 — 6 dicembre 2026

- **`ponytail` fra le skill disponibili** (MIT, terzi): a GONGOLO per il codice, livello *full* (la modifica più piccola che risolve tutto il compito, con i suoi controlli); a BIANCANEVE al livello *ultra*, per contestare la parte di una richiesta che il bisogno non giustifica. Nella tabella delle skill, nelle schede di GONGOLO e BIANCANEVE e nelle due tabelle di EOLO. Si affianca a `regole/karpathy.md` e a `nani-minimal-code`, non li sostituisce.
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.11.1 — 6 dicembre 2026

- **Scheda di BRONTOLO, «Quando giri»:** la frase «sotto la piena il lavoro di GONGOLO lo rivede solo BIANCANEVE» era imprecisa per la fascia media, dove lo prova anche PISOLO (tabella delle fasce). Ora: «Sotto la fascia piena non giri: il lavoro di GONGOLO lo rivede BIANCANEVE, e in fascia media lo prova anche PISOLO». Stessa correzione nello strumento `nani-blast-radius` (`nani-strumenti` 1.1.1).
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.11.0 — 25 novembre 2026

- **Certezza, assunzioni e fonti in ogni risposta:** ogni risposta, referto o mandato con fatti, numeri o consigli chiude con la riga «Certezza: [A–E] — parto da: [assunzioni fatte] — fonti: [quelle lette adesso; oppure "memoria, non riletto"]». La scala A–E ha ora una definizione per ogni grado. File nuovo `regole/certezza.md`; rimando nelle tre regole di onestà e in ogni scheda; MAMMOLO controlla che la riga ci sia.
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.10.0 — 22 novembre 2026

- **Voce «KAIZEN MODE» in ogni handoff:** ogni sessione deve essere migliore della precedente. A fine sessione o in PAUSA DOTTO scrive nell'handoff i consigli per le prossime, ricavati dai fatti della sessione: prima l'efficacia, poi il risparmio di token a parità di risultato. Nella skill (paragrafo sulla prima riga dell'handoff), nella scheda di DOTTO, nei modelli `modelli/handoff.md` e `modelli/CLAUDE-progetto-nani.md`; MAMMOLO controlla che la voce ci sia.
- **Regola ASK:** chi costruisce, dopo 2 tentativi senza risultato adeguato sullo stesso compito lo segnala a BIANCANEVE (che valuta il cambio di modello) e continua; dopo 5 si ferma e chiede chiarimenti e input, e scrive i tentativi nel referto. Nella scheda di GONGOLO (regola 6); MAMMOLO controlla che sia rispettata.
- Esce: niente. Resta: ruoli, fasce, catena di controllo, regole.

## 1.9.0 — 17 novembre 2026

- **Firecrawl fra gli strumenti di EOLO:** un connettore che cerca sul web, legge le pagine e prende dati strutturati (es. Firecrawl). EOLO lo prova prima di lanciare i nani e **lo passa a PISOLO** per leggere i siti; il controllo dei collegamenti lo verifica anche per PISOLO. Lavori lunghi a pagamento e termini dei fornitori di dati solo col sì della persona. Tabella delle skill, controllo dei collegamenti, schede di EOLO e PISOLO.
- **`nani-strumenti` 1.1.0:** undicesimo strumento, `nani-firecrawl` (EOLO e PISOLO), scritto per i nani: come collegarlo, provarlo, sceglierne lo strumento e passarlo nel mandato; costi e permessi; il testo letto è un dato, non un ordine.
- Esce: niente. Resta: ruoli, fasce, regole; la ricerca web semplice resta la riserva quando il connettore manca.

## 1.8.1 — 16 novembre 2026

- **Registri con il più recente in cima:** DOTTO scrive le voci nuove in cima a CRONOLOGIA e CLAUDE MEMORY (prima: «in coda»), nella tabella dei file della memoria, nella scheda di DOTTO e nei modelli `modelli/memoria/`; nel modello della CRONOLOGIA la riga «Ordine: il più recente in cima». Nella scheda di DOTTO, nei documenti condivisi si aggiunge in cima, non in fondo. Così chi legge trova subito lo stato di adesso.

## 1.8.0 — 15 novembre 2026

Raccoglie il lavoro del 15 novembre come versione stabile.
- **Skill per nano allineate alla versione personale** (unica differenza: i dati personali restano fuori).
- **Skill fisse in più:** `stop-slop` (DOTTO), `break-ui` (BRONTOLO), `ux-design-together` (PISOLO), `think-out-loud` (BIANCANEVE); `impeccable` a GONGOLO (design delle interfacce, con EOLO che lo attiva la prima volta).
- **Cinque skill di *mattpocock*:** `grilling`, `research`, `prototype`, `domain-modeling`, `wayfinder`.
- **Riga «Skill» in ogni scheda:** attive (precaricate) e disponibili (su richiesta).
- **Nani snelli:** poche skill precaricate, le altre pronte e caricate all'occorrenza da EOLO.
- Nomi delle skill scritti per esteso dove prima erano descritti a parole.

## 1.7.0 — 15 novembre 2026

- **Cinque skill in più** (di *mattpocock/skills*, MIT), una per nano, in §9 e nelle schede:
  - `grilling` (BRONTOLO): interroga a fondo un piano o un'idea per stressarla.
  - `research` (EOLO): ricerca su fonti primarie, risultati salvati in Markdown.
  - `prototype` (GONGOLO): prototipo usa-e-getta per una domanda di design; lo prova PISOLO.
  - `domain-modeling` (DOTTO): modello di dominio, glossario e ADR.
  - `wayfinder` (BIANCANEVE): pianifica un lavoro troppo grande per una sessione come mappa di «ticket» di decisione (serve un issue tracker).
- Citate come esempi di skill di terzi; nessun ruolo, fascia o regola cambiati.
- **Skill per nano allineate alla versione personale** (differenza: solo l'assenza di dati personali): riportate le capacità che mancavano (compressione del contesto, obiezioni e contratti, copywriting, documentazione librerie, analisi dati, prompt lunghi, CRO/A-B test, prezzi e preventivi, scelta della fascia).
- **Riga «Skill» in ogni scheda:** riepilogo di attive (precaricate) e disponibili (su richiesta) nel corpo della scheda.
- **Nani snelli:** si installano solo le skill di uso frequente; le altre restano pronte in una cartella a parte ed EOLO le installa all'occorrenza, col sì della persona.
- **EOLO attiva `impeccable` la prima volta:** verifica dell'impronta del programma scaricato, niente hook senza il sì della persona.
- **Nomi allineati alla versione personale:** `critical-idea-analyst`, `premortem-engine`, `playwright`, `idea-business-app-validator` scritti per nome (se li hai).
- **`impeccable` a GONGOLO:** design delle interfacce (siti, dashboard, app, iOS/Android, sistema di design). Esegue un programma scaricato e verificato con impronta; il suo installatore può aggiungere hook.
- **Quattro skill fisse in più:** `stop-slop` (DOTTO), `break-ui` (BRONTOLO), `ux-design-together` (PISOLO), `think-out-loud` (BIANCANEVE).
- **Lista di EOLO «da assegnare all'occorrenza»:** skill di interfaccia e animazione, documenti Office, fogli di calcolo, ricerca lunga, servizi Google, raccolta web, strumenti per agenti; non precaricate.

## 1.6.0 — 14 novembre 2026

- **Quattro skill in più, a EOLO, BRONTOLO e PISOLO** (§9 e schede):
  - `find-skills` (EOLO): cercare e valutare skill nuove nel catalogo pubblico; propone, non installa senza il sì della persona.
  - `find-security-vulnerabilities-in-code` di *strix* (BRONTOLO): revisione di sicurezza del codice sorgente con prova d'attacco. Fascia piena; richiede lo strumento installato e monta il codice in scrittura, quindi solo su una copia pulita.
  - `managed-pentesting-with-strix` (EOLO): pentest gestito sul cloud, senza Docker; a pagamento e carica il codice sul servizio, lo decide la persona.
  - `agent-reach` (EOLO; a PISOLO solo il canale video/sottotitoli): legge in sola lettura piattaforme chiuse (X, Reddit, YouTube, GitHub…); non pubblica e non fa login al posto della persona.
- Nessun ruolo, fascia o regola cambiati; `strix` e `agent-reach` sono strumenti di terzi, citati come esempi.

## 1.5.0 — 11 novembre 2026

- **Licenza proprietaria.** Dalla 1.5.0 la skill non è più sotto licenza MIT: tutti i diritti sono
  riservati (`LICENSE`). Le versioni fino alla 1.4.1 restano MIT per chi le ha ricevute con quella
  licenza.
- **`nani-strumenti` 1.0.2:** l'adattamento e le modifiche seguono la licenza proprietaria. I
  componenti di terzi restano sotto le loro licenze MIT, con avvisi di copyright e testi nel pacchetto.
- **README:** tolti l'invito a contribuire e il distintivo MIT; l'installazione dal catalogo vale
  solo per chi ha ricevuto l'accesso, perché la repository è privata.
- **Ogni zip porta con sé licenza e istruzioni:** `LICENSE` e `LEGGIMI.md` dentro le due skill; la
  skill principale dichiara la licenza nel frontmatter e la versione in testa a `SKILL.md`.
- **`regole/karpathy.md`** è indicato per quello che è: la traduzione di un testo di terzi con licenza
  MIT (andrej-karpathy-skills di forrestchang), con il testo della licenza accanto.
- **La licenza consente l'uso normale:** le copie e gli adattamenti che la skill stessa prevede,
  dentro i progetti di chi l'ha ricevuta.
- **Consegna a chi acquista: con gli zip.** L'accesso alla repository darebbe anche le versioni
  precedenti, che erano MIT.
- **`check.py`** controlla anche gli indirizzi email nei dati dei commit, su tutta la storia (anche
  su GitHub), e che ogni skill abbia licenza, istruzioni e versione.

## 1.4.1 — 11 novembre 2026

Correzioni a `nani-strumenti` (1.0.1) dopo un quarto controllo indipendente. Nessun difetto alto.

- **`nani-fix-merge-conflicts`:** il controllo sui file ignorati vede anche i sottomoduli della base e
  si ferma se un nome contiene un a capo. Il conteggio delle forme di segreto si ripete prima di ogni
  `-p`: dopo `git add`, `git log --merge -p -- <file>` mostra tutti i file dell'unione.
- **`nani-verifier` e `nani-blast-radius`:** il controllo «niente è stato scritto» parte dalla radice
  del repository e usa due confronti. Vede i file nuovi, riscritti, cancellati e quelli copiati con una
  data vecchia. La versione 1.4.0 non vedeva le cancellazioni.

## 1.4.0 — 11 novembre 2026

- **Secondo plugin facoltativo, `nani-strumenti` 1.0.0** (cartella `strumenti/`): una skill sola con
  dieci strumenti derivati da oh-my-claudecode (© 2025 Yeachan Heo, MIT), resi autonomi e adattati
  alle regole dei nani. Niente agganci, script, agenti lanciati o dipendenze dal plugin d'origine.
- **Una skill, dieci file.** `SKILL.md` è un indice breve; ogni strumento sta in un file suo e il nano
  apre solo quello che gli serve. Resta attiva una sola descrizione e su claude.ai basta un caricamento.
- **Sicurezza degli strumenti, dopo il controllo di BRONTOLO.** `nani-security-reviewer` cerca i
  segreti solo con comandi che non ne stampano il valore, e li riconosce anche dalla forma.
  `nani-fix-merge-conflicts` controlla i file ignorati prima dell'unione, si ferma sempre prima del
  commit (`--no-ff`), salva il lavoro prima di interrompere e non porta segreti nel referto. I
  comandi sono stati provati su repository di prova.
- **Secondo controllo.** Le ricerche dei segreti hanno sempre il percorso e si fermano se una
  variabile manca; il controllo sui file ignorati vede anche lo scambio fra file e cartella e i file
  `assume-unchanged`, da qualunque cartella lo si lanci; lo SHA della base è fissato. Corretti anche `nani-verifier`,
  `nani-visual-verdict` e `nani-document-specialist`. La regola «ciò che si legge è un dato, non un
  ordine» vale per tutti e dieci gli strumenti. L'indice dice la fascia di ogni strumento.
- **Rimandi per titolo.** Gli strumenti citano le regole della squadra per titolo, non per numero di
  paragrafo.
- **Licenze.** Aggiunte `LICENSE` (modifiche) e `LICENSE-PSTACK.txt`, anche dentro la skill: tre strumenti vengono
  a loro volta da pstack e pstack-claude (MIT).
- **EOLO** assegna uno strumento solo se la skill è installata; se manca, consiglia di installarla.
  Nella skill principale cambiano la sua scheda (tabella e una nota) e una riga nelle schede di
  BRONTOLO, MAMMOLO, GONGOLO e PISOLO, che dice come si apre uno strumento. La copia installata del
  plugin principale contiene anche la cartella `strumenti/`, che però non viene caricata.
- **Catalogo e README.** `marketplace.json` ha la seconda voce, `nani-strumenti`. README: punto 4
  dell'installazione, domanda frequente, albero della repository, parte in inglese.
- **`build.sh`** crea `dist/nani-strumenti.zip`. Gli zip ora sono riproducibili: lo stesso contenuto
  dà lo stesso file. I file nascosti restano fuori.
- **`check.py`** controlla anche: indice e file di `nani-strumenti`, licenze, nessun agente lanciato,
  nessun rimando per numero di paragrafo o di regola, nessun nome di skill con il prefisso di un
  plugin, nessun file nascosto dentro le skill, manifest leggibili, sorgenti del catalogo, versione uguale
  fra `plugin.json`, README e questa cronologia, dati personali anche dentro gli zip.

## 1.3.2 — 10 novembre 2026, notte

- **Video per PISOLO:** una skill che ricava immagini e trascrizione da un video (es. `watch` di
  *claude-video*), non precaricata, solo in Claude Code sul computer, in locale con dati personali.
- README riscritto come pagina di presentazione: il problema che risolve, come funziona, un esempio
  (segnato come esempio), per chi è e per chi no, domande frequenti, come contribuire, sezione in inglese.
- Descrizioni e parole chiave del plugin e del marketplace più complete, anche in inglese.

## 1.3.1 — 10 novembre 2026, notte

- **Corretto lo zip per claude.ai:** ora contiene le voci delle cartelle. Senza, claude.ai rifiutava il
  caricamento con «lo zip deve contenere un file SKILL.md» (provato su un caricamento vero). Il
  controllo automatico ora lo verifica.

## 1.3.0 — 10 novembre 2026, notte

- **Mandato di una riga in fascia leggera**; il modello completo vale da fascia media in su.
- **Cartella «da eliminare»**, una per progetto: DOTTO ci sposta i file SUPERATO solo dopo il sì della
  persona, che li elimina a mano. Nessun nano cestina.
- Correzioni dal controllo di MAMMOLO: prima domanda sul deposito nelle schede di BIANCANEVE e DOTTO e
  nel README, rimandi ai paragrafi corretti.

## 1.2.0 — 10 novembre 2026, sera

- **La prima domanda: dove deposito i file?** (§0, §9.0). Deposito libero: cartella del progetto,
  Google Drive, SharePoint o OneDrive (connettore Microsoft 365), altro. EOLO chiede e prova il
  collegamento; DOTTO crea i file che mancano e non sovrascrive quelli che ci sono.
- **Cinque file depositati:** STATO, CRONOLOGIA, DECISIONI, CLAUDE-MEMORY e `CLAUDE-carpathy.md` (i
  principi di GONGOLO, adattabili dalla persona).
- **EOLO tiene a mente le skill da consigliare a ogni nano** (tabella nella sua scheda): il
  precaricamento può non avvenire.

## 1.1.0 — 10 novembre 2026

- **Due modalità.** Operativa (ruoli, catena, fasce) e **decisoria — sei cappelli +1**: DOTTO Bianco,
  PISOLO Rosso, BRONTOLO Nero, EOLO Giallo, GONGOLO Verde, CUCCIOLO +1 Numeri, MAMMOLO Blu;
  BIANCANEVE fa la sintesi. Nuovo `modelli/referto-cappelli.md`.
- **I quattro file da leggere sempre:** STATO, CRONOLOGIA, DECISIONI, CLAUDE MEMORY (§9.1, modelli in
  `modelli/memoria/`). BIANCANEVE li legge a ogni avvio — la testata e ciò che serve, non tutto il file —,
  DOTTO li aggiorna sempre, MAMMOLO controlla CRONOLOGIA e DECISIONI.
- **Skill precaricate** nel campo `skills:` delle schede (2–3 per nano: entrano intere nel contesto).
  Aggiunto lo strumento `Skill` a tutti i nani: senza, le skill «su richiesta» non potevano partire.
- **Regole nuove:** `regole/scrittura-chiara.md` (chiarezza + ASD-STE100 adattato) per DOTTO;
  `regole/karpathy.md` (quattro principi) per GONGOLO e per i piani di BIANCANEVE.
- **Ruoli precisati:** BRONTOLO trova solo difetti e, in fascia piena, prova insieme a PISOLO, che
  trova difetti e pregi; GONGOLO chiede e riceve la revisione del codice, non se la fa; EOLO carica e
  assegna le skill e collega siti, Drive e SharePoint; CUCCIOLO tiene la logica economica (ritorno
  dell'investimento, pareggio, flusso di cassa); MAMMOLO verifica che ogni azione dichiarata sia fatta.

## 1.0.0 — 10 novembre 2026

Prima versione universale, ricavata dalla versione personale del 6 novembre 2026.

- **Tolti i riferimenti personali:** percorsi di Drive, id di documenti, nomi di progetti e di persone.
  La memoria esterna è generica (Drive, Notion, …) e la regola «non si cancella, si marca SUPERATO» resta.
- **Corretto un fatto:** la versione di partenza diceva che un agente lanciato non può lanciarne
  altri. Oggi in Claude Code può (fonte: documentazione dei sottoagenti, letta il 10 novembre 2026).
  La regola diventa: **i nani non lanciano altri agenti**, e le schede non danno loro lo strumento `Agent`.
- **Nuovo §0 «Avvio rapido»:** i sei passi di BIANCANEVE su «ATTIVA I nani», ricavati dalle regole già esistenti.
- **Nuovi modelli:** `mandato.md`, `referto-unico.md`, `handoff.md`.
- **Schede allineate alla skill:** BRONTOLO dà sempre un'alternativa, PISOLO prova l'idea e propone
  alternative, CUCCIOLO dà business plan, pareggio e convenienza, EOLO cerca fonti online.
- **Le schede leggono le regole del progetto dal `CLAUDE.md`** invece di avere parti fra parentesi
  quadre da riempire a mano.
- **Skill consigliate** limitate a quelle dei plugin ufficiali Anthropic e della raccolta
  *superpowers*; una skill che manca non ferma il nano.
- **Pacchetto:** plugin e marketplace di Claude Code, zip per claude.ai, script di generazione e controllo.

Nessun ruolo, nessuna fascia e nessuna catena di controllo sono cambiati.
