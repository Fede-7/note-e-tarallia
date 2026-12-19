# automatic-notes

*La skill che ti scrive da sé gli appunti da studiare — «note-e-tarallia», perché mentre tu ripassi loro sono già pronte.*

Skill per [OpenCode](https://opencode.ai) che trasforma le fonti di una lezione universitaria (slide PDF, appunti d'aula, trascrizione audio, libro di testo) in una **nota Obsidian da studio**, in italiano, fedele alla fonte.

## A cosa serve

Dato un PDF di slide (o appunti manoscritti, o una trascrizione), la skill produce una nota Markdown strutturata per ripassare:

- sezioni con titolo proprio e callout di apertura («Prima di leggere») con domande-ponte;
- definizioni, esempi, teoremi ed esercizi con il vocabolario callout completo di Obsidian-to-LaTeX (`def`, `example`, `teorema`, `2colum`, `aside`, `warning`, `tip`, `esercizio`, ...);
- domande di recupero in coda a ogni sezione, con risposte accoppiate per numero;
- note a piè di pagina, immagini ritagliate dal PDF, diagrammi mermaid;
- due modalità: `studio` (nota completa) e `fedele` (solo contenuto della fonte, senza domande preposte).

Regola guida: **solo contenuto della fonte, niente fatti inventati**; il rumore (aneddoti, riempitivi) resta fuori.

## Struttura

```
appunti-lezioni/
├── SKILL.md                      # istruzioni della skill (pipeline, regole, vocabolario callout)
├── references/
│   ├── struttura-studio.md       # struttura della nota da studio
│   └── sintassi-o2l.md           # vocabolario callout Obsidian-to-LaTeX
└── scripts/
    ├── assembla.py               # unisce i frammenti in una nota versionata (-v2, -v3, ...)
    ├── verifica.py               # controlla la nota: domande/risposte, note a piè, immagini, modalità
    └── memoria.py                # memoria a lungo termine: contatore lezioni, preferenze, log
```

## Installazione

Copia la cartella `appunti-lezioni/` in `~/.config/opencode/skills/`:

```bash
cp -r appunti-lezioni ~/.config/opencode/skills/
```

## Uso

Chiedi alla skill «appunti della lezione» allegando le fonti. La pipeline: estrazione (vision preferita all'OCR) → frammenti per sezione → assemblaggio → verifica. Gli script si invocano a mano così:

```bash
python3 scripts/assembla.py --frammenti DIR --lezione NN --titolo "..." --tema ... --dest DIR
python3 scripts/verifica.py NOTA.md --immagini DIR --sezioni FILE --fonti FILE --modalita studio
python3 scripts/memoria.py registra --out DIR --lezione NN --file NOME.md ...
```

## Note

- La numerazione delle domande (`Domanda k` / `RISPOSTA k`) deve essere **unica globalmente** tra i frammenti: `assembla.py` rinumera in ordine ma accoppia le risposte per il numero scritto.
- Le versioni non si sovrascrivono: ogni rigenerazione crea `-v2`, `-v3`, ...