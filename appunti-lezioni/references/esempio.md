# Esempio completo (da imitare nel formato, non nel contenuto)

Contenuto inventato solo per mostrare la forma. Le fonti reali decidono sempre il contenuto.

## Input: sezione di slide (da MinerU) + trascrizione dell'aula

```text
SLIDE
## Modello a cascata
- Fasi in sequenza: requisiti, progetto, codifica, test
- Ogni fase finisce prima che inizi la successiva
- Rischio: errori nei requisiti scoperti tardi
## Matrice di rischio
Probabilità x Impatto = Esposizione

TRASCRIZIONE
ok quindi il cascata, ragazzi, l'ho usato anche in un'azienda dove lavoravo... comunque
il problema è che se sbagli i requisiti te ne accorgi al test. L'esposizione la calcolate
moltiplicando, per esempio probabilità 0,5 e impatto 4 fa 2. Poi vedremo il V-model.
```

## Output: frammento di nota (modalità `studio`)

Il frammento è un file `sNNN.md`: `assembla.py` rinumera note e domande e sposta le righe `RISPOSTA` in fondo alla nota.

````markdown
## Modello a cascata

> [!tip] Prima di leggere
> In che ordine si svolgono le fasi di sviluppo?
> Che cosa succede se un requisito è sbagliato?

Il **modello a cascata**[^1] organizza lo sviluppo in quattro fasi in sequenza: requisiti, progetto, codifica, test. Ogni fase termina prima che inizi la successiva.

```mermaid
flowchart LR
    A["Requisiti"] --> B["Progetto"] --> C["Codifica"] --> D["Test"]
```

> [!warning] Rischio principale
> Un errore nei requisiti si scopre solo in fase di test, quando correggerlo costa di più.

> [!tip] Spiegati il perché
> Perché un errore nei requisiti emerge solo alla fine?

> [!esercizio] Domanda 1
> Quali sono le quattro fasi del modello a cascata, in ordine?

RISPOSTA 1: Requisiti, progetto, codifica e test, svolte in sequenza senza sovrapposizioni.

> [!esercizio] Domanda 2
> In quale fase si scopre un errore nei requisiti?

RISPOSTA 2: Solo nella fase di test, perché le fasi non si sovrappongono.

> [!esercizio] Domanda 3
> Perché il modello a cascata è rischioso quando i requisiti sono incerti?

RISPOSTA 3: Perché un requisito sbagliato viene scoperto tardi, a fine sviluppo, e correggerlo costa di più.

## Matrice di rischio

L'**esposizione** al rischio misura quanto un rischio pesa: si ottiene moltiplicando la probabilità (un numero tra 0 e 1) per l'impatto.

$$
\text{Esposizione} = P \cdot I \label{eq:esposizione}
$$

> [!example] Calcolo dell'esposizione
> Con probabilità 0,5 e impatto 4, per @eq:esposizione l'esposizione vale 2.

> [!esercizio] Domanda 4
> Come si calcola l'esposizione a un rischio?

RISPOSTA 4: Moltiplicando la probabilità per l'impatto.

[^1]: Si chiama "a cascata" perché il lavoro scende da una fase alla successiva senza tornare indietro.
````

Cosa mostra l'esempio:
- l'aneddoto aziendale e il «poi vedremo il V-model» sono rumore: non entrano;
- l'esempio numerico è didattico: entra come `[!example]`;
- il termine che il docente non spiega (cascata) ha la nota a piè di pagina; il concetto dato per scontato (probabilità tra 0 e 1) ha una riga inline;
- il diagramma rende esplicita una sequenza già scritta nella slide, senza aggiungere fasi;
- prequestion e prompt «Spiegati il perché» non hanno risposta; le domande di recupero 1-3 sono nel formato d'esame e usano solo ciò che la sezione dice; le risposte sono frasi complete;
- nella modalità `fedele` si omettono prequestion, `Spiegati il perché`, domande e risposte;
- nessun frontmatter, nessun `#tag`.
