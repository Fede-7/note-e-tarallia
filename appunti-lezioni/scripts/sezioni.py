#!/usr/bin/env python3
"""Divide una fonte Markdown in sezioni da 1500-4500 caratteri, tagliate sui titoli.

Uso: sezioni.py FONTE.md --out DIR
Crea DIR/s001.md, s002.md, ...; DIR/manifest.tsv (id, caratteri, primo titolo) e
DIR/sezioni.txt (tutti i titoli della fonte, uno per riga: serve a verifica.py --sezioni).
Se la fonte non ha titoli Markdown, taglia sui paragrafi (righe vuote).
Solo libreria standard.
"""
import argparse
import re
from pathlib import Path

MIN, MAX = 1500, 4500
TITOLO = re.compile(r"^#{1,6}\s+\S")


def blocchi(righe):
    """Lista di blocchi; ogni blocco inizia da un titolo (o e' il testo iniziale)."""
    out, cur, fence = [], [], False
    for r in righe:
        if r.strip().startswith("```"):
            fence = not fence
        if not fence and TITOLO.match(r) and cur:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    if len(out) == 1:  # nessun titolo: paragrafi
        par, cur = [], []
        for r in righe:
            if not r.strip() and cur:
                par.append(cur)
                cur = []
            else:
                cur.append(r)
        if cur:
            par.append(cur)
        out = par
    return out


def spezza_lungo(b):
    """Un blocco oltre MAX viene diviso sulle righe vuote."""
    testo = "\n".join(b)
    if len(testo) <= MAX - 300:
        return [b]
    parti, cur, n = [], [], 0
    for i, r in enumerate(b):
        prossima = len(b[i + 1]) if i + 1 < len(b) else 0
        if not r.strip() and cur and n + prossima > MAX - 300:
            parti.append(cur)
            cur, n = [], 0
            continue
        cur.append(r)
        n += len(r) + 1
    if cur:
        parti.append(cur)
    return parti


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fonte")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    righe = Path(a.fonte).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    sezioni, cur, n = [], [], 0
    for b in (p for b in blocchi(righe) for p in spezza_lungo(b)):
        L = len("\n".join(b))
        if cur and n >= MIN or cur and n + L > MAX:
            sezioni.append(cur)
            cur, n = [], 0
        cur += b + [""]
        n += L
    if cur:
        sezioni.append(cur)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    man = []
    for i, s in enumerate(sezioni, 1):
        testo = "\n".join(s).strip() + "\n"
        (out / f"s{i:03d}.md").write_text(testo, encoding="utf-8")
        t = next((x for x in s if TITOLO.match(x)), next((x for x in s if x.strip()), ""))
        man.append(f"s{i:03d}\t{len(testo)}\t{t.strip()[:80]}")
    (out / "manifest.tsv").write_text("\n".join(man) + "\n", encoding="utf-8")
    titoli = [re.sub(r"^#+\s+", "", r).strip() for r in righe if TITOLO.match(r)]
    (out / "sezioni.txt").write_text("\n".join(titoli) + "\n", encoding="utf-8")
    print(f"{len(sezioni)} sezioni, {len(titoli)} titoli -> {out}")


if __name__ == "__main__":
    main()
