---
name: appunti-lezioni
description: Trasforma le fonti di una lezione universitaria (slide PDF, appunti d'aula, trascrizione audio già in testo, libro di testo) in una nota Obsidian da studio, con sintassi Obsidian-to-LaTeX (callout, note a piè di pagina, formule, diagrammi mermaid/tikz, immagini ritagliate dal PDF). Usala quando l'utente chiede "appunti della lezione", "crea la nota da queste slide" o fornisce slide/trascrizione/libro per una lezione. Per appunti completi di un intero corso da scheda di insegnamento usa la modalità `corso`.
---

# Appunti di lezione (Obsidian-to-LaTeX)

Obiettivo: una nota `lezione-NN-<tema>.md` con il 99,9% delle informazioni delle fonti, scritta per uno studente che incontra la materia per la prima volta. Il libro serve solo a verificare.

**Modalità** (parametro `modalita`, se l'utente non la dichiara vale `studio`): `studio` = la nota è anche un testo da cui studiare per l'esame, con prequestion, prompt di auto-spiegazione, domande di recupero e risposte (vedi `references/struttura-studio.md`); `fedele` = solo teoria, senza aiuti allo studio; `corso` = appunti completi di un intero corso (un file per capitolo, copertura della scheda voce per voce, template in `references/struttura-corso.md`); in `corso` l'unità è il capitolo, non la lezione, e `NN`/`--lezione` non si usano.

`<SKILL_DIR>` = cartella di questa skill. Prima di scrivere leggi `references/sintassi-o2l.md`, `references/esempio.md` e `references/esempio-2.md`: imita la forma. In modalità `studio` leggi anche `references/struttura-studio.md`; in modalità `corso` leggi anche `references/struttura-corso.md`.

## Regole di lavoro (modello locale)

- **Nessuna domanda durante la run.** Se manca un dato necessario (`CARTELLA_OUTPUT`, un percorso che non esiste): fermati e scrivi quale. Mai inventarlo.
- **Una sezione alla volta, tutto su disco** in `/tmp/appunti-lezione-NN/`. Non tenere la lezione intera in conversazione e non riscrivere file interi per cambiare una riga: usa `edit`.
- Le fonti originali non si modificano. Una nota esistente non si sovrascrive (lo garantisce `assembla.py`).
- Comandi Python: `python3` per gli script `sezioni`, `abbina`, `assembla`, `memoria`, `verifica`; `uv run --with pymupdf python3` per `ritaglia`.

## Workflow

### A. Preparazione
1. `NN`: se l'utente lo dichiara, quello; altrimenti `python3 <SKILL_DIR>/scripts/memoria.py prossimo --out <CARTELLA_OUTPUT>`. Leggi anche le preferenze: `memoria.py leggi --out <CARTELLA_OUTPUT>`.
2. Estrazione. PDF scansionato o slide: tool MCP `mineru_parse_documents` (`file_sources` è una STRINGA, non una lista, e spezza sui spazi: se il percorso contiene spazi copia prima il PDF in `/tmp`); salva il markdown in `/tmp/appunti-lezione-NN/slide.md`. **Se il modello ha visione** (modalità input con `image`): puoi saltare del tutto l'OCR e renderizzare le pagine con `ritaglia.py pagina <pdf> <P> --out .../p<P>.png`, leggendo poi ogni PNG con `read`; costruisci `slide.md` da ciò che vedi (la vision legge anche grassetto e diagrammi). MinerU resta la via per PDF scansionati senza visione. Fonte già testuale: leggila e salvane la copia. Web solo se una fonte rimanda a un link esterno necessario.
3. Sezioni: `python3 <SKILL_DIR>/scripts/sezioni.py /tmp/appunti-lezione-NN/slide.md --out /tmp/appunti-lezione-NN/sez` (produce `sNNN.md`, `manifest.tsv`, `sezioni.txt`).
4. Abbinamenti, se esistono quelle fonti:
   - aula/trascrizione: `abbina.py --sezioni .../sez --fonte <file> --out .../aula --suffisso aula`
   - libro: `abbina.py --sezioni .../sez --fonte <file> --out .../libro --suffisso libro --modo top --top 3`

### B. Per ogni sezione `sNNN` (in ordine)
5. Leggi `sez/sNNN.md` e, se c'è, `aula/sNNN.aula.md`. Scrivi il frammento `/tmp/appunti-lezione-NN/out/sNNN.md` già in sintassi o2l, con note numerate da `[^1]` (la numerazione globale la sistema `assembla.py`). In modalità `studio` segui l'ordine di `struttura-studio.md`: domande `> [!esercizio] Domanda k` (k deve essere UNICO GLOBALMENTE tra tutti i frammenti, in ordine di apparizione: `assembla.py` riordina le domande in sequenza ma abbina le risposte col numero scritto, quindi numeri ripetuti tra file o sezioni si perdono in silenzio) e, fuori dal callout, `RISPOSTA k: ...` su una riga. Fusione: un concetto compare una volta, nella formulazione più chiara; se due fonti si contraddicono vince la correzione esplicita del docente, altrimenti la slide.
6. Revisione: invoca il subagent `revisore-appunti` (strumento `task`) passando solo i percorsi: frammento, `sez/sNNN.md`, `aula/sNNN.aula.md`. Risponde `REVISIONE-OK` o righe `AGGIUNTO|OMESSO|ERRATO|NOTA-MANCANTE|DOMANDA-NON-SUPPORTATA|RISPOSTA-ERRATA` (le ultime due controllano domande e risposte contro le fonti). Applica le correzioni con `edit` e rilancia; massimo 2 cicli per sezione, poi annota i difetti residui per il riepilogo. Se il subagent non c'è, rileggi tu il frammento contro la fonte cercando le stesse quattro categorie.
7. Libro: se esiste `libro/sNNN.libro.md`, confrontalo col frammento. Registra solo contrasti reali (fatti incompatibili, non differenze di formulazione) in `/tmp/appunti-lezione-NN/domande.md`, una riga per voce, con parole tue (max 15 parole letterali): `- **Tema**: cosa dicono le fonti; cosa dice il libro; domanda.` Il libro non aggiunge mai contenuto ai frammenti.

### C. Chiusura
8. Immagini (vedi sotto), inserendole nei frammenti `out/sNNN.md`.
9. Assemblaggio: `python3 <SKILL_DIR>/scripts/assembla.py --frammenti .../out --lezione NN --titolo "Titolo" --tema slug-tema --dest <CARTELLA_OUTPUT>/Lezioni [--domande .../domande.md]` (passa `--domande` solo se il file ha contenuto). Rinumera le note, crea `# Lezione NN Titolo` e la sezione finale «Verifiche e domande al professore».
10. Verifica (sotto). Se un criterio fallisce correggi il frammento e riassembla (verrà creato `-v2`: la nota buona è l'ultima versione; non cancellare le precedenti). Massimo 2 tentativi per criterio, poi fermati e riporta l'errore verbatim.
11. Memoria: `memoria.py registra --out <CARTELLA_OUTPUT> --lezione NN --file <nota> --note N --immagini T/S --diagrammi D --contrasti C`.
12. PDF opzionale: se l'utente lo chiede, compila col progetto hub `~/Scrivania/ed/Uni/Rust Latex-Compiler/` (o2l-docker.sh; per tutti i progetti `build-o2l.sh`). La cartella progetto ha `.env` con `OBSIDIAN_NOTES_DIR` e le risorse comuni in symlink sotto `shared/` (latex, fonts, cover): nessuna copia di `.cls`/font nelle cartelle progetto. In modalità `corso` il `main.tex` del corso sta nel progetto hub con `\part{}` e `\input{chapters/...}`, build senza `--auto-chapters`.

## Stile (studente al primo approccio)

- Frasi semplici, niente paroloni.
- **Termine tecnico non spiegato dal docente** -> nota a piè di pagina `[^k]` (1-2 righe), contenuto dal libro o dalle fonti se lo definiscono, altrimenti una definizione generale minima e non controversa.
- **Concetto complesso dato per scontato** -> una riga di spiegazione nel testo.
- Note solo legate a questa lezione: niente rimandi ad altre lezioni.
- Fuori il rumore: aneddoti, digressioni, riempitivi, saluti, domande off-topic. Dentro: definizioni, classificazioni, proprietà, processi, formule, esempi didattici (`[!example]`), esercizi svolti in aula (`[!esercizio]`).
- Vocabolario callout (sintassi-o2l r.17), usalo quando il contenuto lo richiede: `[!def]` per ogni definizione, `[!example]` per esempi didattici, `[!teorema]`/`[!lemma]`/`[!proposizione]`/`[!corollario]`/`[!dimostrazione]` per fonti matematiche, `[!2colum]` per confronti paralleli (es. insieme vs coppia, iniettiva vs suriettiva), `[!aside]` per note marginali, `[!warning]`/`[!error]` per avvertimenti ed errori tipici, `[!info]` per note informative. Densità senza quota (struttura r.37): usa il callout quando porta valore, non per decorazione.
- Mai fatti che non stanno nelle fonti. Dettaglio poco chiaro in ogni fonte: omettilo. In modalità `studio` domande, risposte, prequestion e prompt derivano solo dalla teoria già scritta nella sezione; se il materiale non basta, scrivi meno domande, non inventarne.
- Tag e frontmatter: solo quelli che le fonti già hanno, identici; altrimenti nessuno.
- Diagramma dove il contenuto è procedurale o relazionale, solo con passi/relazioni espliciti nelle fonti: `mermaid` per flussi, sequenze, stati, ER; `tikz` per la matematica in stile accademico (contorni sottili, etichette in corsia matematica, tratteggio/grigio, etichette lontano dalle forme). Se il disegno è irricreabile o troppo denso, ritaglia dal PDF (`ritaglia.py`, bbox in pixel della vista 1.5) e incolla `![[...]]`; in ogni caso una riga in corsivo descrive il grafico.
- `\index{termine}` sul termine nel punto in cui è definito.
- Autocontrollo prima di chiudere un frammento: ogni affermazione è in una fonte? ogni termine non spiegato ha la nota? rumore fuori, esempi didattici dentro? diagramma dove serve? callout con tutte le righe da `>` e riga vuota prima e dopo?

## Immagini

Il modello ha vision (il server deve avere la visione attiva): decidi guardando la pagina.

1. `uv run --with pymupdf python3 <SKILL_DIR>/scripts/ritaglia.py elenco <pdf>` -> per pagina i bbox candidati (raster e vettoriali) già in pixel della vista.
2. Per ogni pagina candidata: `ritaglia.py pagina <pdf> <P> --out /tmp/appunti-lezione-NN/p<P>.png`, poi apri il PNG con `read` e guardalo.
3. TIENI solo se chiarisce un passaggio o completa un concetto (diagramma concettuale, albero, schema di processo, architettura, grafico che codifica teoria). ELIMINA screenshot di browser/editor/terminale, loghi, icone, foto decorative, tabelle già presenti come testo, output d'esempio. Nel dubbio: elimina.
4. Se tieni: `ritaglia.py ritaglia <pdf> --pagina P --bbox x0,y0,x1,y1 --lezione NN --out <CARTELLA_OUTPUT>/Lezioni/immagini` (pixel dell'immagine `pagina`). File `lezione-NN_N.png`. Riaprilo con `read`: se illeggibile rifai con bbox più largo, altrimenti elimina.
5. Inserimento nel frammento della sezione di quella slide: `![[lezione-NN_N.png|300]]` su riga propria, riga vuota prima e dopo (larghezza 150-450). Se il testo la richiama: `![Didascalia|300](lezione-NN_N.png){#fig:nome}` e `@fig:nome`.
6. Se non vedi le immagini non inserirne nessuna e scrivilo nel riepilogo.

## Verifica finale

```bash
python3 <SKILL_DIR>/scripts/verifica.py <nota.md> --immagini <CARTELLA_OUTPUT>/Lezioni/immagini \
  --sezioni /tmp/appunti-lezione-NN/sez/sezioni.txt --fonti <slide.md> [<altre fonti testuali>] \
  [--libro-contraddice] [--modalita studio|fedele] [--densita] [--json]
```

`--fonti` vuole file di testo/Markdown (per il PDF, il markdown di MinerU), non il PDF. `--libro-contraddice` solo se `domande.md` ha contenuto (non confonderlo con le domande di recupero: queste vanno in `## Risposte alle domande`). `--densita` stampa una tabella informativa per sezione: non è un obiettivo da raggiungere. Risposta finale: nota creata, note a piè di pagina, immagini tenute/scartate, diagrammi, contrasti col libro, difetti residui della revisione, criteri falliti.
