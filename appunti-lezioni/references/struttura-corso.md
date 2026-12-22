# Struttura per la modalità `corso`

Appunti completi di un intero corso, un file Markdown per capitolo, in `CARTELLA_OUTPUT` (di solito la cartella Obsidian del corso). A differenza di `studio`/`fedele` (una lezione), qui l'unità è il **capitolo** del programma, non la lezione; `NN` e `--lezione` non si usano.

## Fonti e copertura

- La fonte di verità del «cosa» è la **scheda di insegnamento** (syllabus): copri ogni voce, in ordine.
- Le lezioni (slide/appunti d'aula/trascrizioni) danno la formulazione e gli esempi; il libro di riferimento è riserva per definizioni ed esempi, mai per aggiungere teoremi non chiesti.
- Le fonti aggiuntive del corso (elenco definizioni, elenco «dimostrazioni richieste», dispense) sono obbligatorie: tutto ciò che chiedono va dentro.
- Se una voce della scheda non è coperta da nessuna fonte, scrivila tu in forma minima e non controversa e segnalala nel riepilogo.

## Template di capitolo

Ogni capitolo `NN-<slug>.md` segue questo ordine:

1. `# NN Titolo` + una riga «A cosa serve questo capitolo.»
2. Definizioni in `[!def]`.
3. Risultati in `[!teorema]`/`[!lemma]`/`[!proposizione]`/`[!corollario]`, ognuno con `[!dimostrazione]`. Le dimostrazioni che compaiono nell'elenco ufficiale «dimostrazioni richieste» sono marcate con una riga «dimostrazione richiesta».
4. `[!example]` per esempi didattici.
5. `[!warning]`/`[!error]` per avvertimenti ed errori tipici.
6. Sezione «Che cosa devi saper fare» (competenze attese).
7. `[!esercizio]` con domande; fuori dal callout `RISPOSTA k: ...` su riga propria (numerazione globale unica tra tutti i capitoli, come in `studio`).

## Regole

- 99,9% livello universitario: nessuno passaggio matematico dato per scontato.
- TikZ libero per diagrammi; rispetta le trappole di `sintassi-o2l.md` (xcolor `!`+cifra, simboli Unicode da convertire in comandi LaTeX).
- Niente placeholder: ogni capitolo è completo prima del build.
- Un concetto compare una volta, nella formulazione più chiara; se due fonti si contraddicono vince la correzione esplicita del docente, altrimenti la slide.

## Assemblaggio e build

- Un `main.tex` per corso nel progetto hub, con `\part{}` che raggruppa i capitoli e `\input{chapters/...}`, build senza `--auto-chapters`.
- PDF col progetto hub (passo Build di `SKILL.md`): `shared/` fornisce classe, font e copertina via symlink, quindi nessuna cartella progetto resta «old».