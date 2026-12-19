#!/usr/bin/env python3
"""Abbina i paragrafi di una fonte (trascrizione d'aula o libro) alle sezioni di slide.

Uso:
  abbina.py --sezioni DIR --fonte FILE --out DIR --suffisso aula  [--modo unico]
  abbina.py --sezioni DIR --fonte LIBRO --out DIR --suffisso libro --modo top --top 3

DIR delle sezioni = output di sezioni.py (s001.md, ...).
Modo `unico` (aula): ogni paragrafo finisce in UNA sola sezione (la piu' simile; se nessuna
parola in comune, resta nella sezione del paragrafo precedente). Nessun paragrafo si perde.
Modo `top` (libro): ogni sezione riceve i N paragrafi piu' simili (un paragrafo puo' stare in piu' sezioni).
Crea OUT/sNNN.<suffisso>.md solo per le sezioni che ricevono testo, piu' OUT/abbinamento.tsv.
Metodo lessicale (radici di 6 lettere, pesi IDF): con trascrizioni molto storpiate puo'
assegnare un paragrafo alla sezione accanto; il contenuto non si perde.
Solo libreria standard.
"""
import argparse
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path


def toks(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return [w[:6] for w in re.findall(r"[a-z0-9]{4,}", s)]


def paragrafi(testo):
    out = []
    for p in re.split(r"\n\s*\n", testo.replace("\r\n", "\n")):
        p = p.strip()
        if not p:
            continue
        if len(p) > 900:  # trascrizione senza a capo: spezza sulle frasi
            cur = ""
            for f in re.split(r"(?<=[.!?])\s+", p):
                if cur and len(cur) + len(f) > 700:
                    out.append(cur.strip())
                    cur = ""
                cur += f + " "
            if cur.strip():
                out.append(cur.strip())
        else:
            out.append(p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sezioni", required=True)
    ap.add_argument("--fonte", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--suffisso", required=True)
    ap.add_argument("--modo", choices=["unico", "top"], default="unico")
    ap.add_argument("--top", type=int, default=3)
    a = ap.parse_args()

    files = sorted(Path(a.sezioni).glob("s[0-9][0-9][0-9].md"))
    if not files:
        raise SystemExit("ERRORE: nessun sNNN.md in " + a.sezioni)
    sez = {f.stem: set(toks(f.read_text(encoding="utf-8"))) for f in files}
    n = len(sez)
    df = Counter(t for s in sez.values() for t in s)
    idf = {t: math.log((n + 1) / (c + 0.5)) + 1 for t, c in df.items()}
    pars = paragrafi(Path(a.fonte).read_text(encoding="utf-8", errors="ignore"))

    def punteggio(p, s):
        tp = set(toks(p))
        if not tp:
            return 0.0
        return sum(idf[t] for t in tp & sez[s]) / math.sqrt(len(tp))

    ids = list(sez)
    ass = {i: [] for i in ids}
    prec = ids[0]
    righe = []
    for k, p in enumerate(pars, 1):
        pt = {s: punteggio(p, s) for s in ids}
        if a.modo == "unico":
            best = max(ids, key=lambda s: pt[s])
            if pt[best] == 0:
                best = prec
            prec = best
            ass[best].append((pt[best], k, p))
            righe.append(f"p{k:03d}\t{best}\t{pt[best]:.2f}\t{p[:60]!r}")
        else:
            for s in ids:
                if pt[s] > 0:
                    ass[s].append((pt[s], k, p))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    creati = 0
    for s, lst in ass.items():
        if a.modo == "top":
            lst = sorted(sorted(lst, reverse=True)[: a.top], key=lambda x: x[1])
        if not lst:
            continue
        (out / f"{s}.{a.suffisso}.md").write_text("\n\n".join(x[2] for x in lst) + "\n", encoding="utf-8")
        creati += 1
        if a.modo == "top":
            righe += [f"p{k:03d}\t{s}\t{sc:.2f}\t{p[:60]!r}" for sc, k, p in lst]
    (out / "abbinamento.tsv").write_text("paragrafo\tsezione\tpunteggio\tinizio\n" + "\n".join(righe) + "\n", encoding="utf-8")
    print(f"{len(pars)} paragrafi -> {creati} sezioni con {a.suffisso} in {out}")


if __name__ == "__main__":
    main()
