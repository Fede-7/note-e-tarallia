# Installazione (OpenCode 1.19.6, verificato)

1. **Skill**: copia la cartella `appunti-lezioni/` in `~/.config/opencode/skills/`.
2. **Agente revisore**: copia `install/agents/revisore-appunti.md` in `~/.config/opencode/agents/`. Controlla la riga `model:` (`basalt/qwen4` è il nome dal tuo prompt).
3. **Permessi**: unisci `install/opencode.permessi.json` al tuo `~/.config/opencode/opencode.json`. Sostituisci `CARTELLA_OUTPUT` con il percorso assoluto reale (due punti) e adatta `/home/fede/Scaricati/**` se le fonti stanno altrove. Se hai già un blocco `permission`, fondi le chiavi a mano.
4. **Regole di progetto**: aggiungi `install/AGENTS.snippet.md` al tuo `AGENTS.md`.
5. Riavvia OpenCode (la config non si ricarica a caldo).
6. Controlli: `opencode debug skill` (deve elencare `appunti-lezioni`), `opencode debug agent revisore-appunti` (edit/bash/webfetch deny), `opencode debug config`.
7. Server Basalt con la visione attiva (negli esempi della scheda: `--vision dynamic`), altrimenti il modello non vede le immagini.
8. `uv` serve per `ritaglia.py` (`uv run --with pymupdf`). Gli altri script usano solo Python 3.

Limite noto: `edit: deny` non ferma una scrittura fatta con redirezione dalla shell (`> file`). I divieti su `rm`, `mv`, `sed -i`, `chmod` riducono il rischio ma non lo eliminano: tieni le fonti in sola lettura anche dal filesystem (`chmod -R a-w`) se vuoi essere sicuro.
