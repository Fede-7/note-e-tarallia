# appunti-manoscritti

Digitalizza appunti **scritti a mano** (PDF di fogli, slide scritte a penna) in Markdown fedele, con i ritagli e i grafici gestiti come sotto.

## Quando usarla

L'utente chiede «digitalizza questi appunti a mano», «appunti scritti a mano in md», o allega un PDF manoscritto e vuole la trascrizione fedele (non la nota da studio).

## Pipeline

1. **Pagine**: `pdfinfo` per il numero di pagine; `pdftoppm -png -r 200 FUENTE.pdf /tmp/opencode/hw/p`. Il modello legge le PNG come immagini (vision), non il PDF.
2. **Trascrizione fedele**: un section per titolo della pagina (titoli colorati → heading; parole in maiuscolo come `INSIEME`, `RELAZIONI` → heading). Ordine della pagina rispettato. Niente domande preposte, niente risposte, niente fatti aggiunti: se la fonte non dice una cosa, non la scrivi.
3. **Box e margini** → callout Obsidian: box `ESEMPIO` → `[!example]`; note a margine in altro colore (spesso azzurro) → `[!aside]`; avvertimenti/paradossi → `[!warning]`.
4. **Simboli ambigui**: se lo stesso simbolo appare in due forme (es. `f` corsiva e glyph simile a ρ), unifica alla forma leggibile nella pagina più chiara e scrivilo così ovunque. Per un glifo davvero incerto (segno `+`/`−`, `∈`/`∉`, `⊕`/`, denominatore): prima risolvilo dal contesto (coerenza algebrica della riga, decomposizioni di somma diretta, forme canoniche del libro), poi con uno screen della sola pagina a 300 dpi (`pdftoppm -png -r 300 -f N -l N FUENTE.pdf /tmp/opencode/hwLNN/z`) letto in vision; se resta ambiguo, lascia nella nota il commento visibile `*(possibile errore: …)*` con la lettura alternativa — mai indovinare in silenzio.
5. **Grafici**: di default **ricrea** il diagramma in tikz in stile accademico: contorni sottili (`\draw[thick]`), etichette in matematica corsiva (`$A$`, `$A\cup B$`), ombreggiature a tratteggio (`pattern=north east lines`, `crosshatch dots`) o grigio chiaro, etichette di legenda lontano dalle forme (niente sovrapposizioni), B tratteggiato quando è il complemento. Mermaid solo per schemi a frecce/gerarchie semplici. Se il disegno è troppo denso o irricreabile (Venn con molte zone, disegni a mano con dettagli), **ritaglia** dal PDF con `ritaglia.py` (bbox in pixel della vista zoom-1.5 di `pagina`) e incolla con `![[nome.png|300]]`. In entrambi i casi, una riga in corsivo dice cosa mostra il grafico.
6. **Uscita**: `test-output/Lezioni/lezione-NN-<tema>-fedele.md`. Se l'utente vuole anche la nota da studio, genera quella con la skill `appunti-lezioni`, non questa.
7. **Libro di riferimento come oracolo di notazione**: se il corso ha un libro di testo di riferimento (PDF), estrailo una volta con `pdftotext FUENTE /tmp/opencode/libro.txt` e greppalo per ogni dubbio di sintassi (forma canonica di una equazione, condizione di iniettività, simbolo di somma diretta, termine tecnico). Il libro risolve la **notazione**, non il contenuto degli esercizi: se il dubbio è un typo dell'esercizio (numeratore, coefficienti) il libro non può dirlo e resta il commento visibile.
8. **Registro dei dubbi**: ogni subagent che trascrive un batch chiude con una sezione `DUBBI` (pagina, riga, lettura alternativa). Consolidali in un solo elenco a fine corso e trattali in un colpo: risolvili dal contesto, con screen 300 dpi, col libro, o con commento visibile — non lasciarli sparsi nelle note senza etichetta.
9. **Verifica (obbligatoria)**: `verifica.py NOTA --immagini DIR --modalita fedele` su ogni nota; correggi finché non esce `OK`. Guardrail che il verifier impone e che si violano più spesso: prima riga esattamente `# Lezione NN — «titolo»` con NN a due cifre e un solo H1 nel file; tag callout solo nella guida o2l (`def info example warning error lab esercizio tip teorema lemma proposizione corollario dimostrazione quote aside 2colum`) — niente `note`/`danger`/`definition`, niente callout pieghevole `-`; riga vuota prima e dopo ogni callout; almeno una nota a piè di pagina `[^1]` per nota (glossa dei termini tecnici), e il file deve finire con newline prima di appendere; `\#` dentro il testo va scritto `{#}` altrimenti il verifier lo legge come tag.

## Vincoli

- Solo contenuto della fonte: definizioni, esempi, osservazioni, notazioni marginali.
- I ritagli si tengono quando il grafico porta informazione; si ricreano quando il significato è riproducibile in mermaid/tikz.
- Non inventare numerazione, domande o risposte.