#!/usr/bin/env python3
"""Bygger penningtvättslagen, AMLA:s och EBA:s dokument och registret från trackern.

Kör efter bygg.py: python3 verktyg/bygg_ovrigt.py
"""
import json
import re
import subprocess
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
KALLA = ROT / "kalla"
UT = ROT / "aml-jurist" / "references"
TRACKER_URL = "https://www.amla.europa.eu/policy/single-rulebook-tracker_en"
LAST_UPDATE = "9 december 2026"


def skriv(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.rstrip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- Penningtvättslagen
def ptl():
    txt = (KALLA / "ptl" / "sfs-2017-630.txt").read_text(encoding="utf-8")
    stycken = [re.sub(r"\s*\n\s*", " ", p).strip() for p in re.split(r"\n\s*\n", txt)]
    stycken = [p for p in stycken if p]
    i = next(k for k, p in enumerate(stycken) if re.match(r"^1 kap\. ", p))
    huvud = stycken[:i]
    kap, aktuell = [], None
    overgang = None
    for p in stycken[i:]:
        if overgang is None and (p == "Övergångsbestämmelser" or re.fullmatch(r"\d{4}:\d+", p)):
            overgang = []
        if overgang is not None:
            overgang.append(p)
            continue
        m = re.fullmatch(r"(\d+ (?:a )?kap\.) ([^§]+)", p)
        if m and len(p) < 120:
            aktuell = [p, []]
            kap.append(aktuell)
            continue
        aktuell[1].append(p)
    ut = UT / "ptl"
    index = []
    rubrik = "Lag (2017:630) om åtgärder mot penningtvätt och finansiering av terrorism"
    meta = " · ".join(re.sub(r"\s+", " ", h) for h in huvud[1:] if h)
    for n, (titel, delar) in enumerate(kap, 1):
        rader = [f"# {titel}", f"*{rubrik}*"]
        def paragraf(p):
            return re.match(r"^\d+ (?:[a-z] )?§", p) is not None

        def kandidat(p):
            return (len(p) < 90 and re.match(r"^[A-ZÅÄÖ]", p) is not None
                    and not re.search(r"[.,;:]$", p) and "§" not in p)

        for k, p in enumerate(delar):
            nasta = delar[k + 1] if k + 1 < len(delar) else ""
            if kandidat(p) and (paragraf(nasta) or (kandidat(nasta) and k + 2 < len(delar) and paragraf(delar[k + 2]))):
                rader.append(f"### {p}")
            else:
                rader.append(p)
        nr = re.match(r"(\d+)(?: (a))? kap", titel)
        fil = f"kap-{int(nr.group(1)):02d}{nr.group(2) or ''}.md"
        skriv(ut / fil, "\n\n".join(rader))
        index.append(f"- [{titel}](ptl/{fil})")
    if overgang:
        skriv(ut / "overgangsbestammelser.md",
              "# Övergångsbestämmelser\n\n*" + rubrik + "*\n\n" + "\n\n".join(p for p in overgang if p != "Övergångsbestämmelser"))
        index.append("- [Övergångsbestämmelser](ptl/overgangsbestammelser.md)")
    return rubrik, meta, index, txt


# ---------------------------------------------------------------- PDF-dokument
AMLA_DOK = {
    "Final Report - Guidelines under 10(4) AMLR.pdf": ("amla-gl-10-4-amlr-verksamhetsomfattande-riskbedomning", "Riktlinjer – verksamhetsomfattande riskbedömning (AMLR 10.4), slutrapport", "Slutlig"),
    "Explainer - GLs on business-wide risk assessment.pdf": ("amla-gl-10-4-amlr-forklaring", "Förklaring till riktlinjerna om verksamhetsomfattande riskbedömning", "Stödmaterial"),
    "Final Report - Guidelines under 26(5) AMLR.pdf": ("amla-gl-26-5-amlr-lopande-overvakning", "Riktlinjer – löpande övervakning av affärsförbindelser (AMLR 26.5), slutrapport", "Slutlig"),
    "Factsheet - GLs on ongoing monitoring.pdf": ("amla-gl-26-5-amlr-faktablad", "Faktablad om riktlinjerna om löpande övervakning", "Stödmaterial"),
    "Explainer - GLs on ongoing monitoring.pdf": ("amla-gl-26-5-amlr-forklaring", "Förklaring till riktlinjerna om löpande övervakning", "Stödmaterial"),
    "Final Report - draft RTS 16(4) and 17(3) AMLR.pdf": ("amla-rts-16-4-17-3-amlr-koncerner", "Utkast till RTS – koncernkrav och tredjeländer (AMLR 16.4, 17.3), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - draft RTS 28(1) AMLR.pdf": ("amla-rts-28-1-amlr-kundkannedom", "Utkast till RTS – kundkännedom (AMLR 28.1), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - draft RTS under Article 19(9) AMLR.pdf": ("amla-rts-19-9-amlr-transaktioner-troskelvarden", "Utkast till RTS – affärsförbindelser, enstaka och sammanlänkade transaktioner, lägre tröskelvärden (AMLR 19.9), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "1.1_20251216_FINAL REPORT RTS 40(2) AMLD financial only_Final.pdf": ("amla-rts-40-2-amld-riskprofil-finansiell-sektor", "Utkast till RTS – riskprofil för ansvariga enheter, finansiell sektor (AMLD 40.2), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - RTS under Article 53(10) AMLD.pdf": ("amla-rts-53-10-amld-sanktioner", "Utkast till RTS – sanktionsavgifter, administrativa åtgärder och viten (AMLD 53.10), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - RTS under Article 46(4) AMLD.pdf": ("amla-rts-46-4-amld-hem-vardland", "Utkast till RTS – samarbete mellan hem- och värdlandets tillsyn (AMLD 46.4), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - ITS under Article 81(1) AMLR.pdf": ("amla-its-81-1-amlr-fiu-eppo", "Utkast till ITS – informationsutbyte FIU–Eppo (AMLR 81.1), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - ITS under Article 41(2) AMLAR.pdf": ("amla-its-41-2-amlar-amla-eppo", "Utkast till ITS – informationsutbyte AMLA–Eppo (AMLAR 41.2), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - ITS under Art 31(2) AMLD.pdf": ("amla-its-31-2-amld-fiu-fiu", "Utkast till ITS – informationsutbyte mellan FIU:er (AMLD 31.2), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - draft RTS under 31(3) AMLD.pdf": ("amla-rts-31-3-amld-str-annan-medlemsstat", "Utkast till RTS – urvalskriterier för rapporter som rör en annan medlemsstat (AMLD 31.3), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final Report - draft ITS 69(3) AMLR.pdf": ("amla-its-69-3-amlr-rapporter-misstankta-transaktioner", "Utkast till ITS – rapporter om misstänkta transaktioner (AMLR 69.3), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Annexes to Draft ITS Art 69(3) AMLR.pdf": ("amla-its-69-3-amlr-bilagor", "Bilagor till utkastet till ITS om rapporter om misstänkta transaktioner (AMLR 69.3)", "Inlämnad till kommissionen, ej antagen"),
    "Interpretative note - ITS 69 (3) AMLR.pdf": ("amla-its-69-3-amlr-tolkningsnot", "Tolkningsnot till ITS om rapporter om misstänkta transaktioner (AMLR 69.3)", "Stödmaterial"),
    "2.1_20251216_Final report - RTS under art. 12(7) AMLAR.pdf": ("amla-rts-12-7-amlar-urval-direkt-tillsyn", "Utkast till RTS – riskbedömning för urval till direkt tillsyn (AMLAR 12.7), slutrapport", "Inlämnad till kommissionen, ej antagen"),
    "Final report - ITS under Article 15(3) AMLAR.pdf": ("amla-its-15-3-amlar-samarbete-direkt-tillsyn", "Utkast till ITS – samarbete inom tillsynssystemet vid direkt tillsyn (AMLAR 15.3), slutrapport", "Inlämnad till kommissionen, ej antagen"),
}
EBA_DOK = {
    "eba-risk-factors-2021-02-konsoliderad": ("EBA/GL/2021/02 – riktlinjer om riskfaktorer och kundkännedom (konsoliderad med EBA/GL/2023/03)", "Gäller (artikel 54.5 AMLAR)"),
    "eba-risk-factors-andring-2024-01": ("EBA/GL/2024/01 – ändring av riktlinjerna om riskfaktorer (kryptotillgångar)", "Gäller (artikel 54.5 AMLAR)"),
    "eba-remote-onboarding-2022-15": ("EBA/GL/2022/15 – riktlinjer om kundkännedom på distans", "Gäller (artikel 54.5 AMLAR)"),
    "eba-restrictive-measures-2024-14-15": ("EBA/GL/2024/14 och 2024/15 – riktlinjer om interna rutiner för restriktiva åtgärder", "Gäller (artikel 54.5 AMLAR)"),
    "eba-travel-rule-2024-11": ("EBA/GL/2024/11 – riktlinjer om informationskrav vid överföringar (Travel Rule)", "Gäller (artikel 54.5 AMLAR)"),
    "eba-compliance-officer-2022-05": ("EBA/GL/2022/05 – riktlinjer om funktionen för regelefterlevnad och AML-ansvarig", "Gäller (artikel 54.5 AMLAR)"),
    "eba-de-risking-2023-04": ("EBA/GL/2023/04 – riktlinjer om riskhantering och tillgång till finansiella tjänster (de-risking)", "Gäller (artikel 54.5 AMLAR)"),
    "eba-rbs-2021-16-konsoliderad": ("EBA/GL/2021/16 – riktlinjer om riskbaserad tillsyn (konsoliderad med EBA/GL/2023/07 och rättelse)", "Gäller (artikel 54.5 AMLAR)"),
    "jc-cooperation-2019-81": ("JC/GL/2019/81 – gemensamma riktlinjer om samarbete och informationsutbyte mellan tillsynsmyndigheter", "Gäller (artikel 54.5 AMLAR)"),
}


def pdftext(pdf):
    r = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True, text=True, check=True)
    t = r.stdout.replace("\f", "\n")
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def dokument(lankar, eba_urls):
    ut = UT / "dokument"
    rader = {}
    for fil, (slug, titel, status) in AMLA_DOK.items():
        pdf = KALLA / "dokument" / fil
        url = lankar.get(fil, TRACKER_URL)
        skriv(ut / f"{slug}.md", f"# {titel}\n\n- **Utfärdare:** AMLA\n- **Status:** {status}\n- **Källa:** {url}\n- **Hämtad:** 18 december 2026\n- **Språk:** engelska (originalet)\n\nTexten är automatiskt utdragen ur PDF-filen. Tabeller och sidhuvuden kan vara förskjutna. Kontrollera mot källan innan du citerar.\n\n---\n\n{pdftext(pdf)}")
        rader[fil] = f"dokument/{slug}.md"
    for slug, (titel, status) in EBA_DOK.items():
        for sprak, namn in (("en", "engelska"), ("sv", "svenska")):
            pdf = KALLA / "dokument" / f"{slug}-{sprak}.pdf"
            if not pdf.exists():
                continue
            url = eba_urls[f"{slug}-{sprak}.pdf"]
            skriv(ut / f"{slug}-{sprak}.md", f"# {titel}\n\n- **Utfärdare:** EBA\n- **Status:** {status}\n- **Källa:** {url}\n- **Hämtad:** 18 december 2026\n- **Språk:** {namn}{' (EBA:s översättning, bara själva riktlinjerna)' if sprak == 'sv' else ''}\n\nTexten är automatiskt utdragen ur PDF-filen. Tabeller och sidhuvuden kan vara förskjutna. Kontrollera mot källan innan du citerar.\n\n---\n\n{pdftext(pdf)}")
            rader[f"{slug}-{sprak}"] = f"dokument/{slug}-{sprak}.md"
    return rader


# ---------------------------------------------------------------- Registret
STATUS_SV = {
    "Consultation open": "Remiss pågår",
    "Consultation closed": "Remissen avslutad",
    "Finalised and published": "Slutlig och publicerad",
    "Submitted to the European Commission": "Inlämnad till kommissionen",
    "Final report published": "Slutrapport publicerad",
    "In planning": "Planeras",
    "TBA": "Ej fastställt",
}
AVSNITT = [
    "Krav på ansvariga enheter (Private Sector Standards)",
    "Tillsyn (Supervisory Convergence)",
    "Samarbete mellan finansunderrättelseenheter (FIU Cooperation)",
    "Direkt tillsyn (Direct Supervision)",
    "Risk",
    "Övrigt (Others)",
]
TYP = {"GL": "Riktlinjer", "RTS": "RTS", "ITS": "ITS", "OP": "Yttrande", "REC": "Rekommendation"}


def register(tracker, lokala):
    def lank(a, h):
        import urllib.parse
        fil = urllib.parse.unquote(h.split("filename=")[-1]) if "filename=" in h else None
        lok = f" ([lokal text]({lokala[fil]}))" if fil in lokala else ""
        return f"[{a}]({h}){lok}"

    s = [
        "# AMLA:s single rulebook-tracker – register",
        f"Hämtat från [AMLA:s tracker]({TRACKER_URL}), senast uppdaterad av AMLA den {LAST_UPDATE}. "
        "Enligt AMLA är trackern bara information: datum och status är preliminära, och bara rättsakterna och de publicerade instrumenten är auktoritativa.",
        "**Hur instrumenten blir bindande:** RTS och ITS lämnas av AMLA som utkast till kommissionen och blir bindande först när kommissionen antagit dem och de publicerats i EUT. "
        "Riktlinjer och rekommendationer ger AMLA ut direkt. Tillsynsmyndigheter och finansunderrättelseenheter ska enligt AMLA tala om ifall de följer dem eller förklara varför inte.",
        "Kolumnen *Klart / läge* visar antingen när AMLA räknar med att vara klar eller hur långt instrumentet har kommit. "
        "Rättslig grund: AMLR = förordning (EU) 2024/1624, AMLD = direktiv (EU) 2024/1640, AMLAR = förordning (EU) 2024/1620.",
    ]
    for i, t in enumerate(tracker[:6]):
        s.append(f"## {AVSNITT[i]}")
        tab = ["| Typ | Rättslig grund | Instrument | Klart / läge | Status | Dokument |", "|---|---|---|---|---|---|"]
        for r in t["rader"][1:]:
            c = [x[0] for x in r]
            lankar = [lank(a, h) for x in r for a, h in x[1]]
            status = c[4]
            for x in r[4][1]:
                if x[0] not in STATUS_SV:
                    status = status.replace(x[0], "")
            for en, sv in STATUS_SV.items():
                status = status.replace(en, sv)
            klart = STATUS_SV.get(c[3], c[3])
            tab.append(f"| {TYP.get(c[0], c[0])} | {c[1]} | {c[2]} | {klart} | {status.strip()} | {'<br>'.join(lankar)} |")
        s.append("\n".join(tab))
    skriv(UT / "register" / "amla-tracker.md", "\n\n".join(s))

    # EBA / EC
    e = tracker[6]["rader"][1:]
    s = [
        "# EBA:s och kommissionens instrument som fortfarande gäller",
        f"Enligt AMLA:s tracker (uppdaterad {LAST_UPDATE}) fortsätter vissa EBA-riktlinjer att gälla tills AMLA:s nya instrument på samma område träder i kraft (artikel 54.5 AMLAR). "
        "Listan tar också upp de tekniska standarder som fortfarande gäller. AMLD V = direktiv (EU) 2015/849, TFR = förordning (EU) 2023/1113, EBA-förordningen = förordning (EU) nr 1093/2010.",
    ]
    tab = ["| Typ | Rättslig grund | Instrument | Länkar |", "|---|---|---|---|"]
    for r in e:
        c = [x[0] for x in r]
        lank_ = "<br>".join(f"[{a}]({h})" for x in r for a, h in x[1])
        if len(c) == 4:
            tab.append(f"| {TYP.get(c[0], c[0])} | {c[1]} | {c[2]} | {lank_ or c[3]} |")
        else:
            tab.append(f"| ↳ | | {c[0]} | {lank_ or c[1]} |")
    s.append("\n".join(tab))
    s.append("## Text i skillen\n\n"
             "- Delegerad förordning (EU) 2019/758: `delegerade/2019-758/`\n"
             "- Delegerad förordning (EU) 2018/1108: `delegerade/2018-1108/` (en ändring är antagen av EBA men inte publicerad i EUT)\n"
             "- Delegerad förordning (EU) 2024/595: `delegerade/2024-595/`\n"
             + "\n".join(f"- {t}: " + ", ".join(f"[{sp}]({lokala[f'{slug}-{sp}']})" for sp in ("sv", "en") if f"{slug}-{sp}" in lokala)
                         for slug, (t, _) in EBA_DOK.items()))
    skriv(UT / "register" / "eba-och-kommissionen.md", "\n\n".join(s).replace("](dokument/", "](../dokument/"))
    # registret ligger i en undermapp
    p = UT / "register" / "amla-tracker.md"
    p.write_text(p.read_text().replace("](dokument/", "](../dokument/"))


def main():
    rubrik, meta, idx, _ = ptl()
    lankar = {}
    for _, _, a, h in json.loads((KALLA / "tracker-lankar.json").read_text()):
        if "filename=" in h:
            import urllib.parse
            lankar[urllib.parse.unquote(h.split("filename=")[-1])] = h
    eba_urls = dict(l.split("\t") for l in (KALLA / "eba-lankar.tsv").read_text().splitlines())
    lokala = dokument(lankar, eba_urls)
    register(json.loads((KALLA / "tracker.json").read_text()), lokala)
    p = UT / "innehall.md"
    s = p.read_text()
    s += f"\n\n## {rubrik}\n\n*{meta}*\n\n" + "\n".join(idx) + "\n"
    s += ("\n## AMLA:s och EBA:s instrument\n\n- [Register över AMLA:s instrument (trackern)](register/amla-tracker.md)\n"
          "- [EBA:s och kommissionens instrument som fortfarande gäller](register/eba-och-kommissionen.md)\n"
          "- Publicerade dokument som text: `dokument/`\n")
    p.write_text(s)


if __name__ == "__main__":
    main()
