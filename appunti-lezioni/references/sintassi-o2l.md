# Sintassi o2l ammessa nelle note

Fonte: `Guida alla sintassi.md`, `Mermaid.md`, `Diagrammi.md` (Obsidian-folder-example.zip). Dove il dato viene dal vecchio sciame, è indicato.

## Titoli
- `# Lezione NN Titolo` una sola volta in prima riga; poi `##`, `###`, `####`. Mai oltre `####`; niente numerazione a mano, due punti finali o grassetto nei titoli (sciame: `sintassi.md`).
- Etichetta di sezione: `## Titolo {#sec:nome}`, richiamo `@sec:nome`.

## Testo
`**grassetto**`, `*corsivo*`, `~~barrato~~`, `==evidenziato==`, `` `codice` ``. Elenchi `- ` / `1. `, due spazi per annidare, riga vuota prima e dopo. Una frase introduce ogni elenco (sciame).

## Note a piè di pagina
Nel testo `[^1]`; la definizione `[^1]: Testo della nota.` su riga propria. Nota: il lint del vecchio sciame (`appunti lint`) le vieta (E-FOOTNOTE): con questa skill NON va usato.

## Callout
Forma: `> [!tipo] Titolo facoltativo`, ogni riga del corpo inizia con `>`, riga vuota prima e dopo, mai annidati (sciame).
Tipi della guida: `def`, `info`, `example`, `warning`, `error`, `lab`, `esercizio`, `tip`, `teorema`, `lemma`, `proposizione`, `corollario`, `dimostrazione`, `quote` (titolo = autore). Layout: `aside`, `2colum` (separati da `---`, con riga `>` vuota sopra il `---`).
Teoremi numerati per sezione in automatico. Titolo di callout in testo semplice (formatta-note: vietati `$ * _ ^ ~ \ [ ]` e backtick).
- L'etichetta del tipo è stampata dalla scatola: NON ripetere un label in grassetto nel corpo (un `[!note]` con «**Nota.**» dentro è ridondante; i fake label «NOTA M/A»/«OSSERVAZIONE» vengono sciolti in prosa da o2l).
- Disciplina d'uso: `[!info]` solo se davvero informativo, altrimenti scioglilo nel testo; `[!aside]` solo per testo a sinistra + figura/mermaid a destra; `[!2colum]` solo per split 50/50 separati da `---`.
- I blockquote strutturali (sotto-passi procedurali) restano blockquote, non callout.

## Immagini
- `![[lezione-NN_N.png|200]]` (larghezza in pixel facoltativa; scegli 150-450).
- Con didascalia ed etichetta: `![Didascalia|200](lezione-NN_N.png){#fig:nome}`; richiamo `@fig:nome`. La guida mostra l'etichetta `{#fig:}` solo su questa forma.

## Formule
`$...$` inline, `$$...$$` in blocco. Numerata: `\label{eq:nome}` dentro il blocco; richiamo `@eq:nome`.
La classe usa `fontspec[no-math]` + amssymb/mathtools, NIENTE `unicode-math`: i simboli Unicode dentro `$...$` (`∈ ⊆ → ℝ × ∘ ≤ …`) vanno scritti come comandi LaTeX (`\in \subseteq \to \mathbb{R} \times \circ \le`).

## Tabelle
Pipe con intestazione e `|:---|`. Didascalia: riga `Table: Testo {#tab:nome}` prima della tabella; richiamo `@tab:nome`.

## Codice e diagrammi
Blocco recintato con linguaggio. Diagrammi: ```` ```mermaid ````, ```` ```dot ````, ```` ```plantuml ```` (senza `@startuml`), ```` ```tikz ```` (solo i comandi, senza `tikzpicture`; un blocco che inizia con `\begin{axis}` è racchiuso da solo: pgfplots, anche 3D con `\addplot3`).
Mermaid (regole da `Mermaid.md` e dallo sciame): niente HTML (`<br/>`); etichette tra virgolette doppie se contengono parentesi, due punti, pipe, simboli o accenti; 5-12 nodi, etichette brevi. Funzionano anche dentro `[!info]`, `2colum`, `aside`.
TikZ/xcolor: evita miscele `!`+cifra tipo `blue!70!10` (xcolor la rilesse come `blue!40`); usa miscele esplicite (`blue!40`) o nomi. Etichette lontano dalle forme.

## Altro
- Bibliografia `[@chiave]` solo se esiste `refs.bib` nel progetto.
- Indice analitico `\index{termine}`.
- Sigle: scrivi la sigla semplice; l'espansione alla prima comparsa la fa o2l da `acronyms.txt` (non modificarlo).
- Vietati (sciame: E-RAW-HTML, E-WIKILINK, E-EMOJI, E-HRULE): HTML grezzo, `[[nota]]` come wikilink a note, emoji, `---` come riga orizzontale nel corpo. Sequenze come `<tag>`, `{}`, `$` nel testo vanno tra backtick.
