#!/usr/bin/env python3
"""Ritaglio di figure da un PDF di slide.

  ritaglia.py elenco PDF
      per ogni pagina: bbox delle immagini raster e del gruppo di disegni vettoriali, gia' in pixel della vista.
  ritaglia.py pagina PDF P --out FILE.png
      renderizza la pagina P (1-based) a zoom 1.5: il modello la guarda e stima il bbox in PIXEL di questo PNG.
  ritaglia.py ritaglia PDF --pagina P --bbox x0,y0,x1,y1 --lezione NN --out DIR [--n K]
      ritaglia il bbox (pixel dell'immagine prodotta da `pagina`) e salva DIR/lezione-NN_K.png a zoom 3.
      Senza --n usa il primo K libero.

Dipendenza: pymupdf (uv run --with pymupdf python ritaglia.py ...).
"""
import argparse
import re
import sys
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:  # versioni vecchie
    import fitz

VISTA = 1.5
SALVA = 3.0


def px(r):
    return tuple(round(v * VISTA) for v in (r.x0, r.y0, r.x1, r.y1))


def cmd_elenco(a):
    doc = fitz.open(a.pdf)
    print(f"pagine: {len(doc)}; bbox in PIXEL della vista prodotta da `pagina` (zoom {VISTA})")
    print("pagina\traster_px\tvettoriale_px\tcaratteri_testo")
    for page in doc:
        rast = [px(fitz.Rect(i["bbox"]) & page.rect) for i in page.get_image_info()]
        dis = [d["rect"] for d in page.get_drawings() if d["rect"].width > 2 or d["rect"].height > 2]
        vett = None
        if len(dis) >= 3:  # tre o piu' tracciati: probabile diagramma
            u = fitz.Rect(dis[0])
            for r in dis[1:]:
                u |= r
            vett = px(u & page.rect)
        print(f"{page.number + 1}\t{rast or '-'}\t{vett or '-'}\t{len(page.get_text())}")


def cmd_pagina(a):
    doc = fitz.open(a.pdf)
    page = doc[a.p - 1]
    pix = page.get_pixmap(matrix=fitz.Matrix(VISTA, VISTA))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    pix.save(a.out)
    print(f"{a.out} {pix.width}x{pix.height} px (zoom {VISTA}); pagina PDF {page.rect.width:.0f}x{page.rect.height:.0f} pt")


def prossimo_k(out, nn):
    usati = [int(m[1]) for f in out.glob(f"lezione-{nn}_*.png") if (m := re.fullmatch(rf"lezione-{nn}_(\d+)\.png", f.name))]
    return max(usati, default=0) + 1


def cmd_ritaglia(a):
    if not re.fullmatch(r"\d{2}", a.lezione):
        sys.exit("ERRORE: --lezione deve avere due cifre (es. 05)")
    doc = fitz.open(a.pdf)
    page = doc[a.pagina - 1]
    x0, y0, x1, y1 = (float(v) / VISTA for v in a.bbox.split(","))
    m = a.margine / VISTA
    rect = fitz.Rect(x0 - m, y0 - m, x1 + m, y1 + m) & page.rect
    if rect.is_empty or rect.width < 20 or rect.height < 20:
        sys.exit(f"ERRORE: bbox vuoto o troppo piccolo dopo l'intersezione con la pagina: {rect}")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    k = a.n or prossimo_k(out, a.lezione)
    path = out / f"lezione-{a.lezione}_{k}.png"
    if path.exists():
        sys.exit(f"ERRORE: {path} esiste gia'")
    pix = page.get_pixmap(matrix=fitz.Matrix(SALVA, SALVA), clip=rect)
    s = pix.samples
    if len(set(s[i] for i in range(0, len(s), max(1, len(s) // 4000)))) < 3:
        sys.exit("ERRORE: il ritaglio e' uniforme (vuoto): bbox sbagliato")
    pix.save(path)
    print(f"{path} {pix.width}x{pix.height}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("elenco"); e.add_argument("pdf"); e.set_defaults(f=cmd_elenco)
    p = sub.add_parser("pagina"); p.add_argument("pdf"); p.add_argument("p", type=int); p.add_argument("--out", required=True); p.set_defaults(f=cmd_pagina)
    r = sub.add_parser("ritaglia"); r.add_argument("pdf"); r.add_argument("--pagina", type=int, required=True)
    r.add_argument("--bbox", required=True); r.add_argument("--lezione", required=True)
    r.add_argument("--out", required=True); r.add_argument("--n", type=int)
    r.add_argument("--margine", type=float, default=8, help="pixel aggiunti su ogni lato (default 8)"); r.set_defaults(f=cmd_ritaglia)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
