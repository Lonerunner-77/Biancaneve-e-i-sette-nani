# nani-strumenti

Una skill sola con undici strumenti per la squadra
[«Biancaneve e i sette nani»](https://github.com/Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team). Ogni
strumento è stato preso da [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)
(© 2025 Yeachan Heo, licenza MIT), reso autonomo e adattato alle regole dei nani; `nani-firecrawl` è
scritto apposta per i nani.

**È consigliata:** si installa subito dopo la skill principale. Senza, la squadra funziona lo stesso,
ma MAMMOLO, BRONTOLO, GONGOLO, EOLO e PISOLO lavorano senza i loro strumenti.

| Strumento | Nano | Cosa fa |
|---|---|---|
| `nani-visual-verdict` | 🟣 PISOLO | Confronta una schermata con il modello |
| `nani-minimal-code` | 🟠 GONGOLO | Il codice più corto che risolve |
| `nani-code-simplifier` | 🟠 GONGOLO | Semplifica solo il codice scritto in quel lavoro |
| `nani-test-engineer` | 🟠 GONGOLO | Strategia e scrittura delle prove |
| `nani-fix-merge-conflicts` | 🟠 GONGOLO | Risolve i conflitti fra rami tenendo le due intenzioni |
| `nani-security-reviewer` | 🟢 BRONTOLO | Cerca falle di sicurezza e segreti, in sola lettura |
| `nani-blast-radius` | 🟢 BRONTOLO | Cosa può rompere una modifica, oltre il codice cambiato |
| `nani-verifier` | 🔵 MAMMOLO | Ciò che è dichiarato fatto ha la sua prova? |
| `nani-principles` | 🔵 MAMMOLO | 24 principi: verifica onesta, cause vere |
| `nani-document-specialist` | 🟡 EOLO | Documentazione esterna, con fonte e data |
| `nani-firecrawl` | 🟡 EOLO · 🟣 PISOLO | EOLO collega Firecrawl e lo passa a PISOLO per leggere i siti |

**Com'è fatta.** `SKILL.md` è un indice breve. Ogni strumento sta in un file suo, nella cartella
`strumenti/` della skill. Il nano apre solo il file che gli serve: così resta attiva una sola
descrizione, invece di undici, e si spendono meno token.

**Come sono stati adattati.** Niente agganci automatici, niente script, niente agenti lanciati, nessuna
dipendenza dal plugin d'origine. In cima a ogni file c'è la sezione «Come la usa …», che prevale sul
testo d'origine. I comandi che toccano segreti o rami sono stati provati su repository di prova.

**Quando parte.** La skill non è precaricata: la consiglia EOLO. È scritta per aprirsi solo quando la
chiede un nano, e lo dice la sua descrizione. Una volta installata, però, Claude la vede in tutte le
sessioni: la descrizione è un'indicazione, non un blocco. In tre sessioni normali di prova (richieste
su sicurezza, conflitti e verifica) non è partita da sola.

**Installazione in Claude Code**, dalla stessa repository:

```
/plugin marketplace add Lonerunner-77/Biancaneve-e-i-sette-nani-the-perfect-agent-s-team
/plugin install nani-strumenti@biancaneve-e-i-sette-nani
```

In Claude Code, installata come plugin, la skill si chiama `nani-strumenti:nani-strumenti`.

**Su claude.ai** (chat): prendi lo zip [`dist/nani-strumenti.zip`](../dist/nani-strumenti.zip), o quello
ricevuto dall'autore, senza aprirlo e senza ricomprimerlo. In claude.ai apri **Customize → Skills** e caricalo. È un
caricamento solo.

**Licenze.** Adattamento e modifiche © 2026 Lonerunner-77, tutti i diritti riservati (`LICENSE`). oh-my-claudecode © 2025 Yeachan Heo, MIT
(`LICENSE-OMC.txt`). Tre strumenti (`nani-blast-radius`, `nani-fix-merge-conflicts`,
`nani-principles`) vengono a loro volta da [pstack](https://github.com/cursor/plugins/tree/main/pstack),
© 2026 Lauren Tan, e da [pstack-claude](https://github.com/michael-denyer/pstack-claude), © 2026 Michael
Denyer, MIT (`LICENSE-PSTACK.txt`).
