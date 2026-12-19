# Struttura di una sezione di studio (modalità `studio`)

Origine: rapporto «Struttura scientifica dei testi di studio» (5 filoni di ricerca, lettura di abstract e pagine). Solidità: **A** = meta-analisi lette, **M** = evidenza parziale o su materiale diverso, **B** = inferenza. Applica A e M; le B sono facoltative. Nessuna evidenza è stata testata su note generate da un LLM, quindi tutte queste regole sono ipotesi ben fondate, non garanzie.

Regola madre: **gli aiuti allo studio non aggiungono fatti**. Domande, risposte e prompt usano solo ciò che è già nella sezione. Se la fonte non dà abbastanza materiale per una domanda, non scriverla.

## Ordine degli elementi in ogni sezione `##`

1. **Prequestion** (M; g = 0,54 sul materiale interrogato, 0,04 su quello non interrogato): 2-4 domande sulle idee centrali, senza risposta.
   ```markdown
   > [!tip] Prima di leggere
   > Che cosa distingue una fase da quella successiva?
   ```
   Un solo callout; le domande sono righe dello stesso callout, ognuna su riga propria con `>`.
2. **Ancora al noto** (M-B): una frase che collega il tema a ciò che lo studente sa già («Finora hai visto X; qui si aggiunge Y»), solo se X è nella stessa lezione.
3. **Concetto**: definizione (callout `[!def]`), poi spiegazione. Titoli informativi (M; signaling d = 0,38). Grassetto sui termini chiave, mai su frasi intere.
4. **Esempio svolto corretto prima di ogni procedura nuova** (A, ma g = 0,48 solo in matematica). Passi con il loro scopo («Scopo: …») invece del solo «come» (M-B, subgoal label). Solo esempi presenti nelle fonti.
5. **Auto-spiegazione** (A; g = 0,55): dopo un esempio o una derivazione, 1-2 domande «perché questo passo segue?» in un callout `[!tip] Spiegati il perché`. Senza risposta.
6. **Errore comune** (M-B): solo se le fonti segnalano un errore tipico. Callout `[!error] Errore comune`: affermazione sbagliata, perché è sbagliata, versione corretta.
7. **Diagramma o concept map** (A-M; costruiti dallo studente g = 0,72, già pronti 0,43): solo con relazioni esplicite nelle fonti. Figure solo se spiegano una relazione o un processo, mai decorative (M).
8. **Domande di recupero, 3-6 per sezione** (A; g ≈ 0,5-0,6; formato uguale a quello d'esame 0,53 contro 0,40): risposta breve, completamento o «perché/applica». Formato:
   ```markdown
   > [!esercizio] Domanda 1
   > Quali sono le quattro fasi del modello a cascata, in ordine?

   RISPOSTA 1: Requisiti, progetto, codifica, test.
   ```
   Il titolo è esattamente `Domanda k` (k locale, da 1 in ogni frammento). La riga `RISPOSTA k:` sta fuori dal callout, su una riga sola, senza note a piè di pagina; `assembla.py` le sposta in `## Risposte alle domande` a fine nota. Risposta = frase completa con una breve spiegazione, non solo la parola chiave (M: il feedback con spiegazione aiuta).

## Regole trasversali

- **Sezioni brevi con una sola idea** (M-B): se una `##` supera circa 4500 caratteri di fonte, valuta se è due sezioni.
- **Niente doppioni** dello stesso contenuto in due forme nella stessa unità (B-M).
- **Niente riassunti pre-scritti al posto del recupero** (B-M). Nessuna sezione «Riassunto» che ripete la teoria.
- **Revisione cumulativa** (A per la spaziatura, B per la sua realizzazione in un testo): nelle lezioni dalla seconda in poi, 2-3 domande di recupero su lezioni precedenti solo se esistono note precedenti nella cartella e se la teoria richiamata è già lì; la domanda cita la lezione («Lezione 03») e la risposta sta nella stessa sezione risposte. Se non è possibile verificare quella teoria, omettila.
- **Interleaving** (M): solo per concetti facilmente confondibili, un breve set «quale concetto si applica?»; non è obbligatorio.
- **Densità**: nessuna quota di callout, note o diagrammi. Nessuna fonte indica una densità uniforme ottimale (regola 24 del rapporto): le parti difficili possono richiederne di più. `verifica.py --densita` stampa i numeri solo per informazione.
- **Modalità `fedele`**: niente prequestion, niente prompt, niente domande né risposte; resta solo la teoria e il resto della skill.

## Cose che questa struttura NON prova

- Dove stia meglio la sezione delle risposte (a fine nota è una scelta di compatibilità con o2l, non una prova sul «cover and recall»).
- Quante domande siano ottimali (3-6 viene da inferenza sui singoli studi).
- Che domande scritte da un modello da 3B attivi siano buone quanto quelle di un docente: vanno lette a mano nelle prime lezioni, e il revisore le controlla solo contro le fonti.
