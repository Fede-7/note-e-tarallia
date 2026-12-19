#!/usr/bin/env python3
"""Memoria a lungo termine: contatore lezioni, preferenze, log. File: CARTELLA_OUTPUT/.appunti-memoria.md

  memoria.py leggi    --out CARTELLA_OUTPUT           stampa il file (lo crea se manca)
  memoria.py prossimo --out CARTELLA_OUTPUT           stampa il prossimo NN a due cifre
  memoria.py registra --out CARTELLA_OUTPUT --lezione NN --file NOME.md --note N --immagini T/S --diagrammi D --contrasti C

Le righe sotto «## Preferenze» sono dell'utente: lo script non le modifica.
Solo libreria standard.
"""
import argparse
import re
from datetime import date
from pathlib import Path

BASE = """# Memoria appunti

## Contatori
- ultima lezione: 0

## Preferenze
- larghezza immagini predefinita: 300

## Log lezioni
"""


def path(out):
    return Path(out) / ".appunti-memoria.md"


def carica(out):
    p = path(out)
    if not p.exists():
        Path(out).mkdir(parents=True, exist_ok=True)
        p.write_text(BASE, encoding="utf-8")
    return p, p.read_text(encoding="utf-8")


def ultima(t):
    m = re.search(r"^- ultima lezione:\s*(\d+)", t, re.M)
    return int(m[1]) if m else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["leggi", "prossimo", "registra"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--lezione")
    ap.add_argument("--file")
    ap.add_argument("--note", default="0")
    ap.add_argument("--immagini", default="0/0")
    ap.add_argument("--diagrammi", default="0")
    ap.add_argument("--contrasti", default="0")
    a = ap.parse_args()
    p, t = carica(a.out)
    if a.cmd == "leggi":
        print(t)
    elif a.cmd == "prossimo":
        print(f"{ultima(t) + 1:02d}")
    else:
        if not (a.lezione and a.file and re.fullmatch(r"\d{2}", a.lezione)):
            raise SystemExit("ERRORE: servono --lezione NN (due cifre) e --file")
        n = int(a.lezione)
        t = re.sub(r"^- ultima lezione:\s*\d+", f"- ultima lezione: {max(n, ultima(t))}", t, flags=re.M)
        t = t.rstrip("\n") + f"\n- {date.today()} | lezione {a.lezione} | {a.file} | note piè: {a.note} | immagini tenute/scartate: {a.immagini} | diagrammi: {a.diagrammi} | contrasti libro: {a.contrasti}\n"
        p.write_text(t, encoding="utf-8")
        print("registrato:", p)


if __name__ == "__main__":
    main()
