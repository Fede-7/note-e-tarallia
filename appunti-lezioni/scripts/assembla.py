#!/usr/bin/env python3
"""Assembla i frammenti di sezione in una nota: titolo, frammenti in ordine, note a piè di pagina rinumerate.

Uso: assembla.py --frammenti DIR --lezione NN --titolo "Titolo" --tema slug-tema \
        --dest CARTELLA_OUTPUT/Lezioni [--domande FILE]

- DIR contiene sNNN.md (uno per sezione); ognuno numera le sue note da [^1].
- Le note vengono rinumerate in modo unico e progressivo (ordine di prima comparsa nel testo).
- Prima riga: `# Lezione NN Titolo`. Se --domande esiste e non e' vuoto, aggiunge in fondo
  `## Verifiche e domande al professore` con una frase introduttiva e il contenuto del file.
- Domande di recupero: nel frammento `> [!esercizio] Domanda k` (k locale, da 1) e, su una riga a parte
  fuori dal callout, `RISPOSTA k: testo su una riga`. Lo script le rinumera in modo unico e sposta
  le risposte in `## Risposte alle domande` a fine nota (prima della sezione sul libro).
- Non sovrascrive mai: se lezione-NN-<tema>.md esiste, scrive lezione-NN-<tema>-v2.md (poi -v3, ...).
Solo libreria standard.
"""
import argparse
import re
from pathlib import Path

REF = re.compile(r"\[\^([^\]\s]+)\](?!:)")
DEF = re.compile(r"^\[\^([^\]\s]+)\]:", re.M)


def rinumera(testo, contatore):
    """Sostituisce gli id fuori dai blocchi di codice; ritorna (testo, nuovo contatore)."""
    mappa = {}
    righe, fence = [], None
    for r in testo.split("\n"):
        m = re.match(r"^\s*(`{3,})", r)
        if fence:
            if r.strip().startswith(fence):
                fence = None
            righe.append(r)
            continue
        if m:
            fence = m[1]
            righe.append(r)
            continue
        righe.append(r)
    # prima passata: ordine di comparsa dei richiami
    fuori = []
    fence = None
    for r in righe:
        m = re.match(r"^\s*(`{3,})", r)
        if fence:
            if r.strip().startswith(fence):
                fence = None
            continue
        if m:
            fence = m[1]
            continue
        fuori.append(r)
    for k in REF.findall("\n".join(fuori)):
        if k not in mappa:
            contatore += 1
            mappa[k] = str(contatore)
    for k in DEF.findall("\n".join(fuori)):  # definizioni senza richiamo: numerale comunque
        if k not in mappa:
            contatore += 1
            mappa[k] = str(contatore)
    out, fence = [], None
    for r in righe:
        m = re.match(r"^\s*(`{3,})", r)
        if fence:
            if r.strip().startswith(fence):
                fence = None
            out.append(r)
            continue
        if m:
            fence = m[1]
            out.append(r)
            continue
        r = re.sub(r"\[\^([^\]\s]+)\]", lambda x: f"[^{mappa.get(x[1], x[1])}]", r)
        out.append(r)
    return "\n".join(out), contatore


RISP = re.compile(r"^RISPOSTA (\d+): (.+)$")
DOM = re.compile(r"^(>\s*\[!esercizio\]\s+Domanda\s+)(\d+)(\s*)$")


def domande(testo, contatore):
    """Rinumera le domande «> [!esercizio] Domanda k» e raccoglie le righe «RISPOSTA k: testo».
    Ritorna (testo senza righe RISPOSTA, [(n_globale, risposta)], nuovo contatore, avvisi)."""
    mappa, risposte, avvisi, out, fence = {}, {}, [], [], None
    for r in testo.split("\n"):
        m = re.match(r"^\s*(`{3,})", r)
        if fence:
            if r.strip().startswith(fence):
                fence = None
            out.append(r)
            continue
        if m:
            fence = m[1]
            out.append(r)
            continue
        d = DOM.match(r)
        if d:
            contatore += 1
            mappa[d[2]] = contatore
            out.append(f"{d[1]}{contatore}{d[3]}")
            continue
        s = RISP.match(r)
        if s:
            risposte[s[1]] = s[2].strip()
            continue
        out.append(r)
    fin = []
    for k, g in mappa.items():
        if k in risposte:
            fin.append((g, risposte.pop(k)))
        else:
            avvisi.append(f"domanda {g}: nessuna riga RISPOSTA nel frammento")
    for k in risposte:
        avvisi.append(f"RISPOSTA {k} senza domanda: scartata")
    return "\n".join(out), fin, contatore, avvisi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frammenti", required=True)
    ap.add_argument("--lezione", required=True)
    ap.add_argument("--titolo", required=True)
    ap.add_argument("--tema", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--domande")
    a = ap.parse_args()
    if not re.fullmatch(r"\d{2}", a.lezione):
        raise SystemExit("ERRORE: --lezione deve avere due cifre")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.tema):
        raise SystemExit("ERRORE: --tema deve essere minuscolo con trattini, senza accenti (es. ciclo-di-vita)")
    frs = sorted(Path(a.frammenti).glob("s[0-9][0-9][0-9].md"))
    if not frs:
        raise SystemExit("ERRORE: nessun sNNN.md in " + a.frammenti)
    parti, c, nd, tutte = [f"# Lezione {a.lezione} {a.titolo}", ""], 0, 0, []
    for f in frs:
        t, ris, nd, av = domande(f.read_text(encoding="utf-8").strip("\n"), nd)
        for x in av:
            print(f"AVVISO {f.name}: {x}", file=__import__("sys").stderr)
        tutte += ris
        t, c = rinumera(t, c)
        parti += [t, ""]
    if tutte:
        parti += ["## Risposte alle domande", "", "Prova a rispondere a ogni domanda prima di leggere la risposta.", ""]
        parti += [f"- **Domanda {n}**: {r}" for n, r in sorted(tutte)] + [""]
    if a.domande and Path(a.domande).is_file() and Path(a.domande).read_text(encoding="utf-8").strip():
        parti += ["## Verifiche e domande al professore", "", "Differenze tra le fonti, da chiarire a lezione.", "",
                  Path(a.domande).read_text(encoding="utf-8").strip(), ""]
    dest = Path(a.dest)
    dest.mkdir(parents=True, exist_ok=True)
    p = dest / f"lezione-{a.lezione}-{a.tema}.md"
    v = 2
    while p.exists():
        p = dest / f"lezione-{a.lezione}-{a.tema}-v{v}.md"
        v += 1
    p.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(parti)).rstrip("\n") + "\n", encoding="utf-8")
    print(f"{p} ({len(frs)} sezioni, {c} note a piè di pagina, {len(tutte)} domande con risposta)")


if __name__ == "__main__":
    main()
