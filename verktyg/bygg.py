#!/usr/bin/env python3
"""Bygger skillens lagtextfiler (Markdown) från EU:s Formex-XML i kalla/.

Kör: python3 verktyg/bygg.py
"""
import re
import shutil
from pathlib import Path
from lxml import etree

ROT = Path(__file__).resolve().parent.parent
KALLA = ROT / "kalla"
UT = ROT / "aml-jurist" / "references"

# Rättelse, EUT L 2025/90257, 20.3.2025 (svenska). Samma lydelse finns i EU:s konsoliderade text.
RATTELSE_AMLR_SV = (
    "på förteckning avseende med riktade ekonomiska sanktioner",
    "på förteckning med avseende på riktade ekonomiska sanktioner",
)

AKTER = [
    # (mapp, kortnamn, källa för artiklar och bilagor, källa för skäl)
    ("amlr", "AMLR – förordning (EU) 2024/1624", "32024R1624", "32024R1624"),
    ("amld6", "AMLD6 – direktiv (EU) 2024/1640", "32024L1640", "32024L1640"),
    ("amlar", "AMLA-förordningen – förordning (EU) 2024/1620", "02024R1620-20251110", "32024R1620"),
    ("tfr", "TFR – förordning (EU) 2023/1113", "32023R1113", "32023R1113"),
    ("delegerade/2019-758", "Delegerad förordning (EU) 2019/758 (tredjeländer)", "32019R0758", "32019R0758"),
    ("delegerade/2018-1108", "Delegerad förordning (EU) 2018/1108 (central kontaktpunkt)", "32018R1108", "32018R1108"),
    ("delegerade/2024-595", "Delegerad förordning (EU) 2024/595 (EBA:s centrala databas)", "32024R0595", "32024R0595"),
]

BLOCK = {"P", "ALINEA", "LIST", "ITEM", "NP", "PARAG", "TBL", "QUOT.S", "DLIST",
         "DLIST.ITEM", "GR.SEQ", "CONTENTS", "CORPUS", "ROW", "GR.NOTES", "ARTICLE", "DIVISION"}
HOPPA = {"BIB.INSTANCE", "INFO.CONSLEG", "INFO.PROD", "FAM.COMP", "GR.MOD.ACT", "GR.CORRIG",
         "INCL.ELEMENT"}


class Noter:
    def __init__(self):
        self.lista = []

    def lagg(self, text):
        self.lista.append(text)
        return f"[^{len(self.lista)}]"

    def md(self):
        return "".join(f"\n[^{i}]: {n}\n" for i, n in enumerate(self.lista, 1))


def ren(s):
    return re.sub(r"\s+", " ", s).strip()


def inl(e, n, sprak):
    """Text i ett element som löptext (block plattas till)."""
    s = e.text or ""
    for b in e:
        if isinstance(b.tag, str) and b.tag not in HOPPA:
            if b.tag == "NOTE":
                s += n.lagg(ren(inl(b, Noter(), sprak)))
            elif b.tag == "HT" and b.get("TYPE") == "ITALIC":
                t = inl(b, n, sprak)
                s += f"*{t.strip()}*" + (" " if t.endswith(" ") else "") if t.strip() else t
            elif b.tag == "QUOT.START":
                s += "”" if sprak == "sv" else "‘"
            elif b.tag == "QUOT.END":
                s += "”" if sprak == "sv" else "’"
            elif b.tag in BLOCK:
                s += " " + inl(b, n, sprak) + " "
            else:
                s += inl(b, n, sprak)
        s += b.tail or ""
    return s


def tabell(t, n, sprak):
    ut = []
    ti = t.find("TITLE")
    if ti is not None:
        ut.append((0, f"**{ren(inl(ti, n, sprak))}**"))
    rader = []
    for rad in t.iter("ROW"):
        celler = [ren(inl(c, n, sprak)).replace("|", "\\|") for c in rad.findall("CELL")]
        rader.append("| " + " | ".join(celler) + " |")
    if rader:
        antal = rader[0].count(" | ") + 1
        rader.insert(1, "|" + "---|" * antal)
        ut.append((0, "\n".join(rader)))
    return ut


def block(e, n, sprak, niva=0):
    """Ett element -> lista av (nivå, text)."""
    tag = e.tag
    if tag == "TBL":
        return tabell(e, n, sprak)
    if tag == "LIST":
        ut = []
        for i in e:
            if isinstance(i.tag, str):
                ut += block(i, n, sprak, niva + 1)
        return ut
    if tag == "NP":
        huvud = ren(inl(e.find("NO.P"), n, sprak)) if e.find("NO.P") is not None else ""
        txt = e.find("TXT")
        if txt is not None:
            huvud = (huvud + " " + ren(inl(txt, n, sprak))).strip()
        ut = [(max(niva, 1), huvud)]
        for b in e:
            if isinstance(b.tag, str) and b.tag not in ("NO.P", "TXT"):
                ut += block(b, n, sprak, max(niva, 1))
        return ut
    if tag == "PARAG":
        nr = ren(inl(e.find("NO.PARAG"), n, sprak))
        ut = []
        for b in e:
            if isinstance(b.tag, str) and b.tag != "NO.PARAG":
                ut += block(b, n, sprak, niva)
        if ut:
            ut[0] = (ut[0][0], f"{nr} {ut[0][1]}")
        else:
            ut = [(niva, nr)]
        return ut
    if tag in ("ARTICLE", "DIVISION"):  # citerad artikel eller avdelning i en ändringsbestämmelse
        ut = []
        rub = [ren(inl(b, n, sprak)) for b in e if isinstance(b.tag, str) and b.tag in ("TI.ART", "STI.ART", "TITLE")]
        if rub:
            ut.append((niva, "**" + " – ".join(x for x in rub if x) + "**"))
        for b in e:
            if isinstance(b.tag, str) and b.tag not in ("TI.ART", "STI.ART", "TITLE"):
                ut += block(b, n, sprak, niva)
        return ut
    if tag == "DLIST":
        return [(niva + 1, ren(inl(i, n, sprak))) for i in e.findall("DLIST.ITEM")]
    if tag == "GR.SEQ":
        ut = []
        for b in e:
            if not isinstance(b.tag, str):
                continue
            if b.tag == "TITLE":
                ut.append((niva, f"**{ren(inl(b, n, sprak))}**"))
            else:
                ut += block(b, n, sprak, niva)
        return ut
    # Allmänt: blandat innehåll av löptext och block
    if not any(isinstance(b.tag, str) and b.tag in BLOCK for b in e):
        t = ren(inl(e, n, sprak))
        return [(niva, t)] if t else []
    ut, buf = [], e.text or ""

    def tom(buf):
        t = ren(buf)
        if t:
            ut.append((niva, t))

    for b in e:
        if isinstance(b.tag, str) and b.tag in BLOCK:
            tom(buf)
            buf = ""
            ut += block(b, n, sprak, niva)
        elif isinstance(b.tag, str) and b.tag not in HOPPA:
            tmp = etree.Element("X")
            tmp.append(etree.fromstring(etree.tostring(b, with_tail=False)))
            buf += inl(tmp, n, sprak)
        buf += b.tail or ""
    tom(buf)
    return ut


def md(bl):
    rader = []
    for niva, s in bl:
        if s.startswith("|"):
            rader.append(s)
        else:
            rader.append(("  " * (niva - 1) + "- " if niva else "") + s)
    return "\n\n".join(rader)


def rubrik(d, n, sprak):
    ti = d.find("TITLE/TI")
    sti = d.find("TITLE/STI")
    t = ren(inl(ti, n, sprak)) if ti is not None else ""
    if sti is not None:
        t += " – " + ren(inl(sti, n, sprak))
    return t.replace("*", "")


def artikel(a, n, sprak):
    delar = []
    for b in a:
        if isinstance(b.tag, str) and b.tag not in ("TI.ART", "STI.ART"):
            delar.append(md(block(b, n, sprak)))
    return "\n\n".join(d for d in delar if d)


def last(mapp, sprak, ersatt=None):
    """Huvudakten och bilagorna för en källmapp."""
    lg = "swe" if sprak == "sv" else "eng"
    filer = sorted((KALLA / f"{mapp}-{lg}").glob("*.xml"))
    akt, bilagor = None, []
    for f in filer:
        s = f.read_text(encoding="utf-8")
        if ersatt and ersatt[0] in s:
            assert s.count(ersatt[0]) == 1
            s = s.replace(*ersatt)
        r = etree.fromstring(s.encode())
        if r.tag in ("ACT", "CONS.ACT"):
            akt = r
            bilagor += r.findall(".//CONS.ANNEX")
        elif r.tag == "ANNEX":
            bilagor.append(r)
    if ersatt:
        assert ersatt[1] in etree.tostring(akt, encoding=str), "rättelsen hittades inte"
    return akt, bilagor


def skriv(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.rstrip() + "\n", encoding="utf-8")


def bygg(mapp, namn, kalla_art, kalla_skal, sprak, index):
    sv = sprak == "sv"
    ersatt = RATTELSE_AMLR_SV if (mapp == "amlr" and sv) else None
    akt, bilagor = last(kalla_art, sprak, ersatt)
    skal_akt, _ = last(kalla_skal, sprak) if kalla_skal != kalla_art else (akt, None)
    ut = UT / mapp / sprak

    # Ingress och skäl
    n = Noter()
    pre = skal_akt.find(".//PREAMBLE")
    titel = ren(inl(skal_akt.find(".//TITLE/TI"), Noter(), sprak))
    s = [f"# {namn} – {'ingress och skäl' if sv else 'preamble and recitals'}", titel]
    if pre.find("PREAMBLE.INIT") is not None:
        s.append(ren(inl(pre.find("PREAMBLE.INIT"), n, sprak)))
    s += [ren(inl(v, n, sprak)) for v in pre.iter("VISA")]
    gi = pre.find(".//GR.CONSID.INIT")
    if gi is not None:
        s.append(ren(inl(gi, n, sprak)))
    for c in pre.iter("CONSID"):
        np_ = c.find("NP")
        nr = ren(inl(np_.find("NO.P"), Noter(), sprak)).strip("()")
        s.append(f"## {'Skäl' if sv else 'Recital'} {nr}")
        s.append(ren(inl(np_.find("TXT"), n, sprak)))
        for b in list(np_) + list(c):
            if isinstance(b.tag, str) and b.tag not in ("NO.P", "TXT", "NP"):
                s.append(md(block(b, n, sprak)))
    if pre.find("PREAMBLE.FINAL") is not None:
        s.append(ren(inl(pre.find("PREAMBLE.FINAL"), n, sprak)))
    skriv(ut / ("skal.md" if sv else "recitals.md"), "\n\n".join(s) + "\n" + n.md())

    # Artiklar
    et = akt.find(".//ENACTING.TERMS")
    kap_nr = 0
    hela, nk = None, None

    def gang(d, djup, kapitel):
        nonlocal hela, nk, kap_nr
        for b in d:
            if not isinstance(b.tag, str):
                continue
            if b.tag == "DIVISION":
                r = rubrik(b, Noter(), sprak)
                if djup == 0:
                    if not sv and hela is not None:
                        skriv(ut / f"chapter-{kap_nr:02d}.md", "\n\n".join(hela) + "\n" + nk.md())
                    kap_nr += 1
                    hela, nk = [f"# {namn} – {r}"], Noter()
                    if sv:
                        index.append(f"\n### {r}\n")
                else:
                    if sv:
                        index.append(f"\n**{r}**\n")
                    hela.append("#" * (djup + 1) + " " + r)
                gang(b, djup + 1, kapitel + [r])
            elif b.tag == "ARTICLE":
                if hela is None:  # akt utan kapitel
                    kap_nr += 1
                    hela, nk = [f"# {namn}"], Noter()
                nr = b.get("IDENTIFIER").lstrip("0") or "0"
                ti = ren(inl(b.find("TI.ART"), Noter(), sprak))
                sti = b.find("STI.ART")
                r = ti + (" – " + ren(inl(sti, Noter(), sprak)) if sti is not None else "")
                if sv:
                    na = Noter()
                    kropp = artikel(b, na, sprak)
                    fil = f"artikel-{b.get('IDENTIFIER').zfill(3)}.md"
                    skriv(ut / "artiklar" / fil,
                          f"# {r}\n\n*{' › '.join([namn] + kapitel)}*\n\n{kropp}\n{na.md()}")
                    index.append(f"- [{r}]({mapp}/sv/artiklar/{fil})")
                else:
                    hela += [f"### {r}", artikel(b, nk, sprak)]

    gang(et, 0, [])
    if not sv and hela is not None:
        skriv(ut / f"chapter-{kap_nr:02d}.md", "\n\n".join(hela) + "\n" + nk.md())

    # Bilagor
    if bilagor:
        n = Noter()
        s = [f"# {namn} – {'bilagor' if sv else 'annexes'}"]
        for a in bilagor:
            s.append("## " + rubrik(a, n, sprak))
            inn = a.find("CONTENTS")
            s.append(md(block(inn, n, sprak)) if inn is not None else "")
        skriv(ut / ("bilagor.md" if sv else "annexes.md"), "\n\n".join(s) + "\n" + n.md())
        if sv:
            index.append(f"\n- [Bilagor]({mapp}/sv/bilagor.md)")


def main():
    for mapp, *_ in AKTER:
        shutil.rmtree(UT / mapp, ignore_errors=True)
    index = ["# Innehåll – EU:s regelverk mot penningtvätt", ""]
    for mapp, namn, ka, ks in AKTER:
        index.append(f"\n## {namn}\n\n- [Ingress och skäl]({mapp}/sv/skal.md)")
        for sprak in ("sv", "en"):
            bygg(mapp, namn, ka, ks, sprak, index if sprak == "sv" else [])
    skriv(UT / "innehall.md", "\n".join(index))


if __name__ == "__main__":
    main()
