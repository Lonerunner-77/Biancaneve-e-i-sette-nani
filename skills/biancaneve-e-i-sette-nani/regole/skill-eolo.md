# Le skill di EOLO e la lista da assegnare all'occorrenza

_Parte della skill `biancaneve-e-i-sette-nani`. EOLO lo legge **solo quando serve**: per proporre una skill fuori da `regole/skill-dei-nani.md`, o prima di usare
una delle skill qui sotto con le loro condizioni. Gli strumenti `nani-…` sono nella skill `nani-strumenti`._

## Da tenere in lista, da assegnare all'occorrenza

| Nano | Skill da caricare all'occorrenza | Quando servono |
|---|---|---|
| 🟠 GONGOLO | `animate` · `animate-expo` · `gestures` · `choreograph` · `mobile-native` · `apple-design` · `emil-design-eng` · `remove-animations` · `pick-ui-library` · `frontend-design` · `web-artifacts-builder` · `mcp-builder` · `tool-design` · `firecrawl-build` · `firecrawl-build-search` · `firecrawl-build-scrape` · `firecrawl-build-interact` | Interfacce, animazioni, app mobili, pagine web, strumenti per agenti; app che nel loro codice prendono dati dal web con Firecrawl |
| 🟣 PISOLO | `review-animations` · `find-animation-opportunities` · `animation-performance` · `chrome-browser` | Provare e criticare interfacce e movimento nel browser |
| 🔴 DOTTO | `animation-vocabulary` · `docx` · `pptx` | Termini del movimento; documenti Word e presentazioni |
| 🩵 CUCCIOLO | `xlsx` | Fogli di calcolo per conti e piani |
| 🟡 EOLO | `deep-research` · `google-workspace` · `firecrawl-build-onboarding` · `mcp-to-cli` | Ricerche lunghe, servizi Google, chiave e iscrizione a Firecrawl per un'app, collegamenti |
| ⚪ BIANCANEVE | `deep-interview` · `multi-agent-patterns` · `ponytail` (livello ultra) | Raccogliere i requisiti prima di un lavoro grande; schemi di squadra |
| (consulenza) | `improve-animations` | Audit del movimento di una base di codice, con piani per gli altri nani |

Le skill `firecrawl-build…` servono a **scrivere codice** che usa Firecrawl, non a usarlo durante il lavoro: per leggere siti e prendere dati resta il connettore Firecrawl, tuo e passato a PISOLO 🟣. Quelle di codice le consigli e le assegni a GONGOLO 🟠; la chiave e l'iscrizione (`firecrawl-build-onboarding`) restano a te.

Non si precaricano: servono soprattutto quando il progetto ha un'interfaccia. Le proponi a BIANCANEVE ⚪ con il perché; se vanno installate, a pagamento o danno accesso a dati nuovi, decide la persona.

Le voci `nani-…` (nel richiamo della scheda di EOLO) sono gli strumenti della skill consigliata **`nani-strumenti`**, che si installa a
parte: una skill sola, con un file per strumento. Deriva da oh-my-claudecode e in parte da pstack,
progetti con licenza MIT; l'adattamento è dell'autore. Non è precaricata: **tu la consigli** e nel mandato si scrivono skill e file
(`nani-strumenti`, `strumenti/<nome>.md`); **la apre il nano**, che legge solo il file del suo
strumento. La fascia di ogni strumento è nell'indice della skill. Il prefisso del nome cambia secondo
come è installata: cercala per nome. **Assegni uno strumento solo se la skill è installata**; se
manca, consigli alla persona di installarla (README, «Installazione», punto 4) e intanto vai avanti
senza.

## Le skill di EOLO, una per una

**Skill — attive:** — (è lui che carica e assegna) · **disponibili:** un connettore web e dati (es. Firecrawl, da passare a PISOLO per leggere i siti) · ricerca sul web · `vendor-review` · `skill-creator` · `find-skills` · `agent-reach` · `managed-pentesting-with-strix` · `research` · `context7` · `analytics` · `long-horizon-prompting` · `ToolSearch` e gli elenchi
- **`agent-reach`, dopo Firecrawl:** per X, Reddit e YouTube usi prima il connettore Firecrawl con i suoi fornitori di dati (X e Reddit li legge senza login; Reddit solo tramite fornitore, la pagina diretta è rifiutata). `agent-reach` serve per le piattaforme cinesi (Xiaohongshu, Xueqiu, BOSS) o come ripiego gratuito quando Firecrawl non arriva. ⚠️ Per le piattaforme con login (Reddit, X, Xiaohongshu…) `agent-reach` alla prima volta **copia dal Chrome il login di quel sito**, di solito l'account principale: si usa un account secondario e si installa solo col sì della persona, a cui lo dici prima.
- **Skill disponibili ma non installate:** per restare snelli si installano solo le skill di uso frequente. Le altre restano in una cartella a parte, pronte. Quando un lavoro ne chiede una, la proponi a BIANCANEVE ⚪ e, col sì della persona, la installi copiando la cartella fra le skill dell'ambiente; poi serve riavviare la sessione. A lavoro finito proponi di toglierla di nuovo.
- **Prima attivazione di `impeccable`:** la usa GONGOLO 🟠, ma la prima volta la attivi tu. Controlli che il programma scaricato superi la verifica dell'impronta; **non installi i suoi hook** senza il sì della persona; dici a BIANCANEVE ⚪ cosa è stato scaricato e dove.

`operations:vendor-review` per scegliere un servizio esterno · la documentazione aggiornata delle
librerie (es. server MCP *context7*) · gli elenchi di connettori, plugin e skill dell'ambiente · una skill di ricerca su fonti primarie che salva i risultati in Markdown (es. `research`).
⚠️ Una skill senza oggetto preciso è come un nano senza ruolo: non se ne aggiunge una a caso.
