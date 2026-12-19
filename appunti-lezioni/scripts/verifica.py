#!/usr/bin/env python3
"""Verifica una nota di lezione contro i criteri di accettazione.

Uso: verifica.py NOTA.md --immagini DIR --sezioni sezioni.txt --fonti F1 [F2 ...] [--libro-contraddice]
Exit 1 se c'e' almeno un ERR.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

CALLOUT_OK = set("def info example warning error lab esercizio tip teorema lemma proposizione "
                 "corollario dimostrazione quote aside 2colum".split())
DIAGRAMMI = ("mermaid", "dot", "graphviz", "plantuml", "puml", "tikz")
FENCE = re.compile(r"^\s*(`{3,})(\S*)")
SEZ_LIBRO = re.compile(r"^##+\s+Verifiche e domande al professore\s*$", re.I | re.M)

errs, avvisi = [], []


def err(m): errs.append(m)
def avv(m): avvisi.append(m)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def frontmatter(text):
    m = re.match(r"\A---\n(.*?\n)---\n", text, re.S)
    return m[1].strip() if m else None


def fuori_codice(text):
    """Righe (n, testo) fuori dai blocchi recintati; ritorna anche i blocchi (n, lingua)."""
    righe, blocchi, fence = [], [], None
    for n, r in enumerate(text.split("\n"), 1):
        core = re.sub(r"^\s*(>\s?)+", "", r)
        m = FENCE.match(core)
        if fence:
            if core.strip().startswith(fence):
                fence = None
            continue
        if m:
            fence = m[1]
            blocchi.append((n, m[2]))
            continue
        righe.append((n, r))
    if fence:
        err("blocco di codice non chiuso")
    return righe, blocchi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nota")
    ap.add_argument("--immagini", required=True)
    ap.add_argument("--sezioni")
    ap.add_argument("--fonti", nargs="*", default=[])
    ap.add_argument("--libro-contraddice", action="store_true")
    ap.add_argument("--json", action="store_true", help="stampa un unico oggetto JSON invece del testo")
    ap.add_argument("--modalita", choices=["studio", "fedele"], default="studio",
                    help="studio: controlla domande/risposte (avvisi di stile); fedele: nessun controllo sugli aiuti allo studio")
    ap.add_argument("--densita", action="store_true", help="aggiunge una tabella INFORMATIVA per sezione (mai errori)")
    a = ap.parse_args()

    nota = Path(a.nota)
    text = nota.read_text(encoding="utf-8").replace("\r\n", "\n")
    righe, blocchi = fuori_codice(text)
    corpo = "\n".join(r for _, r in righe)

    # nome file
    if not re.fullmatch(r"lezione-\d{2}-[a-z0-9]+(-[a-z0-9]+)*(-v2)?\.md", nota.name):
        err(f"nome file non conforme a lezione-NN-<tema>.md: {nota.name}")

    # titoli
    h1 = [r for _, r in righe if re.match(r"# \S", r)]
    senza_fm = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).lstrip()
    if len(h1) != 1 or not re.match(r"# Lezione \d{2} \S", senza_fm):
        err(f"serve un solo '# Lezione NN Titolo' come prima riga (H1 trovati: {len(h1)})")
    if any(re.match(r"#{5,}\s", r) for _, r in righe):
        err("titolo oltre ####")

    # note a pie' di pagina
    rif = set(re.findall(r"\[\^([^\]\s]+)\]", corpo))
    defs = set(re.findall(r"^\[\^([^\]\s]+)\]:", corpo, re.M))
    if not defs:
        err("nessuna nota a pie' di pagina (richiesta almeno 1 per termine tecnico)")
    for k in sorted(rif - defs): err(f"nota [^{k}] richiamata ma non definita")
    for k in sorted(defs - rif): err(f"nota [^{k}] definita ma mai richiamata")

    # immagini
    img_dir = Path(a.immagini)
    usate = []
    for n, r in righe:
        for m in re.finditer(r"!\[\[([^\]|]+)(?:\|[^\]]*)?\]\]|!\[[^\]]*\]\(([^)\s]+)[^)]*\)", r):
            usate.append((n, (m[1] or m[2]).strip(), m[0]))
    for n, nome, raw in usate:
        if not re.fullmatch(r"lezione-\d{2}_\d+\.png", nome):
            err(f"riga {n}: immagine '{nome}' non rispetta lezione-NN_N.png")
        elif not (img_dir / nome).is_file() or (img_dir / nome).stat().st_size == 0:
            err(f"riga {n}: file immagine mancante o vuoto in {img_dir}: {nome}")
        w = re.search(r"\|(\d+)\]\]|\|(\d+)\]\(", raw)
        if w and int(w[1] or w[2]) > 450:
            avv(f"riga {n}: larghezza immagine oltre 450")
    nomi = {u[1] for u in usate}
    if img_dir.is_dir():
        for f in sorted(img_dir.glob("lezione-*_*.png")):
            if f.name not in nomi and f.name.startswith("lezione-" + nota.name.split("-")[1] + "_"):
                avv(f"immagine salvata ma non usata: {f.name}")

    # diagrammi
    if not any(l.lower() in DIAGRAMMI for _, l in blocchi):
        avv("nessun diagramma mermaid/dot/plantuml/tikz: ok solo se il contenuto non e' procedurale/relazionale")
    for n, l in blocchi:
        if not l:
            err(f"riga {n}: blocco di codice senza linguaggio")
    if re.search(r"<br\s*/?>", text):
        err("tag <br> presente (HTML grezzo non ammesso)")

    # callout
    righe_all = text.split("\n")
    for n, r in enumerate(righe_all, 1):
        m = re.match(r"^>\s*\[!([^\]\s+-]+)\]([+-]?)", r)
        if m:
            if m[1].lower() not in CALLOUT_OK: err(f"riga {n}: tag callout '{m[1]}' non nella guida o2l")
            if m[2]: err(f"riga {n}: callout pieghevole non ammesso")
            if n > 1 and righe_all[n - 2].strip() and not righe_all[n - 2].startswith(">"):
                err(f"riga {n}: manca riga vuota prima del callout")
    for n in range(1, len(righe_all)):  # riga non vuota subito dopo un callout, senza '>'
        if righe_all[n - 1].startswith(">") and righe_all[n].strip() and not righe_all[n].startswith(">"):
            in_call = any(re.match(r"^>\s*\[!", x) for x in righe_all[max(0, n - 40):n])
            if in_call:
                err(f"riga {n + 1}: testo attaccato a un callout senza riga vuota")

    # riferimenti incrociati
    for pre, lab in (("fig", r"\{#fig:([\w-]+)\}"), ("tab", r"\{#tab:([\w-]+)\}"), ("eq", r"\\label\{eq:([\w-]+)\}")):
        defs_x = set(re.findall(lab, text))
        for k in sorted(set(re.findall(rf"@{pre}:([\w-]+)", corpo)) - defs_x):
            err(f"richiamo @{pre}:{k} senza etichetta")

    # frontmatter e tag dalle fonti
    fm_note = frontmatter(text)
    fm_fonti = set()
    tag_fonti = set()
    for f in a.fonti:
        p = Path(f)
        if p.suffix.lower() in (".md", ".txt"):
            t = p.read_text(encoding="utf-8", errors="ignore")
            fm = frontmatter(t)
            if fm: fm_fonti.add(fm)
            tag_fonti |= set(re.findall(r"(?<![\w&])#([A-Za-z][\w/-]*)", t))
            tag_fonti |= set(re.findall(r"^\s*-\s*([\w/-]+)\s*$", fm or "", re.M))
    if fm_note is not None and fm_note not in fm_fonti:
        err("frontmatter presente nella nota ma non identico a uno delle fonti")
    tag_nota = set(re.findall(r"(?<![\w&\[{])#([A-Za-z][\w/-]*)(?!:)", corpo))
    extra = {t for t in tag_nota if t not in tag_fonti}
    if extra:
        err(f"tag non presenti nelle fonti: {sorted(extra)}")
    if not a.fonti:
        avv("nessuna --fonti: controllo frontmatter/tag non eseguito")

    # HTML grezzo (fuori dai backtick): <details> e simili non sono ammessi in o2l
    senza_inline = re.sub(r"`[^`\n]*`", "", corpo)
    for tag in sorted(set(re.findall(r"<(details|summary|div|span|b|i|u|font|center)\b", senza_inline, re.I))):
        err(f"HTML grezzo non ammesso: <{tag}>")

    # aiuti allo studio: domande di recupero e risposte
    sez_risp = re.search(r"^## Risposte alle domande\s*$", text, re.M)
    domande = [int(m[1]) for m in re.finditer(r"^>\s*\[!esercizio\]\s+Domanda\s+(\d+)\s*$", text, re.M)]
    risposte = []
    if sez_risp:
        resto = text[sez_risp.end():]
        fine = re.search(r"^## ", resto, re.M)
        blocco_r = resto[: fine.start()] if fine else resto
        risposte = [int(m[1]) for m in re.finditer(r"^- \*\*Domanda\s+(\d+)\*\*:\s*\S", blocco_r, re.M)]
    if len(set(domande)) != len(domande):
        err("numeri di domanda duplicati")
    for k in sorted(set(domande) - set(risposte)):
        err(f"Domanda {k} senza risposta nella sezione «Risposte alle domande»")
    for k in sorted(set(risposte) - set(domande)):
        err(f"risposta alla Domanda {k} senza la domanda")
    if sez_risp and not domande:
        err("sezione «Risposte alle domande» presente senza domande")
    if a.modalita == "fedele" and (domande or sez_risp):
        err("modalità fedele: la nota contiene domande o risposte")
    if a.modalita == "studio":
        if not domande:
            avv("modalità studio: nessuna domanda di recupero")
        # domande per sezione ##
        parti = re.split(r"(?m)^(?=## )", text)
        for p in parti:
            m = re.match(r"## (.+)", p)
            if not m or m[1].startswith(("Risposte alle domande", "Verifiche e domande")):
                continue
            nd = len(re.findall(r"^>\s*\[!esercizio\]\s+Domanda\s+\d+\s*$", p, re.M))
            if len(p) >= 600 and not 3 <= nd <= 6:
                avv(f"sezione «{m[1].strip()}»: {nd} domande di recupero (consigliate 3-6)")

    # sezione libro
    ha_sez = bool(SEZ_LIBRO.search(text))
    if a.libro_contraddice and not ha_sez:
        err("il libro contraddice le fonti ma manca la sezione «Verifiche e domande al professore»")
    if not a.libro_contraddice and ha_sez:
        err("sezione «Verifiche e domande al professore» presente senza contrasti dichiarati")

    # copertura (lessicale: radici di 6 lettere; non prova la correttezza semantica)
    if a.sezioni:
        titoli = norm(" ".join(r for _, r in righe if re.match(r"#{2,4} ", r)))
        solo_note = re.sub(r"(?ms)^## Risposte alle domande\s*$.*?(?=^## |\Z)", "", text)
        solo_note = re.sub(r"(?m)^>[ \t]*\[!(?:esercizio|tip)\][ \t]+(?:Domanda[ \t]+\d+|Prima di leggere|Spiegati il perché)[ \t]*$(?:\n>[^\n]*)*", "", solo_note)
        tn = norm(solo_note)
        mancanti, solo_corpo = [], []
        for riga in Path(a.sezioni).read_text(encoding="utf-8").splitlines():
            riga = riga.strip().lstrip("#- ").strip()
            tok = [w for w in norm(riga).split() if len(w) > 3]
            if not tok:
                continue
            quota = lambda s: sum(w[:6] in s for w in tok) / len(tok)
            if quota(tn) < 0.6:
                mancanti.append(riga)
            elif quota(titoli) < 0.6:
                solo_corpo.append(riga)
        for m in mancanti:
            err(f"argomento delle fonti non trovato nella nota: «{m}»")
        for m in solo_corpo:
            avv(f"argomento presente solo nel corpo, non in un titolo (controlla a mano): «{m}»")
        if not a.json:
            print(f"copertura: {len(mancanti)} mancanti, {len(solo_corpo)} solo nel corpo, su sezioni.txt")
    else:
        avv("nessun --sezioni: copertura non verificata")

    riep = {"note_piede": len(defs), "immagini": len(nomi), "domande": len(domande),
            "diagrammi": sum(1 for _, l in blocchi if l.lower() in DIAGRAMMI)}
    dens = []
    if a.densita:
        for p in re.split(r"(?m)^(?=## )", text):
            m = re.match(r"## (.+)", p)
            if not m:
                continue
            c = len(p)
            dens.append({"sezione": m[1].strip(), "caratteri": c,
                         "callout": len(re.findall(r"^>\s*\[!", p, re.M)),
                         "note": len(re.findall(r"\[\^[^\]\s]+\]", p)),
                         "diagrammi": len(re.findall(r"^```(?:%s)\b" % "|".join(DIAGRAMMI), p, re.M | re.I)),
                         "formule": len(re.findall(r"\$\$", p)) // 2,
                         "domande": len(re.findall(r"^>\s*\[!esercizio\]\s+Domanda\s+\d+", p, re.M))})
    if a.json:
        import json
        out = {"ok": not errs, "errori": errs, "avvisi": avvisi, "riepilogo": riep}
        if a.densita:
            out["densita"] = dens
        print(json.dumps(out, ensure_ascii=False))
        return 1 if errs else 0
    if a.densita:
        print("DENSITA (informativa, nessun valore è un obiettivo): sezione | caratteri | callout | note | diagrammi | formule | domande")
        for d in dens:
            print(f"  {d['sezione'][:40]} | {d['caratteri']} | {d['callout']} | {d['note']} | {d['diagrammi']} | {d['formule']} | {d['domande']}")
    for v in avvisi: print("AVVISO:", v)
    for e in errs: print("ERR:", e)
    print("RIEPILOGO: " + " ".join(f"{k}={v}" for k, v in riep.items()))
    print("OK" if not errs else f"FALLITO: {len(errs)} errori")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
