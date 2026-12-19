# Tracciabilità delle regole

Ogni regola di `SKILL.md` con la sua origine. `DECISIONE` = scelta di progetto, non ricavata da un file: modificabile.

| Regola | Origine |
|---|---|
| Percorso skill `~/.config/opencode/skills/<nome>/SKILL.md`, `references/` e `scripts/` letti a richiesta | opencode.ai/docs/skills (WebFetch) |
| Tool MCP si chiama `<server>_<tool>` -> `mineru_parse_documents` | opencode.ai/docs/mcp-servers (WebFetch) |
| `read` passa PNG/JPEG/PDF al modello | opencode.ai/docs/tools (WebFetch) |
| Parametri `file_sources`, `language` di MinerU | prompt dell'utente (non verificati: MinerU non è raggiungibile da qui) |
| Sintassi o2l (callout, note, immagini, formule, label, diagrammi) | `Guida alla sintassi.md`, `Mermaid.md`, `Diagrammi.md` |
| Mermaid senza HTML, etichette tra virgolette | `Mermaid.md` + `concept-made-easy.md` + sciame `sintassi.md` |
| Sezioni 1500-4500 caratteri | README dello sciame (`prepare`) |
| Una sezione per volta, contesto 16k | kit v2, sezione «Profilo Qwen4» |
| Classificazione immagini MANTENERE/ELIMINARE, nel dubbio elimina | kit v2 `curatore-immagini.md` |
| Larghezza immagini 150-450 | sciame `sintassi.md`, kit v2 |
| Libro: contrasti reali, max 15 parole letterali | sciame `appunti-verificatore-libro` |
| Vince correzione esplicita del docente, poi la slide | sciame `appunti-redattore-sezione` |
| Tag callout `def example esercizio lab warning error info quote` e uso | `formatta-note/SKILL.md` + guida |
| Titolo callout senza `$ * _ ^ ~ \ [ ]` | `formatta-note/SKILL.md` |
| `# Lezione NN Titolo` prima riga | sciame orchestratore/`assemble` |
| Esempi didattici e esercizi si TENGONO | DECISIONE: il prompt chiede il 99,9% e fuori solo il rumore; il vecchio kit li scartava |
| Contenuto delle note a piè di pagina | DECISIONE: prompt chiede note per termini non spiegati; fonte del testo = libro, altrimenti conoscenza generale minima |
| `\index{}` sulla definizione | DECISIONE |
| Nessuna sovrascrittura: suffisso `-v2` | DECISIONE (il kit v2 chiedeva conferma; il prompt vieta human-in-the-loop) |
| Cartella di lavoro `/tmp/appunti-lezione-NN/` | DECISIONE |

| `sezioni.py`: taglio su titoli, fallback sui paragrafi | DECISIONE: il formato reale di MinerU non è stato ispezionato; provato solo su Markdown sintetico |
| `esempio.md` | DECISIONE: il kit v2 indica gli esempi few-shot come meccanismo più efficace su modelli piccoli; il contenuto dell'esempio è inventato, la forma segue la guida o2l; la nota d'esempio passa `verifica.py` |

## Aggiunte della versione 4

| Regola / file | Origine |
|---|---|
| Skill scoperta dal binario; `name` = nome cartella, `description` obbligatoria | `opencode debug skill` su OpenCode 1.19.6 (eseguito) |
| Cartelle agenti `agent(s)/`, campi frontmatter ammessi (`mode, model, steps, permission, temperature, top_p, variant...`) | skill built-in `customize-opencode` di OpenCode 1.19.6 (letta) |
| Config permessi accettata; ultima regola che combacia vince; agente con `edit/bash/webfetch: deny`; `task` limitato a `revisore-appunti`; cartella della skill già leggibile | `opencode debug config` e `opencode debug agent` (eseguiti su config reale) |
| `bash` e `edit` sono regole distinte: una redirezione `>` da shell non è bloccata da `edit: deny` | DEDUZIONE dalla struttura dei permessi, non testata: per questo `install/` nega anche `rm`, `mv`, `sed -i`, `chmod` |
| Formato di risposta del revisore a righe, non JSON | kit v2 («su modelli piccoli il JSON è fragile») e sciame (verificatore) |
| `verifica.py --json` | DECISIONE: l'output lo legge il modello, non l'utente |
| `abbina.py` (aula: ogni paragrafo in una sola sezione; libro: top N) | metodo lessicale come lo sciame (README `abbina`); provato solo su testi sintetici |
| `assembla.py`: rinumerazione note, nessuna sovrascrittura | DECISIONE; provato su frammenti sintetici |
| `memoria.py`: file `CARTELLA_OUTPUT/.appunti-memoria.md` | kit v2 `MEMORY.md`; posizione = DECISIONE (file nascosto fuori da `Lezioni/`, per non farlo vedere a o2l come nota) |
| `webfetch: ask` come unica eccezione al «niente human-in-the-loop» | DECISIONE: la scheda del modello avverte che segue qualunque istruzione; il contenuto web è l'unico input non locale. Cambia in `allow`/`deny` se preferisci |
| Fatti sul modello (campionamento, thinking, contesto, visione, Basalt) | schede Hugging Face, vedi `references/modello-qwen4.md` |

## Aggiunte della versione 5 (aiuti allo studio)

Fonte comune: `reports/Struttura scientifica dei testi di studio.md` (5 filoni; letti abstract e pagine, molte fonti di seconda mano). Solidità: A = meta-analisi lette, M = parziale, B = inferenza.

| Regola | Solidità | Nota |
|---|---|---|
| Domande di recupero 3-6, formato d'esame | A | g ≈ 0,5-0,6 (Rowland 2014; Adesope 2017; Yang et al. in aula). Il numero 3-6 è inferenza |
| Risposte separate, con spiegazione | A (feedback) / B (posizione) | la posizione a fine nota è scelta di compatibilità con o2l, non provata |
| Prequestion 2-4 senza risposta | M | g = 0,54 sul materiale interrogato, 0,04 sul resto (St. Hilaire et al.) |
| Esempio svolto corretto con scopo dei passi | A / M-B | g = 0,48 solo matematica (Barbieri 2023); subgoal label: un quasi-esperimento in Java |
| Prompt di auto-spiegazione | A / B | g = 0,55 (Bisra 2018); il moderatore negativo riportato su Barbieri 2023 non è confermato |
| Concept map/diagramma con relazioni esplicite | A-M | costruiti g = 0,72, studiati 0,43 (Schroeder 2018): per lo studente è meglio ridisegnarli (`protocollo-studio.md`) |
| Titoli informativi, grassetto misurato | M | signaling d = 0,38 (Alpizar et al. 2020) |
| Revisione cumulativa, interleaving selettivo | A / B, M | interleaving non significativo sui testi espositivi |
| Nessuna quota di densità; `--densita` solo informativo | B (assenza di evidenza) | regola 24 del rapporto |
| Niente `<details>` né callout pieghevoli | tecnica | HTML grezzo vietato dallo sciame; compatibilità o2l dei pieghevoli non verificata |
| La copertura ignora domande, prequestion e risposte | tecnica | altrimenti ripeterebbero i termini e renderebbero il controllo lessicale più lasco |

Discrepanze di citazione del rapporto, non risolte: Ginns 2006 (d = 0,85 di seconda mano, ≈ 0,72 e 0,82 a memoria); Kalyuga et al. 2003 (ordine degli autori); Yang et al. (2020 o 2021); Kobayashi (anno/rivista); Karpicke et al. 2009 (da memoria); Mahar 1992 è una tesi; il g = 0,37 su studi di Mayer viene da un blog.

## Discrepanze trovate tra le fonti (non risolte)

- Colonne: la guida usa `[!2colum]`, `formatta-note` usa `[!colonne]`. La skill usa `2colum` (guida); da verificare col convertitore.
- Etichetta figura: il prompt scrive `![[img|200]]` con `{#fig:}`, la guida la mostra solo sulla forma `![alt|w](file){#fig:}`. La skill usa quest'ultima quando serve il richiamo.
- Il lint di `appunti-swarm` rifiuta note a piè di pagina, tag diversi da `def info warning error quote` e `---`: incompatibile con questa skill.

## Limiti noti dei controlli (`scripts/verifica.py`)

- La copertura confronta radici di 6 lettere tra `sezioni.txt` e la nota: prova la presenza dei termini, non la fedeltà né la completezza semantica.
- Sintassi controllata: tag callout della guida, righe vuote attorno ai callout, linguaggio nei fence, note a piè di pagina, immagini, etichette `@fig/@tab/@eq`, frontmatter e `#tag` rispetto alle fonti. Non è un lint completo del convertitore: l'unica prova definitiva è `o2l build`.
- Provato solo su PDF e note sintetici (8 casi), non su slide reali.
