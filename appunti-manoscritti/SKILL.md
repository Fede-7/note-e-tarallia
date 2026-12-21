# appunti-manoscritti

Digitalizza appunti **scritti a mano** (PDF di fogli, slide scritte a penna) in Markdown fedele, con i ritagli e i grafici gestiti come sotto.

## Quando usarla

L'utente chiede «digitalizza questi appunti a mano», «appunti scritti a mano in md», o allega un PDF manoscritto e vuole la trascrizione fedele (non la nota da studio).

## Pipeline

1. **Pagine**: `pdfinfo` per il numero di pagine; `pdftoppm -png -r 200 FUENTE.pdf /tmp/opencode/hw/p`. Il modello legge le PNG come immagini (vision), non il PDF.
2. **Trascrizione fedele**: un section per titolo della pagina (titoli colorati → heading; parole in maiuscolo come `INSIEME`, `RELAZIONI` → heading). Ordine della pagina rispettato. Niente domande preposte, niente risposte, niente fatti aggiunti: se la fonte non dice una cosa, non la scrivi.
3. **Box e margini** → callout Obsidian: box `ESEMPIO` → `[!example]`; note a margine in altro colore (spesso azzurro) → `[!aside]`; avvertimenti/paradossi → `[!warning]`.
4. **Simboli ambigui**: se lo stesso simbolo appare in due forme (es. `f` corsiva e glyph simile a ρ), unifica alla forma leggibile nella pagina più chiara e scrivilo così ovunque.
5. **Grafici**: di default **ricrea** il diagramma in tikz in stile accademico: contorni sottili (`\draw[thick]`), etichette in matematica corsiva (`$A$`, `$A\cup B$`), ombreggiature a tratteggio (`pattern=north east lines`, `crosshatch dots`) o grigio chiaro, etichette di legenda lontano dalle forme (niente sovrapposizioni), B tratteggiato quando è il complemento. Mermaid solo per schemi a frecce/gerarchie semplici. Se il disegno è troppo denso o irricreabile (Venn con molte zone, disegni a mano con dettagli), **ritaglia** dal PDF con `ritaglia.py` (bbox in pixel della vista zoom-1.5 di `pagina`) e incolla con `![[nome.png|300]]`. In entrambi i casi, una riga in corsivo dice cosa mostra il grafico. Per vederli in Obsidian: plugin community `tikzjax-next` (jackvinati/tikzjax-next), l'unico che funziona; TikZJax classico non basta.
6. **Uscita**: `test-output/Lezioni/lezione-NN-<tema>-fedele.md`. Se l'utente vuole anche la nota da studio, genera quella con la skill `appunti-lezioni`, non questa.
7. **Verifica (facoltativa)**: `verifica.py NOTA --immagini DIR --modalita fedele` per controllare note a piè di pagina e immagini.

## Vincoli

- Solo contenuto della fonte: definizioni, esempi, osservazioni, notazioni marginali.
- I ritagli si tengono quando il grafico porta informazione; si ricreano quando il significato è riproducibile in mermaid/tikz.
- Non inventare numerazione, domande o risposte.