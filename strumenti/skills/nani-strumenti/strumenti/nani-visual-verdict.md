# nani-visual-verdict — il confronto fra schermata e modello

**In breve.** Confronto strutturato fra una schermata prodotta e una o più immagini di riferimento (il modello): dà un punteggio 0-100, un verdetto (pass, revise, fail), l'elenco delle differenze visive, i pregi da tenere e le proposte di modifica, senza correggere niente. La usa PISOLO, il nano che prova, in fascia media e piena, quando una schermata deve somigliare a un modello. Non la usano altri nani, e non serve a correggere né a decidere al posto di BIANCANEVE.

Derivata da oh-my-claudecode (https://github.com/Yeachan-Heo/oh-my-claudecode), © 2025 Yeachan Heo, licenza MIT (testo in LICENSE-OMC.txt, nella cartella della skill nani-strumenti). Modifiche: nessuna installazione e schermate fuori dal repository; tolto il ciclo «correggi e rilancia» (PISOLO non corregge); tolto il richiamo al comando del plugin e il segnaposto degli argomenti; il verdetto JSON entra in un referto di PISOLO con pregi, grado di certezza A–E e la parte «quello che non ho potuto verificare»; aggiunta la sezione in italiano per i nani; aggiunti il vincolo di tenere schermate e modelli in locale (fascia piena o dati personali), il pixel diff solo se già presente nell'ambiente e la regola sulle misure a occhio; aggiunte note «[per i nani: …]» su chi decide (BIANCANEVE) e chi corregge (GONGOLO); tolto il campo `level` dal frontmatter.

## Come la usa PISOLO (prevale sul resto)

**Chi la usa.** Solo PISOLO 🟣. Nessun altro nano la usa. Non parte da sola.

**Quando parte.** Solo se BIANCANEVE ⚪ lo scrive nel mandato, o se EOLO 🟡 la consiglia per quel lavoro. Serve quando una schermata deve somigliare a un modello: un disegno, un'immagine di riferimento, una schermata approvata prima.

**La fascia.** Media o piena. In leggera non si usa: costa più di quello che trova. Se il mandato non dice la fascia, PISOLO la chiede prima di cominciare. In fascia piena PISOLO prova insieme a BRONTOLO 🟢: PISOLO confronta, BRONTOLO cerca di rompere. Se lavorando si toccano sicurezza, dati personali, soldi, migrazioni o pubblicazione, PISOLO si ferma e lo dice: la fascia sale.

**Cosa serve prima di cominciare.**
- Almeno un'immagine di riferimento. Senza modello non c'è confronto: PISOLO lo scrive e si ferma.
- La schermata vera. PISOLO la apre davvero (per esempio con playwright) e la fotografa lui. Non deduce dal codice quello che si vedrebbe a schermo.
- Usa solo strumenti già installati. Lo controlla con `npx --no-install playwright --version`: senza `--no-install`, `npx` scarica da solo ciò che manca. Se il comando fallisce, PISOLO non installa niente: scrive «non verificato» e lo propone a BIANCANEVE ⚪.
- Salva le schermate fuori dal repository, nella cartella indicata nel mandato, e scrive dove. Se il mandato non la indica, la chiede: una cartella temporanea sparisce, e la prova del referto con lei. Se mostrano dati personali, lo dice a BIANCANEVE ⚪: decide la persona se mascherarle o toglierle.
- Se non ha potuto aprire la schermata, lo scrive in cima al referto.

**Come si confronta.**
- Si guarda la schermata nei quattro stati: pieno · vuoto · in attesa · in errore. Di solito il modello copre solo lo stato pieno. Gli altri tre si confrontano col resto del modello (colori, caratteri, spazi), e si dichiara che il modello non li mostrava.
- Si confronta: impaginazione, spazi, caratteri, colori, gerarchia, componenti.
- Ogni differenza si scrive in tre righe: **dove** (il punto esatto) · **cosa si vede** · **cosa dovrebbe vedersi secondo il modello**. Sigla progressiva.
- Si scrivono anche i **pregi**: cosa già corrisponde al modello e va tenuto. Senza i pregi, chi corregge rischia di rompere ciò che andava.
- Un limite dello strumento non è una differenza. Esempio: un carattere che manca nel browser di prova ma c'è nel prodotto finito.

**Cosa NON fa PISOLO con questa skill.**
- Non corregge. Non tocca il codice, i fogli di stile, le immagini.
- Non rilancia il confronto in ciclo per arrivare a 90. Il verdetto va a BIANCANEVE ⚪. È BIANCANEVE che decide se GONGOLO 🟠 corregge e se serve un nuovo giro di PISOLO.
- Non lancia altri agenti o sottoagenti. Fa tutto da sé.
- Non usa comandi, file o agganci di oh-my-claudecode.
- Non cancella niente. Le schermate restano dove le ha salvate, fuori dal repository. Un verdetto superato da un giro nuovo si marca **SUPERATO**, con la data. Una differenza smentita si marca **FALSO ALLARME**, con la ragione.
- In fascia piena o con dati personali sullo schermo, schermate e modelli restano in locale: non si caricano su servizi esterni.

**Il punteggio e le proposte.** Il punteggio 0-100 e la soglia 90 sono il metro del confronto, non una decisione. I `suggestions[]` sono **proposte** di PISOLO (le sue alternative): le applica, se BIANCANEVE lo decide, chi costruisce.

**Come riferisce.** Il referto di PISOLO, firmato «PISOLO 🟣», ha questo ordine:
1. In cima: cosa non ha potuto aprire o provare, e le skill o gli strumenti che mancavano.
2. Il blocco JSON del verdetto, nella forma qui sotto (resta identico, così si può leggere a macchina).
3. Le differenze nelle tre righe, ognuna col grado di certezza.
4. I pregi da tenere, ognuno col grado di certezza.
5. «Quello che non ho potuto verificare da qui, e perché».

Grado di certezza su ogni affermazione importante: **A** certo, verificato adesso con la prova · **B** molto probabile, fonte letta ma non provata · **C** possibile, poche prove · **D** ipotesi plausibile, lacune colmate e dichiarate · **E** speculazione, nessuna prova (**D ed E sono risposte legittime**).

Aggiunta dei nani per questa skill: le misure prese a occhio («più stretto di circa 4px») sono al massimo **B**, se non sono state misurate.

Le quattro regole di onestà valgono anche qui: uno zero da solo non prova niente («nessuna differenza» porta con sé la controprova su qualcosa che deve corrispondere); il primo sospettato è il proprio strumento (risoluzione, zoom, dimensione della finestra diversi dal modello); si dichiara quanto si è guardato e cosa è rimasto fuori; non si inventa nulla (una differenza che non si è vista non si descrive: si scrive «non verificato»).

**Chi controlla.** MAMMOLO 🔵, sul processo.

## Istruzioni d'origine (adattate)

<Purpose>
Use this skill to compare generated UI screenshots against one or more reference images and return a strict JSON verdict that can drive the next edit iteration. [per i nani: il verdetto va a BIANCANEVE ⚪; il prossimo giro di modifiche, se BIANCANEVE lo decide, lo fa GONGOLO 🟠. PISOLO non modifica.]
</Purpose>

<Use_When>
- The task includes visual fidelity requirements (layout, spacing, typography, component styling)
- You have a generated screenshot and at least one reference image
- You need deterministic pass/fail guidance before continuing edits [per i nani: le modifiche non le fa PISOLO, vedi sopra]
</Use_When>

<Inputs>
- `reference_images[]` (one or more image paths)
- `generated_screenshot` (current output image)
- Optional: `category_hint` (e.g., `hackernews`, `sns-feed`, `dashboard`)
</Inputs>

<Output_Contract>
Return **JSON only** with this exact shape [per i nani: il JSON è un blocco dentro il referto di PISOLO, vedi sopra]:

```json
{
  "score": 0,
  "verdict": "revise",
  "category_match": false,
  "differences": ["..."],
  "suggestions": ["..."],
  "reasoning": "short explanation"
}
```

Rules:
- `score`: integer 0-100
- `verdict`: short status (`pass`, `revise`, or `fail`)
- `category_match`: `true` when the generated screenshot matches the intended UI category/style
- `differences[]`: concrete visual mismatches (layout, spacing, typography, colors, hierarchy)
- `suggestions[]`: actionable next edits tied to the differences
- `reasoning`: 1-2 sentence summary
</Output_Contract>

<Threshold_And_Loop>
- Target pass threshold is **90+**.
- [rimosso per i nani: «continue editing and rerun» — PISOLO non corregge e il comando era del plugin. Se `score < 90`, PISOLO consegna il verdetto a BIANCANEVE, che decide se far correggere a GONGOLO e se chiedere un nuovo confronto.]
- Do **not** treat the visual task as complete until the next screenshot clears the threshold. [per i nani: PISOLO non decide quando il lavoro visivo è finito. Sotto 90 lo scrive nel verdetto (`revise` o `fail`). Se il lavoro è finito lo decide BIANCANEVE ⚪; MAMMOLO 🔵 controlla il processo.]
</Threshold_And_Loop>

<Debug_Visualization>
When mismatch diagnosis is hard:
1. Keep this verdict as the authoritative decision. [per i nani: il richiamo `$visual-verdict` al comando del plugin è stato tolto. «Authoritative» vale solo rispetto al pixel diff, che resta un aiuto secondario: non è una decisione, decide BIANCANEVE ⚪.]
2. Use pixel-level diff tooling (pixel diff / pixelmatch overlay) as a **secondary debug aid** to localize hotspots. [per i nani: solo se lo strumento c'è già nell'ambiente; se manca, si scrive in cima al referto]
3. Convert pixel diff hotspots into concrete `differences[]` and `suggestions[]` updates.
</Debug_Visualization>

<Example>
```json
{
  "score": 87,
  "verdict": "revise",
  "category_match": true,
  "differences": [
    "Top nav spacing is tighter than reference",
    "Primary button uses smaller font weight"
  ],
  "suggestions": [
    "Increase nav item horizontal padding by 4px",
    "Set primary button font-weight to 600"
  ],
  "reasoning": "Core layout matches, but style details still diverge."
}
```
</Example>

Task: [rimosso per i nani: segnaposto `{{ARGUMENTS}}` del plugin. Il compito, le immagini e la fascia arrivano dal mandato di BIANCANEVE.]
