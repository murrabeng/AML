# AML – EU:s regelverk mot penningtvätt

EU:s nya regelverk mot penningtvätt och finansiering av terrorism, svenska penningtvättslagen och AMLA:s single rulebook-tracker, samlat i en skill för Claude. Skillen tolkar reglerna och bedömer regelefterlevnad. Den svarar kort, anger artikel eller paragraf och visar vad som är lag, utkast och riktlinjer.

## Använda skillen

Filen [aml-jurist.skill](aml-jurist.skill) innehåller allt, även lagtexten. Den som får filen behöver inte ha tillgång till repot. Lägg till den bland dina skills i Claude och ställ sedan en fråga, till exempel:

- När måste vi göra kundkännedom vid en enstaka transaktion?
- Vad ändras för oss när AMLR börjar gälla 2027?
- Granska vår riskbedömning mot penningtvättslagen.
- Är AMLA:s RTS om kundkännedom bindande?

Svaren är inte juridisk rådgivning.

## Innehåll

| Plats | Innehåll |
|---|---|
| [aml-jurist/SKILL.md](aml-jurist/SKILL.md) | Skillens instruktioner |
| [aml-jurist/references/innehall.md](aml-jurist/references/innehall.md) | Innehållsförteckning med länk till varje artikel och kapitel |
| `references/amlr/` | AMLR, förordning (EU) 2024/1624: 90 artiklar, skäl och bilagor |
| `references/amld6/` | AMLD6, direktiv (EU) 2024/1640: 80 artiklar, skäl och bilaga |
| `references/amlar/` | AMLA-förordningen (EU) 2024/1620, konsoliderad 10 november 2025: 108 artiklar, skäl och bilagor |
| `references/tfr/` | TFR, förordning (EU) 2023/1113 om överföringar av medel och kryptotillgångar |
| `references/delegerade/` | Delegerade förordningarna (EU) 2019/758, 2018/1108 och 2024/595 |
| `references/ptl/` | Lag (2017:630) om åtgärder mot penningtvätt och finansiering av terrorism |
| `references/register/` | AMLA:s tracker och EBA:s och kommissionens instrument som fortfarande gäller |
| `references/dokument/` | AMLA:s publicerade slutrapporter och riktlinjer samt gällande EBA-riktlinjer, som text |
| [kalla/](kalla/) | Originalfilerna: EU:s XML, PDF-filer, riksdagens text och trackern |
| [verktyg/](verktyg/) | Skript som skapar textfilerna från `kalla/` och kontrollerar att ingen text fattas |

EU-rättsakterna finns på svenska och engelska. Lagtexten är kontrollerad mot källfilerna: varje stycke i originalet finns med.

## Källor och lydelse

Hämtat den 18 december 2026.

- **EU-rättsakterna:** EU:s publikationsbyrå (Formex-XML). Officiella rättelser som berör svenska eller engelska är inarbetade, det vill säga rättelsen av artikel 26.4 AMLR (EUT L 2025/90257, svenska). AMLA-förordningen är i lydelse efter ändringen genom förordning (EU) 2025/2088.
- **Penningtvättslagen:** riksdagen, ändrad till och med SFS 2026:1075.
- **AMLA:s tracker:** [amla.europa.eu](https://www.amla.europa.eu/policy/single-rulebook-tracker_en), senast uppdaterad av AMLA den 9 december 2026.
- **Dokument:** AMLA:s och EBA:s webbplatser. Texten är automatiskt utdragen ur PDF-filerna. Källan står överst i varje fil.

Kontrollera gällande lydelse på [EUR-Lex](https://eur-lex.europa.eu) och [riksdagen.se](https://www.riksdagen.se). Endast den text som offentliggjorts i *Europeiska unionens officiella tidning* och i Svensk författningssamling är rättsligt giltig.

Ingår inte: Finansinspektionens föreskrifter, sanktionsförordningar och sanktionslistor samt direktiv (EU) 2015/849.

## Uppdatera

```
python3 verktyg/bygg.py
python3 verktyg/bygg_ovrigt.py
python3 verktyg/kontrollera.py
```

Byt först ut källfilerna i `kalla/`. Kräver Python 3 med `lxml` och `pdftotext`.

## Upphovsrätt

EU-texterna: © Europeiska unionen. Vidareutnyttjande är tillåtet enligt kommissionens beslut 2011/833/EU. AMLA:s och EBA:s dokument återges med angiven källa. Svenska författningar är inte upphovsrättsligt skyddade (9 § upphovsrättslagen).
