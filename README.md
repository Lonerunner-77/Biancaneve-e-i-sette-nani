# ⚪ Biancaneve e i sette nani

**Una squadra di sette agenti per Claude, dove chi fa non è mai chi controlla.**

🇮🇹 Italiano · 🇬🇧 [Read in English](README.en.md)

[![Licenza](https://img.shields.io/badge/licenza-proprietaria-lightgrey.svg)](LICENSE)
[![Versione](https://img.shields.io/badge/versione-1.19.1-blue.svg)](CHANGELOG.md)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#1-claude-code--come-plugin-consigliato)
[![claude.ai](https://img.shields.io/badge/claude.ai-skill-purple.svg)](#2-claudeai--come-skill)
[![Lingue](https://img.shields.io/badge/lingue-italiano%20%7C%20english-white.svg)](#quale-edizione)

Una skill e sette sottoagenti per [Claude Code](https://code.claude.com) e per claude.ai. Ogni agente
ha **un ruolo fisso e un oggetto solo**. BIANCANEVE, l'assistente principale, decide chi lavora e
quanto controllo serve, poi ti consegna **una pagina sola** con il risultato.

Funziona sul codice e anche fuori: trattative, contenuti, piani, decisioni economiche.

C'è in **due edizioni, italiana e inglese**, con le stesse regole e la stessa versione.

---

## In 30 secondi

- **Sette ruoli fissi.** Uno costruisce, uno attacca, uno prova da utente, uno conta i soldi, uno
  collega i servizi, uno registra, uno controlla il processo.
- **Controllo proporzionato al danno.** Un testo si rivede in fretta. Una migrazione del database, i
  soldi o i dati personali passano da tutti.
- **Due modalità.** *Operativa*, quando c'è qualcosa da fare. *Decisoria*, quando c'è solo da
  scegliere: ogni nano porta uno dei sei cappelli per pensare di De Bono, più il cappello dei numeri.
- **Una memoria che non si perde.** Quattro file letti a ogni sessione e aggiornati sempre, nel
  posto che scegli tu: la cartella del progetto, Google Drive, SharePoint o OneDrive.
- **Onestà dichiarata.** Ogni affermazione importante porta un grado di certezza da A a E, ogni
  referto dice cosa non è stato verificato, e non si inventa nulla: ciò che non è verificato si
  scrive «non verificato» oppure si toglie.
- **Strumenti in più, consigliati.** La skill `nani-strumenti` aggiunge undici strumenti adattati ai
  nani: verifica delle prove, sicurezza in sola lettura, prove del codice, conflitti fra rami,
  lettura dei siti con Firecrawl. È
  scritta per aprirsi solo quando la chiede un nano.

---

## Quale edizione

| Edizione | Plugin | Cartella della skill | Frase d'avvio |
|---|---|---|---|
| 🇮🇹 Italiana | `biancaneve-e-i-sette-nani` | `skills/biancaneve-e-i-sette-nani/` | «ATTIVA I nani» |
| 🇬🇧 Inglese | `snow-white-and-the-seven-dwarfs` | `en/skills/snow-white-and-the-seven-dwarfs/` | «ACTIVATE the dwarves» |

Nell'edizione inglese i nani hanno i nomi inglesi: DOC (DOTTO), GRUMPY (BRONTOLO), BASHFUL
(MAMMOLO), HAPPY (GONGOLO), SNEEZY (EOLO), SLEEPY (PISOLO), DOPEY (CUCCIOLO); BIANCANEVE è SNOW WHITE. **Installane una sola:** con tutte e due
Claude vede ogni nano due volte. L'edizione inglese si installa come spiegato in
[README.en.md](README.en.md#installation). `nani-strumenti` in inglese si chiama `dwarves-tools` (cartella `en/tools/`).

---

## Il problema che risolve

Un solo assistente che fa tutto ha quattro difetti:

1. **Si controlla da solo.** Sa già come ha costruito, quindi tende a non vedere i propri errori.
2. **Controlla troppo o troppo poco.** Rivedere una virgola costa quanto rivedere un pagamento.
3. **Dimentica.** A ogni sessione nuova si riparte da zero, e le decisioni di ieri si perdono.
4. **Decide senza conti.** Un'opinione ben scritta sembra una decisione.

Questa skill risponde a ognuno: **due teste diverse** sullo stesso lavoro, **tre fasce** di
controllo, **una memoria su file**, e un nano che **conta** prima di decidere.

---

## Come funziona

### La squadra

| | Nome | Verbo | Cosa fa |
|---|---|---|---|
| ⚪ | **BIANCANEVE** | orchestrare | Non è un nano: è l'assistente principale. Legge la memoria, sceglie modalità e fascia, attiva i nani, scrive il referto unico |
| 🔴 | **DOTTO** | registrare | Tiene la memoria: stato, cronologia, decisioni. Non cancella mai: marca SUPERATO |
| 🟢 | **BRONTOLO** | rompere | Prova a rompere ciò che è stato costruito. Trova solo difetti, e dà sempre un'alternativa |
| 🔵 | **MAMMOLO** | controllare | Controlla il processo: ciò che è dichiarato fatto è fatto davvero? |
| 🟠 | **GONGOLO** | costruire | Scrive il codice e fa il lavoro, con i principi di Karpathy |
| 🟡 | **EOLO** | collegare | Collega i servizi, cerca le fonti, consiglia le skill giuste a ogni nano |
| 🟣 | **PISOLO** | provare | Usa la cosa come un utente: trova difetti **e** pregi |
| 🩵 | **CUCCIOLO** | contare | Prezzi, costi, ritorno dell'investimento, punto di pareggio |

### La catena di controllo

```
              La persona
                  │ controlla
             ⚪ BIANCANEVE
            ┌─────┴─────┐
   controlla│           │controlla
       🔵 MAMMOLO    🟠 GONGOLO ◄── 🟢 BRONTOLO (in fascia piena)
            │
   controlla il processo di
   🔴 DOTTO · 🟢 BRONTOLO · 🟡 EOLO · 🟣 PISOLO · 🩵 CUCCIOLO
```

Tre regole reggono tutto: **chi costruisce non si controlla da solo**, **sullo stesso oggetto
guardano due teste diverse**, **l'ultimo anello è una persona**. I nani non lanciano altri agenti:
li attiva solo BIANCANEVE.

### Le tre fasce

| Fascia | Quando | Chi entra |
|---|---|---|
| **Leggera** | Un testo, un colore, un dettaglio | GONGOLO + BIANCANEVE |
| **Media** | Una schermata, una logica, un conteggio | + PISOLO, che la apre davvero |
| **Piena** | Sicurezza, dati personali, soldi, migrazioni, pubblicazione | Tutti quelli che servono. PISOLO e BRONTOLO provano insieme |

La fascia la dice BIANCANEVE **prima di cominciare**, con il perché. Tu la cambi con una parola.
Nel dubbio si sale, mai si scende.

> **Perché le fasce.** Su un progetto vero, tre agenti in parallelo sono costati circa 590.000 token
> e 13 minuti, e hanno trovato 25 difetti e prodotto 4 decisioni. Ottimo su un lotto grosso,
> ridicolo su una riga.

### La modalità decisoria: sei cappelli +1

Quando non c'è niente da costruire ma c'è da scegliere, ogni nano porta un cappello:

| Ordine | Cappello | Chi | Cosa porta |
|---|---|---|---|
| 1 | ⬜ Bianco | DOTTO | I fatti, e cosa manca |
| 2 | 🟥 Rosso | PISOLO | La reazione di chi la vivrà |
| 3 | ⬛ Nero | BRONTOLO | I rischi, e come fallisce |
| 4 | 🟨 Giallo | EOLO | I benefici, con prove da fuori |
| 5 | 🟩 Verde | GONGOLO | Le alternative |
| 6 | 💶 **+1 Numeri** | CUCCIOLO | Costi, ritorno, pareggio di ogni opzione |
| 0 e 7 | 🟦 Blu | MAMMOLO | Apre (domanda e sequenza) e chiude: ogni cappello c'è? Cosa manca per decidere? |
| — | Sintesi | BIANCANEVE | Opzioni, raccomandazione, certezza A–E |

Il **+1** è il cappello dei numeri: nei sei di De Bono l'economia non ha un posto suo, e una
decisione senza conti è un'opinione. **La decisione resta tua.**

### La memoria

La prima volta la skill chiede: **«Dove deposito i file?»** Poi crea cinque file e li tiene aggiornati.

| File | Cosa contiene |
|---|---|
| `STATO.md` | Dove siamo, cosa è aperto, il prossimo passo |
| `CRONOLOGIA.md` | Tutto ciò che è stato fatto, in ordine, con la prova |
| `DECISIONI.md` | L'albo delle decisioni e delle domande aperte |
| `CLAUDE-MEMORY.md` | Lezioni e preferenze che valgono oltre il progetto |
| `CLAUDE-carpathy.md` | I principi di chi costruisce, che puoi adattare |

Non si cancella niente: ciò che è superato si marca SUPERATO. Ogni tanto la skill ti propone una
cartella «da eliminare», e sei tu a eliminare, a mano.

### Il grado di certezza

Ogni affermazione importante porta una lettera: **A** verificato adesso · **B** fonte letta, non
provata · **C** possibile · **D** ipotesi dichiarata · **E** speculazione. D ed E sono risposte
legittime. Ogni referto finisce con **«quello che non ho potuto verificare da qui, e perché»**.

---

## Un esempio

> ⚠️ Questo è un esempio scritto per spiegare il funzionamento, non l'uscita di una sessione vera.

```
Tu:          ATTIVA I nani. Aggiungi il pagamento con carta alla pagina di checkout.

BIANCANEVE:  Modalità operativa, fascia PIENA: tocca i soldi.
             Attivo GONGOLO (costruisce), PISOLO e BRONTOLO (provano insieme),
             CUCCIOLO (commissioni), MAMMOLO (processo). EOLO controlla prima
             i collegamenti al servizio di pagamento.

  ... i nani lavorano ...

BIANCANEVE:  Referto unico
             Esito: fatto, con un difetto aperto.
             🟠 GONGOLO: pagamento aggiunto, prove passate (A).
             🟣 PISOLO: il flusso funziona; pregio: errore chiaro se la carta è rifiutata.
             🟢 BRONTOLO: se la rete cade dopo l'addebito, l'ordine non si salva (A).
                          Alternativa: salvare l'ordine prima dell'addebito.
             🩵 CUCCIOLO: commissione 1,5% + 0,25 € a transazione (B, listino del servizio).
             Decisione per te: correggo come propone BRONTOLO?
             Non verificato: pagamento reale in produzione.
```

---

## Per chi è, e per chi no

**Fa per te se:**
- lavori a progetti che durano settimane e vuoi che Claude non dimentichi;
- tocchi cose dove un errore costa: soldi, dati personali, pubblicazioni;
- vuoi sapere quanto è sicura ogni risposta;
- devi prendere decisioni e vuoi un metodo, non un'opinione.

**Non fa per te se:**
- chiedi solo correzioni piccole e veloci: per una riga, la squadra è troppa;
- vuoi spendere il meno possibile: più agenti costano più token, anche con le fasce.

---

## Installazione

> La repository è pubblica, ma la skill non è open source: la licenza è proprietaria (vedi
> «Licenza»). L'uso personale è gratuito; non è permesso ridistribuire, pubblicare o vendere la
> skill, nemmeno modificata. Dentro ogni zip c'è un `LEGGIMI.md` con le istruzioni e la licenza, e in quello della skill un `CONSUMO.md` con quanti token costa.

### 1. Claude Code — come plugin (consigliato)

Skill e sette agenti insieme, aggiornabili con un comando. In una sessione di Claude Code:

```
/plugin marketplace add Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team
/plugin install biancaneve-e-i-sette-nani@biancaneve-e-i-sette-nani
/plugin install nani-strumenti@biancaneve-e-i-sette-nani
```

La seconda riga installa gli strumenti dei nani: è consigliata (punto 4).

Gli agenti si chiamano `biancaneve-e-i-sette-nani:dotto-rosso`, `…:brontolo-verde` e così via.

### 2. claude.ai — come skill

1. Scarica [`dist/biancaneve-e-i-sette-nani.zip`](dist/biancaneve-e-i-sette-nani.zip). Non aprirlo
   e non ricomprimerlo.
2. In claude.ai apri **Customize → Skills** e carica lo zip.
3. Accendi la skill.
4. Consigliato: carica e accendi anche [`dist/nani-strumenti.zip`](dist/nani-strumenti.zip), gli strumenti dei nani (punto 4).

In claude.ai non ci sono agenti in parallelo: i nani diventano passaggi in fila, e la skill dichiara
che la regola delle due teste non è rispettata.

> Se ricomprimi la cartella con un altro programma, lo zip deve contenere anche le voci delle
> cartelle: senza, claude.ai risponde «lo zip deve contenere un file SKILL.md».

### 3. A mano, in un solo progetto

```
git clone https://github.com/Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team.git
mkdir -p .claude/skills .claude/agents
cp -r Biancaneve-e-i-sette-nani-the-perfect-agent-s-team/skills/biancaneve-e-i-sette-nani .claude/skills/
cp Biancaneve-e-i-sette-nani-the-perfect-agent-s-team/agents/*.md .claude/agents/
```

### 4. Gli strumenti in più: `nani-strumenti` (consigliati)

Una skill sola con undici strumenti. **È consigliata: installala subito dopo la skill principale.** Senza,
la squadra funziona lo stesso, ma i nani perdono i loro attrezzi: MAMMOLO la verifica delle prove,
BRONTOLO la sicurezza in sola lettura e il raggio di una modifica, GONGOLO le prove del codice, il codice
minimo e i conflitti fra rami, EOLO la documentazione esterna, PISOLO la lettura dei siti con Firecrawl e
il confronto delle schermate. Non è obbligatoria: chi non la usa ne fa a meno, e installata costa
la sua descrizione in ogni conversazione e, su claude.ai, un posto fra le skill.

Dieci strumenti derivano da
[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) (MIT) e sono adattati alle regole dei
nani: verifica delle prove, sicurezza in sola lettura, prove del codice, semplificazione, conflitti
fra rami, documentazione esterna; uno, `nani-firecrawl`, scritto per i nani: EOLO collega Firecrawl e
lo passa a PISOLO per leggere i siti. Non è precaricata: la consiglia EOLO, e il nano apre solo il file
dello strumento che gli serve. Una volta installata, Claude la vede in tutte le sessioni: è la sua
descrizione a dire che si usa solo con i nani. Elenco e dettagli in
[`strumenti/README.md`](strumenti/README.md).

```
/plugin install nani-strumenti@biancaneve-e-i-sette-nani
```

Su claude.ai: un solo zip, [`dist/nani-strumenti.zip`](dist/nani-strumenti.zip), da caricare come
la skill principale.

---

## Primo uso

1. Scrivi **«ATTIVA I nani»** e descrivi il lavoro.
2. Alla prima volta BIANCANEVE chiede dove depositare i file. Rispondi.
3. Se il progetto ha regole proprie (stile, comando di verifica, file da non toccare), copia
   `skills/biancaneve-e-i-sette-nani/modelli/CLAUDE-progetto-nani.md` nel `CLAUDE.md` del progetto
   e riempi le parentesi quadre. I nani leggono le regole da lì.

**Altre parole che la attivano:** nominare BIANCANEVE o un nano, parlare di fasce o di cappelli,
chiedere di lavorare «coi nani». Con **«nani in persona [tema]»** i passaggi impersonano le persone
toccate da una decisione: cosa vogliono, cosa temono, cosa le fa dire no.

---

## Domande frequenti

**Costa molto?**
Dipende dalla fascia. In fascia leggera lavorano due ruoli, in piena tutti quelli che servono. Le
fasce esistono proprio per non pagare il controllo pieno su un dettaglio.

**Devo usare tutti e sette i nani?**
No. Sette è il massimo, non un obbligo. Un progetto senza soldi in gioco non ha bisogno di CUCCIOLO.

**Funziona fuori dal codice?**
Sì: lo stesso verbo, su un oggetto diverso. In una trattativa BRONTOLO cerca le clausole deboli,
PISOLO rilegge la proposta come chi la riceve, CUCCIOLO calcola margini e pareggio.

**Le skill che i nani usano devo installarle io?**
Sono consigliate, non obbligatorie. Una skill che manca non ferma il nano: prosegue senza e lo scrive
nel referto. EOLO sa quali consigliare a ciascuno. Gli undici strumenti di `nani-strumenti` sono
pensati apposta per i nani: si installano a parte, con un solo passaggio (vedi «Installazione»,
punto 4).

**È solo in italiano?**
No: c'è anche l'edizione inglese (vedi «Quale edizione»). In tutte e due Claude ti risponde nella
lingua in cui scrivi.

---

## Com'è fatta la repository

```
skills/biancaneve-e-i-sette-nani/   ← edizione italiana, la fonte
en/                                 ← edizione inglese: skill, agenti e manifest, stessa struttura
  SKILL.md                          ← il nucleo: ruoli, catena, fasce, cappelli
  CONSUMO.md                        ← quanti token costa, file per file, e come spendere meno
  schede/                           ← una scheda per ruolo
  modelli/                          ← mandato, referto, handoff, file della memoria
  regole/                           ← scrittura chiara, principi di Karpathy, certezza, nani di guardia,
                                       cappelli, skill dei nani, memoria, altri usi (letti quando servono)
agents/                             ← generati dalle schede: non toccarli a mano
dist/biancaneve-e-i-sette-nani.zip  ← lo zip per claude.ai, generato
strumenti/                          ← il secondo plugin, nani-strumenti (consigliato)
en/tools/                           ← nani-strumenti in inglese: dwarves-tools
dist/nani-strumenti.zip             ← lo zip di nani-strumenti per claude.ai, generato
.claude-plugin/                     ← manifest del plugin e del marketplace
scripts/build.sh · check.py · coerenza.py ← generano e controllano
```

## Per chi mantiene la repository

Per una modifica:

1. Cambia i file in `skills/biancaneve-e-i-sette-nani/` **e gli stessi file** in
   `en/skills/snow-white-and-the-seven-dwarfs/`, oppure in `strumenti/skills/nani-strumenti/`.
2. Esegui `./scripts/build.sh`: rigenera gli agenti e gli zip.
3. Esegui `python3 scripts/check.py`: controlla nome e descrizione per claude.ai, che gli agenti siano
   uguali alle schede, che nessun nano possa lanciare altri agenti, che le due edizioni abbiano gli
   stessi nani e la stessa versione, che gli zip siano validi e che
   non ci siano dati personali. Lo stesso controllo gira su GitHub a ogni modifica, tranne la
   ricerca delle parole in `scripts/parole-vietate.txt`, un file locale che non sta su GitHub.
4. Scrivi la modifica in [`CHANGELOG.md`](CHANGELOG.md).

---

## In English

The full English README is in [README.en.md](README.en.md), and the English edition of the skill is
in [`en/`](en/). Short version: seven agents with fixed roles led by SNOW WHITE; the one
who builds never checks their own work; three tiers of checks; six thinking hats +1; memory on files.

```
/plugin marketplace add Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team
/plugin install snow-white-and-the-seven-dwarfs@biancaneve-e-i-sette-nani
```

---

## Sostieni il progetto

Se i nani ti fanno risparmiare tempo, puoi lasciare una donazione su Revolut:
**[revolut.me/flaviodp6a](https://revolut.me/flaviodp6a)**. È libera e non cambia le condizioni
della licenza.

---

## Licenza

Licenza proprietaria, tutti i diritti riservati: vedi [`LICENSE`](LICENSE). L'uso personale è
gratuito. Senza il permesso scritto
dell'autore la skill non si può copiare, modificare, distribuire o vendere. Chi la riceve dall'autore
la usa alle condizioni concordate.

Gli strumenti di `nani-strumenti` derivano da progetti con licenza MIT (oh-my-claudecode, pstack):
i loro avvisi di copyright e i testi delle licenze restano nel pacchetto.

Le versioni fino alla 1.4.1 erano accompagnate dalla licenza MIT.
