#!/usr/bin/env python3
"""Kontrollerar att all text i källorna finns med i Markdown-filerna. Kör efter bygg.py."""
import re
import sys
from pathlib import Path
from lxml import etree

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / "verktyg"))
import bygg  # noqa: E402

def norm(s):
    return re.sub(r"[\W_]+", "", s)

fel = 0
for mapp, namn, ka, ks in bygg.AKTER:
    for sprak in ("sv", "en"):
        ut = bygg.UT / mapp / sprak
        korpus = norm(re.sub(r"\[\^\d+\]", "", "".join(p.read_text() for p in sorted(ut.rglob("*.md")))))
        ersatt = bygg.RATTELSE_AMLR_SV if (mapp == "amlr" and sprak == "sv") else None
        akt, bilagor = bygg.last(ka, sprak, ersatt)
        delar = [akt.find(".//ENACTING.TERMS")] + bilagor
        skal = bygg.last(ks, sprak)[0] if ks != ka else akt
        delar += list(skal.iter("CONSID"))
        n = saknas = 0
        for d in delar:
            for e in d.iter("TXT", "ALINEA", "P", "CELL", "TI.ART", "STI.ART"):
                if any(c.tag in bygg.BLOCK for c in e if isinstance(c.tag, str)):
                    continue
                k = etree.fromstring(etree.tostring(e, with_tail=False))
                for q in list(k.iter("NOTE")):
                    p, par = q.getprevious(), q.getparent()
                    if p is not None:
                        p.tail = (p.tail or "") + (q.tail or "")
                    else:
                        par.text = (par.text or "") + (q.tail or "")
                    par.remove(q)
                t = norm("".join(k.itertext()))
                if not t:
                    continue
                n += 1
                if t not in korpus:
                    saknas += 1
                    if saknas <= 3:
                        print("  saknas:", mapp, sprak, "".join(k.itertext())[:100])
        art = len(list(akt.find(".//ENACTING.TERMS").iter("ARTICLE")))
        print(f"{mapp} {sprak}: {art} artiklar, {n} textblock kontrollerade, {saknas} saknas")
        fel += saknas
sys.exit(1 if fel else 0)
