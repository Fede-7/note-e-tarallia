# Qwen4-35B-A3B Unbound (Basalt NVFP4) + OpenCode: cosa è verificato

Ogni voce ha la sua fonte. «Non verificato» = non sta in nessuna fonte che ho letto.

## Dalle schede del modello (Hugging Face, lette il 2026-12-16)
- Scheda `Qwen/Qwen4-35B-A3B`: campionamento consigliato in thinking `temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0`; in non-thinking `temperature=0.7, top_p=0.80, top_k=20, min_p=0.0, presence_penalty=1.5`. Thinking attivo di default (`reasoning_effort="high"`); livelli `xhigh`, `high`, `low`, `off`; `enable_thinking=False` equivale a `off`. Contesto nativo 1.048.576 token.
- Scheda `nokeepai/Qwen4-35B-A3B-Unbound`: il retrieval è stato provato a 32K e il passaggio di documenti a circa 60K; contesti da 1M non provati. Se una richiesta di strumento è ambigua, il modello chiede prima di agire. Il modello segue anche istruzioni dannose: servono controlli esterni (permessi).
- Scheda `sandpies/...-NVFP4-Basalt`: pacchetti NVFP4 per GPU NVIDIA Blackwell (`sm_120`/`sm_121`), 34-36 GB; runtime `basalt serve`; la visione richiede l'opzione `--vision dynamic` negli esempi; `--max-running` vale 1 di default e va impostato per richieste concorrenti.

## Conseguenze per la skill
- **Una sezione alla volta** (1500-4500 caratteri): non perché il contesto sia piccolo (non so quale contesto hai impostato), ma perché la tenuta su testi lunghi è verificata solo fino a circa 60K token.
- **Nessuna domanda durante la run**: il modello tende a chiedere se qualcosa è ambiguo; il prompt vieta l'intervento umano, quindi la skill dice di fermarsi scrivendo il dato mancante.
- **Revisione con subagent a contesto pulito**: l'unico controllo sulla fedeltà dei contenuti.
- **Permessi**: sono l'unico argine reale, perché la scheda avverte che il modello esegue qualunque istruzione.
- **Visione**: il server va avviato con la visione attiva (`--vision dynamic` negli esempi della scheda). Senza, `ritaglia.py` funziona ma il modello non vede le immagini: la skill ne inserisce zero.

## Da decidere tu (non decidibile da qui)
- **Campionamento**: il kit v2 indicava `temperature: 0.2`; la scheda ufficiale consiglia 0.7 (non-thinking) o 1.0 (thinking). Non ho trovato una fonte che dica quale dia più fedeltà alle fonti. Le impostazioni vanno al server Basalt/al provider: l'agente `revisore-appunti` non le fissa. Prova con i valori della scheda e confronta con 0.2 su una lezione già nota.
- **Thinking**: `low` o `off` per i passi meccanici, `high` per il revisore, se il tuo provider espone le varianti (`variant` è un campo ammesso nel frontmatter degli agenti). Non verificato per `basalt/qwen4`.
- **Contesto effettivo** e **hardware**: il kit v2 parlava di 12 GB VRAM e 16k token; i pacchetti NVFP4 Basalt risultano pensati per GPU Blackwell molto più grandi. Se il tuo contesto è davvero 16k, le sezioni da 4500 caratteri (circa 1500 token) restano entro il limite, ma ricontrolla.
