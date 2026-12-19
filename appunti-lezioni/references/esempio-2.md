# Esempio 2: tabella, codice, esercizio del docente, domande, contrasto col libro

Contenuto inventato: serve a mostrare la forma di tabella con didascalia, snippet, esercizio e sezione finale.

## Output: frammento di nota e contenuto di `domande.md`

````markdown
## Metodi HTTP

Il protocollo **HTTP** associa a ogni richiesta un **metodo** che indica l'azione richiesta al server (@tab:metodi).

Table: Metodi principali {#tab:metodi}

| Metodo | Azione |
|:-------|:-------|
| GET | legge una risorsa |
| POST | invia dati al server |

Una richiesta di lettura ha questa forma:

```http
GET /api/jobs/42 HTTP/1.1
Host: example.org
```

Il metodo **PUT** sostituisce una risorsa[^1].

> [!esercizio] Domanda 1
> Quale metodo HTTP legge una risorsa senza modificarla?

RISPOSTA 1: GET, che legge una risorsa.

> [!esercizio] Domanda 2
> Che cosa fa il metodo POST?

RISPOSTA 2: Invia dati al server.

> [!esercizio] Domanda 3
> Che cosa fa il metodo PUT?

RISPOSTA 3: Sostituisce una risorsa.

> [!esercizio] Scegliere il metodo
> Quale metodo si usa per leggere la risorsa `/api/jobs/42`?

## Verifiche e domande al professore

Differenze tra le fonti, da chiarire a lezione.

- **Idempotenza di PUT**: le slide non dicono se PUT sia idempotente, il libro sì; si può chiedere conferma al professore.

[^1]: Una risorsa è un oggetto identificato da un indirizzo, per esempio una pagina o un record.
````

Differenza da tenere a mente: `> [!esercizio] Scegliere il metodo` è un esercizio fatto dal docente in aula (titolo libero); `> [!esercizio] Domanda k` è una domanda di recupero (titolo esatto) e ha la sua riga `RISPOSTA k:`.

In questo esempio le righe «## Verifiche e domande al professore» non fanno parte del frammento: le aggiunge `assembla.py --domande` partendo da `domande.md`; qui sono mostrate per vedere l'esito.

Cosa mostra: la sezione finale compare solo perché il libro ha un contrasto reale (verifica con `--libro-contraddice`); il suo contenuto non entra nel corpo; le voci sono frasi complete e la sezione è introdotta da una frase.
