[Deutsch](README.md) · **English**

# BIC Directory – Austria & neighbouring countries

*This is the English translation of the German [README](README.md). Both versions are kept in sync; if they differ, the German version applies.*

For a bank transfer you need the account number (IBAN) and often also the **BIC**. It is a kind of
“address” of the bank, e.g. `GIBAATWWXXX` for Erste Bank. Every bank also has a
**bank code** (Bankleitzahl, BLZ), which is contained in the IBAN:

- **Austria:** five digits, at positions 5 to 9 of the IBAN (`AT61 2011 1…` → `20111`)
- **Germany:** eight digits, at positions 5 to 12 of the IBAN (`DE89 1001 0010 …` → `10010010`)
- **Switzerland and Liechtenstein:** the IID (formerly BC number), five digits at positions 5 to 9 (`CH.. 0070 0…` → `00700`, Zürcher Kantonalbank)
- **Czech Republic and Slovakia:** four digits, at positions 5 to 8 (`CZ65 0800 …` → `0800`)
- **Hungary:** the eight-digit branch code (bank code, branch, check digit) at positions 5 to 12 (`HU.. 1173 8008 …` → `11738008`, OTP Bank Debrecen)
- **Slovenia:** five digits at positions 5 to 9 (`SI56 0100 0…` → `01000`)
- **Belgium:** the three-digit bank identification code at positions 5 to 7 (`BE.. 310 …` → `310`, ING Belgium)
- **Spain:** four digits at positions 5 to 8 (`ES.. 0049 …` → `0049`, Banco Santander)
- **France:** the five-digit code banque (CIB) at positions 5 to 9 (`FR76 30004 …` → `30004`, BNP Paribas)
- **Poland:** the eight-digit settlement number (numer rozliczeniowy) at positions 5 to 12
  (`PL.. 1050 1445 …` → `10501445`, ING Bank Śląski Kraków)
- **Lithuania:** five digits at positions 5 to 9 (`LT.. 7300 0…` → `73000`, Swedbank)
- **Latvia:** four letters at positions 5 to 8, identical to the first four characters of the BIC (`LV.. HABA …` → `HABA`, Swedbank)
- **Estonia:** two digits at positions 5 and 6 (`EE.. 22…` → `22`, Swedbank)
- **Netherlands:** four letters at positions 5 to 8, identical to the first four characters of the BIC (`NL.. INGB …` → `INGB`, ING);
  here **derived and incomplete**, see below
- **Croatia:** seven digits at positions 5 to 11 (`HR.. 2340 009…` → `2340009`, Privredna banka Zagreb)
- **Romania:** four letters at positions 5 to 8, identical to the first four characters of the BIC (`RO.. BTRL …` → `BTRL`, Banca Transilvania)
- **Cyprus:** three digits at positions 5 to 7 (`CY.. 002 …` → `002`, Bank of Cyprus)
- **Bulgaria:** four letters at positions 5 to 8 (= start of the BIC, `BG.. STSA 9300 …` → `STSA`, DSK Bank), followed by the
  branch code; **derived**
- **Malta:** four letters at positions 5 to 8 (= start of the BIC, `MT.. VALL …` → `VALL`, Bank of Valletta); **derived**
- **Greece:** three digits at positions 5 to 7 (`GR.. 011 …` → `011`, National Bank of Greece); **derived**
- **Portugal:** four digits at positions 5 to 8 (`PT50 0033 …` → `0033`, Millennium BCP); **derived**
- **Monaco:** five digits at positions 5 to 9, French system (`MC.. 17569 …` → `17569`, CMB Monaco)
- **San Marino:** the five-digit ABI code at positions 6 to 10 (`SM.. X 06067 …` → `06067`, Cassa di Risparmio)
- **Andorra:** four digits at positions 5 to 8, followed by the branch code (`AD.. 0007 0039 …` → `0007`, MoraBanc)
- **Vatican City:** three digits at positions 5 to 7 (`VA.. 001 …` → `001`, IOR)
- **Luxembourg:** three digits at positions 5 to 7 (`LU.. 001 …` → `001`, Spuerkeess)
- **Montenegro:** three digits at positions 5 to 7 (`ME.. 535 …` → `535`, Prva banka)
- **Moldova:** two characters at positions 5 to 6 (`MD.. AG …` → `AG`, MAIB)
- **Ukraine:** six digits at positions 5 to 10 (`UA.. 305299 …` → `305299`, PrivatBank)
- **Norway:** four digits at positions 5 to 8 (`NO93 8601 …` → `8601`, Danske Bank); a bank usually has many codes
- **Ireland:** four letters at positions 5 to 8 (= start of the BIC, `IE.. AIBK …` → `AIBK`, AIB), followed by the sort code;
  **derived**
- **Italy:** the five-digit ABI code at positions 6 to 10, followed by the branch's CAB code at positions 11 to 15
  (`IT.. X 03069 15417 …` → ABI `03069` Intesa Sanpaolo, CAB `15417` Pescara branch)

This project collects the BICs and bank codes of all banks in Austria and its neighbouring countries
Germany, Switzerland, Liechtenstein, Italy, the Czech Republic, Slovakia, Hungary and Slovenia, as well as further EU countries
(Belgium, Spain, France, Poland, Lithuania, Latvia, Estonia, the Netherlands, Croatia, Romania, Cyprus, Bulgaria, Malta, Greece, Portugal, Ireland, plus Monaco, San Marino, Andorra, Vatican City, Norway, Luxembourg, Montenegro, Moldova and Ukraine) in one place and keeps them up to date.

## What it does

- **Every morning** it downloads the official lists:
  - Austria: the directory of the [Oesterreichische Nationalbank](https://www.oenb.at/Statistik/Klassifikationen/SEPA-Zahlungsverkehrs-Verzeichnis.html) (OeNB), updated daily; further BICs of the same banks (e.g. branch BICs and BICs of banks taken over) come from the GLEIF BIC/LEI mapping via the LEI; former BICs after mergers from the [OeNB bank master data](https://www.oenb.at/daten-und-forschung/verzeichnisse/verzeichnisse-finanzinstitute.html)
  - Germany: the [bank code file of the Deutsche Bundesbank](https://www.bundesbank.de/de/aufgaben/unbarer-zahlungsverkehr/serviceangebot/bankleitzahlen/download-bankleitzahlen-602592),
    which is published four times a year (March, June, September, December). The new file is adopted automatically
    on exactly the day from which it applies.
  - Switzerland and Liechtenstein: the [SIX Bank Master](https://api.six-group.com/api/epcd/bankmaster/v3/bankmaster.json), updated daily
  - Czech Republic: the [Číselník kódů platebního styku](https://www.cnb.cz/cs/platebni-styk/ucty-kody-bank/) of the Czech
    National Bank (ČNB); as in Germany, new versions are adopted from the day they take effect
  - Slovakia: the [Prevodník identifikačných kódov](https://nbs.sk/platby/vseobecne-informacie/ciselniky-a-registre/prevodnik-sk/)
    of the National Bank of Slovakia (NBS)
  - Hungary: the [Rövid irányítókód-tábla](https://www.mnb.hu/en/payments/mnb-as-payment-authority/routing-table) of the
    Hungarian National Bank (MNB), updated monthly and adopted from the day it takes effect
  - Slovenia: the [list of identification codes](https://www.bsi.si/sl/d/seznam-identifikacijskih-oznak-pps) of Banka Slovenije
  - Belgium: the [list of bank identification codes](https://www.nbb.be/en/payments-and-securities/bank-identification-codes)
    of the National Bank of Belgium (NBB), updated whenever something changes
  - Spain: the [Registro de Entidades](https://app.bde.es/rbe_spa/) of the Banco de España, updated daily,
    including former codes with the reason for deregistration and the successor. The Banco de España does not keep BICs either; as
    in Italy, they come from the GLEIF BIC/LEI mapping.
  - France: the [REGAFI](https://www.regafi.fr/) register of the ACPR (Banque de France), updated daily;
    BICs likewise via GLEIF
  - Poland: the [EWIB](https://ewib.nbp.pl/) of the National Bank of Poland (NBP) with all settlement numbers
    (head offices and branches), newly adopted from the day of each publication
  - Lithuania: the [list of financial institution codes](https://www.lb.lt/en/iban-and-financial-institution-codes) of
    Lietuvos bankas
  - Latvia: the [BIC list](https://www.bank.lv/darbibas-jomas/maksajumu-sistemas-uzdevumi/bic-noteiksana-pec-iban)
    of Latvijas Banka
  - Estonia: the lists of IBAN bank codes of the [financial supervisory authority Finantsinspektsioon](https://www.fi.ee/et/pangandus-ja-krediit/krediidivaldkonna-tegevuslubade-taotlemine/krediidiasutuse-rahvusvahelise-kontonumbri-tunnuskood),
    which assigns the codes; BICs via GLEIF
  - Netherlands: **derived, not official** – credit institutions and payment service providers from the lists of the
    [European Central Bank](https://www.ecb.europa.eu/stats/financial_corporations/list_of_financial_institutions/html/index.en.html),
    their Dutch BICs from GLEIF, and from those the bank code. The official list of the Betaalvereniging Nederland
    may not be redistributed.
  - Croatia: the [list of bank codes](https://www.hnb.hr/temeljne-funkcije/platni-promet/vodeci-brojevi-pruzatelja-platnih-usluga)
    of the Hrvatska narodna banka
  - Romania: the [participants in the ReGIS payment system](https://www.bnr.ro/2153-regis) of the Banca Națională a României
  - Cyprus: the [list of bank codes with BIC](https://www.centralbank.cy/en/financial-market-infrastructures-payments/international-bank-account-number-iban)
    of the Central Bank of Cyprus
  - Monaco: as for France, from REGAFI (institutions based in Monaco), BICs via GLEIF
  - San Marino: a small, hand-maintained list based on the register of the Banca Centrale della Repubblica di San
    Marino, BICs via GLEIF
  - Andorra: the four bank codes by hand, evidenced by Andorran Banking's coding of bank branches, BICs via
    GLEIF
  - Vatican City: one entry by hand (IOR, bank code `001`), evidenced by IBAN details on official websites of the
    Holy See, BIC via GLEIF
  - Norway: the [IBAN-BIC table](https://bits.no/iban) of Bits AS (participants in the NICS clearing), with
    permission from Bits
  - Luxembourg: the [Luxembourg Register of IBAN-BIC Codes](https://www.abbl.lu/professionals/payments/luxembourg-register-of-iban-bic-codes/)
    of the banking association ABBL, with permission from the ABBL
  - Montenegro: the [table of bank codes with BICs](https://www.cbcg.me/me/kljucne-funkcije/platni-promet/platni-sistemi/rtgs-sistem)
    of the Centralna banka Crne Gore
  - Moldova: the [list of IBAN identifiers](https://www.bnm.md/ro/content/iban) of the Banca Națională a Moldovei (banks only), BICs from
    its list of licensed banks
  - Ukraine: the [directory of participants in the SEP payment system](https://bank.gov.ua/ua/open-data/api-dev) of the Національний
    банк України (open data); BICs via GLEIF and from the banks' websites
  - Bulgaria, Malta, Greece, Portugal, Ireland: **derived, not official** from the ECB's MFI list (Bulgaria additionally from
    the participant lists of the Българска народна банка) and the BICs from GLEIF – the central banks do not publish a
    retrievable list of bank codes
  - Italy: the registers of the [Banca d'Italia](https://www.bancaditalia.it/servizi-cittadino/servizi/albi-elenchi/index.html)
    (institutions, branches with CAB code, mergers). The Banca d'Italia does not keep BICs; they are added via the
    [GLEIF BIC/LEI mapping](https://www.gleif.org/en/lei-data/lei-mapping/download-bic-to-lei-relationship-files).
- **It compares them with the previous state** and records which banks have been added, have changed
  or have disappeared, e.g. through a merger.
- Banks that have disappeared **remain traceable**. The official lists only show the current state; here
  the last state of every bank is kept – in Germany, Switzerland and Liechtenstein including the
  successor bank code, if there is one.

## How to use it

👉 **[bic-verzeichnis.wendel.co.at](https://bic-verzeichnis.wendel.co.at/)**

- **Choose a country:** in the drop-down menu at the top next to the title (flag, code and name; Austria first, the other countries in alphabetical order of their German names; also usable with the keyboard, typing a letter jumps to the country).
- **Search:** type a bank code, BIC, bank name or town; the results appear immediately.
  Clicking a bank shows all details; the bank code and BIC can be copied with one click.
  In Germany the search also finds branch BICs and former bank names and shows which
  bank code they belong to. In Austria it also finds further BICs from GLEIF, such as branch BICs
  or BICs of banks taken over (e.g. `RLNWATWWASC` → Raiffeisenbank Region Amstetten), and former BICs and
  bank names after mergers (e.g. `KRECAT2G` or “Krentschker” → Steiermärkische Sparkasse). Bank codes can also be entered as they appear in the IBAN
  (e.g. `0200` in Slovakia). Removed or transferred bank codes appear when entered
  exactly, with a note on the successor.
- **View changes:** the „Änderungen“ (changes) tab shows day by day what has happened.
- **Download:** via „CSV herunterladen“ (download CSV) you get the whole list of the selected country as a
  file. It opens directly in Excel.
- **Query via API:** there is a simple interface for programs, see [API](#api).

A project by Alexander Wendel. The data come from the OeNB, Deutsche Bundesbank, SIX, Banca d'Italia (BICs: GLEIF), ČNB, NBS, MNB,
Banka Slovenije, NBB, Banco de España (BICs: GLEIF), ACPR (BICs: GLEIF), NBP, Latvijas Banka, Lietuvos bankas, Finantsinspektsioon (BICs: GLEIF), ECB (NL, derived via GLEIF), HNB, BNR, Central Bank of Cyprus and BNB and are passed on without warranty.

## API

The data of every bank can be retrieved as JSON. You pass the **country** and the **bank code**:

```
https://bic-verzeichnis.wendel.co.at/api/v1/{land}/{bankleitzahl}.json
```

Example: [`/api/v1/AT/20111.json`](https://bic-verzeichnis.wendel.co.at/api/v1/AT/20111.json)

```json
{
  "land": "AT",
  "bankleitzahl": "20111",
  "bic": "GIBAATWWXXX",
  "weitere_bics": [],
  "fruehere_bics": [],
  "name": "Erste Bank der oesterreichischen Sparkassen AG",
  "status": "aktiv",
  "entfernt_am": null,
  "art": "Hauptanstalt",
  "sektor": "Sparkassen",
  "institutsart": "KI",
  "identnummer": "7780729",
  "firmenbuchnummer": "286283f",
  "lei": "549300HUKIA1IZQHFZ83",
  "gruendungsdatum": "2006-11-08",
  "adresse": { "strasse": "Am Belvedere 1", "plz": "1100", "ort": "Wien", "bundesland": "Wien" },
  "postadresse": { "strasse": null, "plz": null, "ort": null, "postfach": null },
  "kontakt": { "telefon": "050100/10100", "fax": null, "email": "service@s-servicecenter.at", "homepage": "https://www.erstebank.at" }
}
```

Example for Germany: [`/api/v1/DE/12070000.json`](https://bic-verzeichnis.wendel.co.at/api/v1/DE/12070000.json)
(shortened – Deutsche Bank has 37 further locations under this bank code)

```json
{
  "land": "DE",
  "bankleitzahl": "12070000",
  "bic": "DEUTDEBB160",
  "name": "Deutsche Bank",
  "kurzbezeichnung": "Deutsche Bank",
  "status": "aktiv",
  "entfernt_am": null,
  "loeschung_angekuendigt": false,
  "nachfolge_bankleitzahl": null,
  "adresse": { "plz": "14405", "ort": "Potsdam" },
  "pan": "27704",
  "pruefziffermethode": "63",
  "datensatznummer": "44796",
  "gueltig_ab": "2026-09-07",
  "gueltig_bis": "2026-12-06",
  "filialen": [
    { "name": "Deutsche Bank", "plz": "16278", "ort": "Angermünde", "bic": "DEUTDEBB171", "pan": "27704" },
    { "name": "Deutsche Bank", "plz": "16259", "ort": "Bad Freienwalde (Oder)", "bic": "DEUTDEBB172", "pan": "27704" }
  ]
}
```

| Request | Result |
|---|---|
| `/api/v1/{land}/{bankleitzahl}.json` | All data of one bank |
| `/api/v1/{land}/index.json` | List of all banks (bank code, BIC, name, status) |
| `/api/v1/{land}/alle.json` | All banks of a country with all data in one file (compact) |
| `/api/v1/index.json` | Overview: supported countries and number of banks |

- **Country:** `AT`, `DE`, `CH`, `LI`, `IT`, `CZ`, `SK`, `HU`, `SI`, `BE`, `ES`, `FR`, `PL`, `LV`, `LT`, `EE`, `NL`, `HR`, `RO`, `CY`, `BG`, `MT`, `GR`, `PT`, `IE`, `MC`, `SM`, `AD`, `VA`, `NO`, `LU`, `ME`, `MD` or `UA`; lower case works too.
- **Bank code Austria:** five digits as in the IBAN (`00100`) or without leading zeros (`100`).
- **Bank code Germany:** always eight digits (`10010010`).
- **Bank code Switzerland/Liechtenstein:** the IID, five digits (`00100`) or without leading zeros (`100`).
- **Bank code Czech Republic:** four digits (`0800`). **Slovakia:** four digits (`0200`) or without leading zeros (`200`).
- **Bank code Hungary:** the eight-digit branch code (`11738008`). **Slovenia:** five digits (`01000`).
- **Bank code Belgium:** the three-digit bank identification code (`310`). **Spain:** four digits (`0049`).
- **Bank code France:** the code banque, five digits (`30004`). **Poland:** the settlement number, eight digits (`10501445`).
- **Bank code Lithuania:** five digits (`73000`). **Latvia:** four letters (`HABA`, also `haba`).
- **Bank code Estonia:** two digits (`22`). **Netherlands:** four letters (`INGB`, also `ingb`).
- **Bank code Croatia:** seven digits (`2340009`). **Romania:** four letters (`BTRL`, also `btrl`).
- **Bank code Cyprus and Greece:** three digits (`002`, `011`). **Bulgaria and Malta:** four letters (`STSA`, `VALL`).
- **Bank code Portugal:** four digits (`0033`). **Ireland:** four letters (`AIBK`).
- **Bank code Monaco and San Marino:** five digits (`17569`, `06067`). **Andorra:** four digits (`0007`).
  **Norway:** four digits (`8601`). **Luxembourg:** three digits (`001`).
  **Montenegro:** three digits (`535`). **Moldova:** two letters (`AG`, also `ag`).
  **Ukraine:** six digits (`305299`).
  **Vatican City:** three digits (`001`).
- **Bank code Italy:** the ABI code, five digits (`03069`) or without leading zeros (`3069`). The CAB codes
  are in `filialen`.
- **Fields differ by country:** the Bundesbank provides no street, no contact details and no LEI,
  but instead a short name, check digit method, announced deletion, successor bank code and branches.
- **Germany – which BIC applies:** for payments, `bic` applies. The BICs in `filialen` are for matching only.
- **Germany – validity:** `gueltig_ab` and `gueltig_bis` indicate which Bundesbank file was used.
- **Austria – further BICs:** `bic` is the BIC according to the OeNB. `weitere_bics` are further Austrian BICs of the same
  bank from the GLEIF BIC/LEI mapping, linked via the LEI (e.g. branch BICs and BICs of banks taken over that SWIFT
  keeps after a merger). They appear only on the head office (for branches of foreign banks on the branch); test BICs
  are left out. For payments, `bic` applies. The lookup by BIC also finds these BICs.
- **Austria – former BICs:** `fruehere_bics` lists BICs that no longer apply after a merger, renaming or closure of
  a branch, or that SWIFT only keeps for the successor, each with `bic`, `institut`, `ereignis`, `datum` (`JJJJ`,
  `JJJJ-MM` or `JJJJ-MM-TT`), `bankleitzahl` (former bank code, if known), `ueber` (intermediate steps after several
  mergers in a row), `quelle` (`OeNB` or `Handliste`) and `beleg`. They appear on today's successor. Sources: mergers
  and transfers since 2016 from the OeNB bank master data („Historie zu Kreditinstituten“, loaded daily, in
  `data/at/fusionen.csv`; chains such as A → B → C are followed up to the BIC valid today) and a hand-maintained list
  with sources (`laender/at_fruehere_bics.csv`) for older cases, renamings and closed branch BICs; it takes precedence,
  contradictions show up as warnings in the log. According to the [OeNB guide](https://www.oenb.at/dam/jcr:0e290db5-3acc-48f2-b30c-dc9950ce9087/leitfaden-fuer-zahlungsverkehrsspezifische-themen-und-aenderungen-v2-8.pdf),
  the old BIC stays active for at most six months after a merger. If the bank also gets a new bank code, the IBAN
  changes – never replace only the BIC. New cases without an OeNB entry show up by themselves: if an Austrian BIC
  disappears from the GLEIF BIC/LEI mapping and is not yet listed, it appears in `data/at/bic-kandidaten.csv` and as
  a warning in the log of the run.
- **Switzerland/Liechtenstein:** `art` (head office, branch, QR-IID), `hauptsitz_bankleitzahl`, `qr_iid_gehoert_zu`,
  `sic_iid`, `teilnahme` (e.g. SIC, euroSIC, Instant Payments CHF) and, for transferred IIDs, `nachfolge_bankleitzahl`.
  Switzerland also includes foreign participants in Swiss payment transactions; their country of domicile is in `adresse.land`.
- **Czech Republic:** `certis` (participation in CERTIS clearing) and `gueltig_ab` of the version used. **Slovakia:** `sips`
  (participation in SIPS clearing). Neither source provides addresses.
- **Hungary:** every branch is a separate entry; in addition `bankcode` (the first three digits), `viber_senden`,
  `viber_empfangen` (VIBER large-value payment system) and `gueltig_ab` of the monthly table used.
  **Slovenia:** `institut` (the first two digits of the code).
- **Belgium:** every three-digit code is one entry; a bank often has several codes with the same BIC. In addition `namen`
  (`nl`, `fr`, `de`, `en`, not always all present; `name` is the first one present) and `version` of the list.
  No addresses. Free and unavailable codes are not included.
- **Spain:** `art` (e.g. Banco, Cooperativa de crédito, Entidad de pago, Sucursal …), `art_code`, `nif`, `lei`,
  `muttergesellschaft`, `eingetragen_seit`, `adresse` with `provinz`, `herkunftsland`, `kontakt`. As in Italy, the
  `bic` comes **from GLEIF** (`bic_quelle`: `GLEIF`), linked via the LEI from the register. Banks and cooperative banks
  almost all have a BIC; branches of foreign banks (e.g. ING, `1465`) usually do not, because the register holds no
  LEI for them – in that case `bic` is `null`. Besides banks, the register also contains payment and e-money institutions,
  representative offices, bureaux de change, valuation companies and others. Former codes of deregistered institutions (around 1,800, since
  1948) return `status: entfernt` with the deregistration date, `abmeldegrund` and `nachfolge_bankleitzahl`, if there is one.
- **France:** `kategorie` (list, e.g. Établissement de Crédit, Société de financement), `rechtsform`, `zulassung`,
  `siren`, `lei`, `code_seit`, `weitere_codes` (further CIBs of the same institution; every CIB is a separate entry),
  `handelsnamen`, `kuerzel`, `muttergesellschaft`, `ereignisse` (e.g. takeovers), `adresse`, `stand` (last
  change in content). The `bic` comes **from GLEIF** (`bic_quelle`: `GLEIF`), linked via the LEI; there is one for around
  two thirds of the codes. GLEIF is not complete; important gaps and errors (e.g. Société Générale,
  LCL, Crédit Mutuel) are fixed by a small, hand-maintained list – these BICs have `bic_quelle`: `manuell`, and a
  differing GLEIF BIC is then listed in `weitere_bics`.
- **Poland:** every settlement number (head office, branch, internal unit) is one entry; `name` is the institution,
  plus `bezeichnung` of the number, `einheit`, `art_der_einheit`, `institutsnummer`, `institutsart`, `untertyp`, `lei`,
  `nip`, `adresse` with `woiwodschaft`, `kontakt`, `vergeben_am` and `version` (EWIB publication). Besides `bic`,
  `bics` contains the BICs for SEPA, SORBNET 3 and TARGET 2, where the NBP states them.
- **Lithuania:** `filiale`, `registernummer`, `adresse`, `gueltig_ab` of the list used. Several codes can
  have the same BIC (branches, former codes). **Latvia:** only bank code, BIC, name, `iban_struktur` and
  `gueltig_ab` (date of the last update of the list).
- **Estonia:** `art` (credit institution, branch, payment or e-money institution), `weitere_codes` (Luminor has `96` and
  `17`), `lei`. The `bic` comes **from GLEIF** (`bic_quelle`: `GLEIF`), linked via the name; for three branches
  of foreign banks from a small, hand-maintained list (`bic_quelle`: `manuell`). **For non-commercial
  purposes only:** commercial reuse of the Estonian codes requires permission from the
  Finantsinspektsioon (see [Sources and licences](#sources-and-licences)).
- **Netherlands:** `abgeleitet: true` – bank code and BIC do not come from an official list but from GLEIF
  (bank code = first four characters of the BIC). In addition `art`, `lei`, `ezb_kennung`, `ezb_liste` (MFI or PSRI),
  `muttergesellschaft` (for branches) and `adresse`. **Incomplete:** around 90 codes, while the official list has around
  100; missing are codes for which GLEIF knows no BIC (e.g. ASN `ASNB`, Knab), and some derived codes
  are not assigned for Dutch IBANs.
- **Croatia:** only bank code, BIC (further ones in `weitere_bics` if the HNB lists several) and name; `rechtsform` and registered office (`adresse.ort`) are taken from the name, as the
  HNB writes it („… d.d. Zagreb“). **Romania:** `art` (credit institution, state treasury, central bank); credit institutions
  are the participants in the ReGIS payment system – pure payment institutions are missing.
- **Cyprus:** `art` (credit institution, e-money institution), `weitere_bics`. A bank can have several codes.
- **Bulgaria, Malta, Greece:** like the Netherlands `abgeleitet: true`, `art`, `lei`, `ezb_kennung`, `ezb_liste`,
  `muttergesellschaft`, `adresse`. **Bulgaria** additionally `bae_zentrale` (branch code of the head office, from the ECB identifier),
  and for payment institutions from the BNB lists `eik` (commercial register number) and `bnb_liste`. **Greece:** bank code from
  the ECB identifier; `bic` is missing for around a third of the institutions. **Malta:** without sort codes.
- **Portugal:** like Greece, bank code from the ECB identifier; the local banks of Crédito Agrícola are handled via the
  Caixa Central (`0045`) and do not appear individually. **Ireland:** like the Netherlands; contains many credit unions,
  without sort codes.
- **Monaco:** the same fields as France. Branches of French banks in Monaco use their French code
  and are listed under `FR`. **San Marino:** `art`, `codice_operatore_economico`, `lei`, `hinweis` (e.g. liquidation) and
  `beleg` (detail page in the BCSM register). **Andorra, Vatican City:** `art`, `lei`, `hinweis` and `beleg`. **Norway:** `organisationsnummer`.
- **Italy:** `register` (bank, payment institution, e-money institution), `rechtsform`, `steuernummer`, `registernummer`,
  `eingetragen_seit`, `filialen` (with `cab`, address, `eroeffnet`). The `bic` comes **not from the Banca d'Italia
  but from GLEIF** (`bic_quelle`: `GLEIF`); further BICs of the same institution are in `weitere_bics`. For roughly one in
  seven institutions GLEIF finds no BIC – in that case `bic` is `null`. Former ABI codes from takeovers and mergers
  (around 1,700, since 1970) return `status: entfernt` with the date and `nachfolge_bankleitzahl` (the successor active today).
- **Unknown bank code or unknown country:** response with HTTP status **404**.
- **Banks that have disappeared** still return their last state, with `"status": "entfernt"` and the date in `entfernt_am`.
- Empty fields are `null`; dates are in the format `JJJJ-MM-TT` (YYYY-MM-DD).
- The API may be queried from any browser and any website (CORS is open).
- It is updated daily together with the website.
- **Attribution is mandatory:** anyone using data from the API must visibly display the attribution of the respective
  country – see [Sources and licences](#sources-and-licences).

Example with the command line:

```sh
curl https://bic-verzeichnis.wendel.co.at/api/v1/AT/20111.json
```

Example in JavaScript:

```js
const res = await fetch("https://bic-verzeichnis.wendel.co.at/api/v1/AT/20111.json");
if (res.ok) {
  const bank = await res.json();
  console.log(bank.bic); // GIBAATWWXXX
}
```

**Lookup by BIC:** only the **BIC** is passed, with 8 or 11 characters and in upper case. The response contains all
entries with this BIC from all countries, because a BIC can belong to several bank codes (e.g. a bank with many
branch codes in Hungary). Matches are the BIC of an entry, a further BIC (`weitere_bics`), a former BIC
(`fruehere_bics`, Austria; details under `frueherer_bic`) or the BIC of a branch (Germany); `gefunden_in` says which. Active entries come first. The list of branches is left out here; for a match
via a branch, that branch is given under `filiale`. An 8-character BIC finds the head office (`…XXX`), not the branch
BICs. Unknown BICs return 404.

```
https://bic-verzeichnis.wendel.co.at/api/v1/bic/{bic}.json
```

Example: [`/api/v1/bic/GIBAATWW.json`](https://bic-verzeichnis.wendel.co.at/api/v1/bic/GIBAATWW.json)

```json
{
  "bic": "GIBAATWWXXX",
  "anzahl": 1,
  "treffer": [
    { "gefunden_in": "bic", "land": "AT", "bankleitzahl": "20111", "bic": "GIBAATWWXXX",
      "name": "Erste Bank der oesterreichischen Sparkassen AG", "status": "aktiv", "…": "…" }
  ]
}
```

---

## For developers

### Structure

Every country is its own small module in `laender/`. Everything else – comparison with the previous state,
change log, storage, API and website – is the same code for all countries.

| Path | Content |
|---|---|
| `laender/__init__.py` | List of countries and description of what a country module must provide |
| `laender/at.py`, `de.py`, `ch.py`, `li.py`, `it.py`, `cz.py`, `sk.py`, `hu.py`, `si.py`, `be.py`, `es.py`, `fr.py`, `pl.py`, `lv.py`, `lt.py`, `ee.py`, `nl.py`, `hr.py`, `ro.py`, `cy.py`, `bg.py`, `mt.py`, `gr.py`, `pt.py`, `ie.py`, `mc.py`, `sm.py`, `ad.py`, `va.py`, `no.py`, `lu.py`, `me.py`, `md.py`, `ua.py` | per country: download, conversion, API fields, website settings |
| `laender/at_fruehere_bics.csv` | former Austrian BICs with successor, event, date and source (hand-maintained, checked against the OeNB directory and the OeNB mergers on every run) |
| `laender/_oenb_fusionen.py` | reads mergers and transfers from the OeNB bank master data (yearly files since 2016, two formats) |
| `laender/_handliste.py` | shared helpers for hand-maintained lists (Andorra, Vatican City): validation of the rows, check of the BICs against GLEIF |
| `laender/_six.py` | shared SIX source for Switzerland and Liechtenstein |
| `laender/_xlsx.py` | reads Excel files (`.xlsx`) without an additional library (Hungary, Belgium, Spain, Croatia, Cyprus, Bulgaria) |
| `laender/_ezb.py` | institution lists of the ECB (MFI, PSRI) and bank codes derived from them (Netherlands, Bulgaria, Malta, Greece, Portugal, Ireland), loaded only once per run |
| `laender/_pdf.py` | reads simple PDF tables without an additional library (Romania, Moldova) |
| `laender/_gleif.py` | BICs from the GLEIF BIC/LEI mapping including the SWIFT notice (Austria, Italy, Spain, France, Estonia, Netherlands), loaded only once per run, and correction lists |
| `kern.py` | shared part: comparison, change log, storage, API entries |
| `README.md`, `README.en.md` | this description in German and English; **always change both together** (see `CLAUDE.md`, checked by `.github/workflows/readme-sync.yml`) |
| `CHANGELOG.md`, `CHANGELOG.en.md` | changes to the project by date (new countries, sources, website, API); likewise always change both together |
| `update.py` | loads all (or selected) countries and logs changes |
| `build_site.py` | assembles the website, `laender.json` and the API for GitHub Pages (API not stored in the repo) |
| `web/` | web interface (static, no build step; countries come from `laender.json`) |
| `web/vorschau.png` | preview image shown when the link is shared (Open Graph, 1200 × 630); regenerate with `python3 werkzeuge/vorschau.py`, e.g. after adding a country (count and flags), then also update the number of countries in `og:description` and `og:image:alt` in `web/index.html` |
| `web/flaggen/` | flags of the country selector as SVG from [flag-icons](https://github.com/lipis/flag-icons) (MIT); new country: add file `<land>.svg` |
| `data/<land>/bankleitzahlen.csv` | current state, one row per bank code |
| `data/<land>/filialen.csv` | further locations per bank code (Germany: additional entries, Italy: branches with CAB) |
| `data/at/gleif-bics.csv` | all Austrian BICs of the BIC/LEI mapping (BIC, LEI), reference state for BICs that disappear |
| `data/at/bic-kandidaten.csv` | BICs that disappeared from the mapping and are not yet in `laender/at_fruehere_bics.csv` (add successor and source by hand) |
| `data/at/fusionen.csv` | mergers and transfers according to the OeNB bank master data: transferring and absorbing bank with date, bank code, BIC and name |
| `data/at/weitere-bics.csv` | further BICs of Austrian banks from GLEIF (bank code, BIC, LEI); kept apart from the unmodified OeNB file |
| `data/<land>/meta.json` | details of the source file used (e.g. validity in DE, CZ and HU, version in BE, former codes in ES, as-of date in FR, publication in PL, file used in LT and LV, as-of date of the lists in EE, PSRI list in NL, transfers in CH/LI, mergers in IT, as-of date of the GLEIF mapping and of the mergers in AT) |
| `changes/<land>/JJJJ-MM-TT.csv` | changes of one day (only on days with changes) |
| `changes/<land>/index.json` | list of days with changes |

`<land>` is the country code in lower case (`at`, `de`, `ch`, `li`, `it`, `cz`, `sk`, `hu`, `si`, `be`, `es`, `fr`, `pl`, `lv`, `lt`, `ee`, `nl`, `hr`, `ro`, `cy`, `bg`, `mt`, `gr`, `pt`, `ie`, `mc`, `sm`, `ad`, `va`). The former address of the Austrian
complete list, `data/sepa-zv-vz_gesamt.csv`, continues to be served on the website.
Older complete states can be retrieved via the Git history of the files in `data/`.

### Adding a country

1. Create `laender/<cc>.py` – most easily a copy of `at.py` (one file, no branches) or
   `de.py` (with branches and validity date) – and adapt `laden()`, `api_eintrag()`, `QUELLE` and `WEB`.
2. Add the module to `LAENDER` in `laender/__init__.py`.
3. `python3 update.py <CC>` creates the initial state, `python3 build_site.py /tmp/site` builds the site and API.

The website, API, workflow and change log pick up the new country automatically.

### Format

All files: semicolon as separator, UTF-8 with BOM (opens in Excel with correct umlauts).

The change files have two additional columns at the front:

- `Änderung`: `neu`, `geändert` or `entfernt`
- `Geänderte Felder`: for `geändert` e.g. `SWIFT-Code: ALT -> NEU | Ort: ALT -> NEU`

This is followed by the entry (for `entfernt` the last known state). The key for the comparison is the bank code.

**Germany – peculiarities of the source:**

- The XML version of the bank code file is read, because only it contains `ValidFrom`/`ValidTill` in the file
  header. The Bundesbank always provides the current file and – about a month in advance – the next one;
  the script takes the one that applies today. The download links are read from the Bundesbank page every time.
- For each bank code there is exactly one main entry (indicator „1“); only its BIC applies to payments.
  Additional entries (indicator „2“) are further locations of the same bank code, some with a branch BIC or an old
  name after mergers. They are in `filialen.csv` and do not count as separate banks.
- Entries with change indicator „D“ count as `entfernt` from the validity date. The change indicator
  itself is not stored, so that not every quarter all entries appear as „geändert“ (changed).
- If only the branches of a bank code change, `Geänderte Felder` shows e.g. `Filialen: 5 -> 4`.

**Switzerland/Liechtenstein, Czech Republic, Slovakia – peculiarities of the sources:**

- Before implementation it was checked whether the data are available in more modern formats: SIX provides JSON (used).
  ČNB and NBS only offer CSV and PDF, no XML or JSON – hence CSV.
- **SIX:** one file for Switzerland and Liechtenstein, loaded only once per run (`laender/_six.py`). Transferred
  IIDs („BankMasterConcatenated“) are in `data/ch/meta.json` and point to the new IID in the API.
- **ČNB:** the current and usually already the next version are shown side by side on the page; the number and
  validity date („platný od“) appear only there, not in the file. The script takes the version that applies today.
- **NBS:** CSV in Windows-1250 with a title row; the link contains a document ID and is read from the page every
  time. The list also contains Czech institutions that are reachable in Slovak payment transactions.

**Hungary, Slovenia – peculiarities of the sources:**

- Here too, more modern formats were looked for in advance: the MNB only offers Excel (`.xlsx`) („Table available only
  in hungarian (excel format)“), Banka Slovenije only a text file with semicolons (alongside a PDF list).
- **MNB:** the `.xlsx` is read without an additional library (an `.xlsx` is a ZIP with XML files). The sheet name
  (e.g. `SHT20261101`) gives the validity date; new monthly tables are logged as a change from that day.
- **Banka Slovenije:** Windows-1250. Duplicate rows in the source (currently `19352`) are adopted only once.

**Belgium – peculiarities of the source:**

- The NBB only offers the list as Excel (`.xlsx`) and PDF, no XML, JSON or CSV. The complete
  list is used (`full_list_current.xlsx`, one row per code); the first row gives the version (e.g. „Version 01/09/2026“),
  and new versions are logged under that date.
- The list contains all codes 000–999; free („VRIJ“/„LIBRE“) and unavailable codes are omitted.
- BICs appear in the file with spaces („GEBA BE BB“) and are stored without spaces; placeholders such as
  „N/A“ or „NYA“ count as “no BIC”.

**Spain – peculiarities of the source:**

- The Banco de España only offers the register as Excel (`Registro_Entidades.xlsx`, new every day) and as a web application
  without an open interface; no XML, JSON or CSV. The statistical lists (MFI/PSRI, CSV) contain fewer institutions
  and no deregistrations and are therefore not used.
- Entries with a four-digit `CÓDIGO BE` and no deregistration date are adopted. Deregistered codes that are not
  assigned today are listed with name, date, reason and successor in `data/es/meta.json`; chains of successors are
  followed up to the code that is active today.
- BICs: GLEIF mapping BIC → LEI (only BICs with country code `ES`), linked via the LEI from the register; without an LEI,
  alternatively via the tax number (NIF = `registeredAs` at GLEIF). If GLEIF cannot be reached, the BICs
  of the previous state are kept.
- The original file (around 1.7 MB) changes every day, if only because of the date in the first row. So that the repository
  does not grow by 1.7 MB every day, it is not stored but linked at the Banco de España.

**France – peculiarities of the source:**

- REGAFI offers an open interface with export as **JSON** (alongside CSV, XLSX and others), updated daily.
  Only the part with a code interbancaire is queried (`where=cib != "[]"`): around 840 institutions and 0.7 MB instead of
  26,000 entries and 18 MB. The field `cib` is a JSON list as text and is parsed a second time.
- REGAFI occasionally drops connections; the download is attempted up to five times.
- BICs: GLEIF mapping BIC → LEI, only BICs from France, Monaco and the overseas territories, French ones preferred.
- **Correction list** `laender/fr_bic_korrekturen.csv` (bank code, BIC, institution, evidence, checked on): fills gaps
  in GLEIF or replaces a wrong main BIC. Currently 19 entries (16 gaps, 3 corrections), checked against the
  public reachability lists of EBA CLEARING (STEP2, RT1) and partly Wikidata. The entries were adopted individually by
  hand; the lists themselves are neither evaluated automatically nor redistributed. If a code is no longer
  in REGAFI, the script issues a warning. New entries only with evidence (e.g. the bank's own statement on its website or its RIB).
- The attribution must state the date of the last update. What is stored is the date of the last
  change in content (`Stand` in `data/fr/meta.json`), so that a commit is not created every day.
- The original data are not stored but linked as a query at REGAFI.

**Poland – peculiarities of the source:**

- The NBP offers EWIB as **XML** (`plewiba.xml`, around 11 MB), as a text file in CP852 and as a query interface;
  the XML is used. It is structured as institution → unit → settlement number; one row per number.
- Number and date of the publication (e.g. „Pub.wer.533“, 2026-11-27) appear only on the download page and
  are read from there. A new publication is logged under its date.
- Opening hours and services of the units are not adopted. The original file is linked at the NBP
  instead of being stored.

**Lithuania, Latvia – peculiarities of the sources:**

- Neither central bank offers XML or JSON. **Lietuvos bankas:** CSV (Windows-1257), XLSX and PDF; the English CSV
  is used. The file name contains the date (`FIK_KODAI_20261118-en.csv`), and the overview page is
  blocked for programs (browser check). The script therefore tries the file names of the last 21 days
  (only short requests without download) and takes the newest file; the one found last is in `data/lt/meta.json`.
- **Latvijas Banka:** only an Excel file in the old `.xls` format, which cannot be read without an additional library.
  The same table is read from the website (HTML); the `.xls` file is linked. The server rejects
  Python's default user agent and occasionally drops connections (up to five attempts).

**Estonia – peculiarities of the source:**

- Since 2017 the two-digit codes have been assigned by the financial supervisory authority Finantsinspektsioon. Its official list is on two
  pages (credit institutions; payment and e-money institutions), only as an HTML table, each with „Viimati muudetud“
  (last changed). The older list of the banking association Pangaliit is no longer up to date and is used only as a
  cross-check.
- The Finantsinspektsioon does not keep BICs. They come from the GLEIF mapping (Estonian BICs only), linked via the
  name (legal and other names at GLEIF, without legal form suffixes). GLEIF lists branches of foreign institutions
  under the parent's LEI; for these there is `laender/ee_bic_korrekturen.csv` (currently Citadele `12`, OP `51`, Banqup `72`).

**Netherlands – derived from ECB lists and GLEIF:**

- The complete list of Dutch bank codes is kept by the Betaalvereniging Nederland. Its terms prohibit
  redistribution without written permission; De Nederlandsche Bank and the ECB do not publish bank codes or BICs.
- Since the bank code corresponds to the first four characters of the BIC, it is derived:
  1. institutions from the ECB's daily **MFI list** (credit institutions and central bank, CSV in UTF-16, zipped; the
     file name changes daily and is read from the page) and the half-yearly **PSRI list** (payment and
     e-money institutions, XLSX in a ZIP; the newest one is used),
  2. their Dutch BICs from the GLEIF mapping via the LEI, for branches of foreign banks also via the
     parent's LEI,
  3. bank code = BIC[0:4]; main BIC per code as in Italy (fully connected, `…XXX` preferred).
- The API shows `abgeleitet: true`, the website a clear notice.

**Croatia, Romania – peculiarities of the sources:**

- **HNB:** only Excel (`.xlsx`, fixed address) and the same table as HTML. BICs appear with spaces
  („HAAB HR 22“) and are stored without them. The list gives no date; the HNB updates it whenever something changes. The server occasionally does not respond
  in time (up to five attempts with a waiting period).
- **BNR:** the participant list is only available as a PDF, whose name can change. The page loads its content
  afterwards; the link comes from the response to `POST https://www.bnr.ro//blocks`. The PDF is read with
  `laender/_pdf.py` (zlib, ToUnicode tables of the fonts, object streams). Credit institutions, the state treasury and the BNR are adopted;
  bank code = first four characters of the BIC, as the BNR describes it for the IBAN. bnr.ro often returns a short
  error page; the script detects it and retries up to ten times.

**Cyprus – peculiarities of the source:**

- The Central Bank of Cyprus offers the list as Excel (`.xlsx`); the file name contains the month and year and is read from the
  IBAN page. Two tables (credit institutions, e-money institutions); a second BIC is in a following row.
- The register of branch codes is only available in the old `.xls` format, which cannot be read without an additional library.

**Bulgaria, Malta, Greece – derived from ECB lists and GLEIF:**

- The central banks do not publish a retrievable list of bank codes: the BNB only has participant lists without BICs, and the
  websites of the Central Bank of Malta and the Bank of Greece block automated retrieval.
- **Bulgaria and Malta:** bank code = first four characters of the BIC, as in the Netherlands (`laender/_ezb.py`). In Bulgaria
  the ECB identifier additionally contains the branch code of the head office (`BGSTSA9300`). In Bulgaria, payment institutions come from
  the BNB's participant lists for TARGET and TIPS, via the commercial register number (ЕИК) to the LEI at GLEIF; the BNB's
  server is slow, and if it fails, the banks from the ECB list remain. In Malta they come from the ECB's PSRI list.
- **Greece:** the ECB identifier of Greek credit institutions contains the three-digit bank code (`GR014N` = Alpha Bank,
  `014`); the BIC comes from GLEIF via the LEI (for branches, the parent's).
- **Portugal:** the official list of the Banco de Portugal cannot be retrieved automatically (browser check). The ECB identifier
  contains the bank code without leading zeros (`PT33` = `0033`); four-digit identifiers (`PT1280` …) are local banks of
  Crédito Agrícola without their own IBAN code; the Caixa Central (`PT9000`) holds `0045`. Longer identifiers (tax number)
  belong to branches without their own code.
- **Ireland:** no authority publishes bank codes or sort codes; the sort code database of the banking association BPFI is
  „All rights reserved“. Derivation as in the Netherlands.

**Monaco, San Marino, Andorra, Vatican City – peculiarities:**

- **Monaco** uses the French system of bank codes. `mc.py` takes the entries with country „MONACO“ from the
  French state, which is generated from REGAFI earlier in the same run. The list of the banking association AMAF may only
  be used for personal purposes and is not used.
- **San Marino:** the BCSM keeps the ABI codes in its register (one detail page per institution), without a file or interface. The
  7 entries are in `laender/sm_banken.csv`, each with evidence; the BICs come from GLEIF (matched via the Codice
  Operatore Economico, which GLEIF holds as the registration number).
- **Andorra:** the codes are assigned by the banking association Andorran Banking, which publishes them annually as a PDF
  („Codificació de les oficines bancàries d'Andorra – Format IBAN“). Its terms prohibit any reproduction
  without written consent; the PDF is therefore neither downloaded nor mirrored. `laender/ad_banken.csv` contains
  only the four bank codes (0001 Andbank, 0003 Creand, 0007 MoraBanc, 0008 formerly BancSabadell, now MoraBanc), each with
  evidence, without a branch list. No BIC is evidenced for 0008. Compare with the new PDF once a year.
- **Vatican City:** the only institution is the IOR. The code `001` is evidenced by IBANs with the BIC IOPRVAVX on official
  websites of the Holy See (St Peter's Basilica, Biblioteca Apostolica Vaticana); only the bank code is adopted, no
  account number. The sample in SWIFT's IBAN registry does not count as evidence.
- For Andorra and Vatican City, the daily run checks whether, according to GLEIF, the BICs still belong to the stated LEI,
  and reports discrepancies in the log (`laender/_handliste.py`); the list is changed only by hand.

**Norway – peculiarities of the source:**

- The codes are maintained by Bits AS, the infrastructure company of the Norwegian banks, for the participants in
  the NICS clearing. Bits offers the table as a JSON interface (`https://api.bits.no/public-ws/api/v1/banks`, with
  date `lastUpdated` and organisation number) and as an Excel file (`https://bits.no/document/iban/`). The interface
  is read (up to five attempts); if it is unavailable, the Excel file is used, with the organisation numbers
  taken from the previous state.
- On request, Bits permitted the use without restrictions by e-mail of 30 November 2026. According to Bits the list
  is for information only, is updated when changes are reported from NICS and may lag a few days behind the NICS
  register; technical availability is not guaranteed.

**Ukraine – peculiarities of the source:**

- The National Bank publishes the codes as open data (JSON, without a date, updated continuously). Included are the
  active participants in the SEP payment system: banks, their regional directorates with their own code, the National
  Bank, the treasury and its regional offices; not banks in liquidation.
- The NBU does not keep BICs („Реквізити BIC і LEI не вміщуються в довідник учасників СЕП“). They come from the
  GLEIF BIC/LEI mapping (matched via the EDRPOU number, alternatively the bank code) and, for banks without a GLEIF
  entry, from `laender/ua_bic_korrekturen.csv`, with the bank's SWIFT page as evidence per entry (BIC source
  “manuell”). BICs only for the head office; regional directorates refer to their bank via „Code der Bank“.
- NBU terms: open data under Art. 10-1 of the Law on Access to Public Information, free to use, including
  commercially, with mandatory attribution including a link to the open data page.

**Montenegro, Moldova – peculiarities of the sources:**

- **Montenegro:** the Centralna banka Crne Gore publishes the table „Pregled bankarskih kodova za identifikaciju
  banaka u RTGS sistemu“ (bank, BIC, fiksni broj) as HTML on its RTGS page, without a date. The website states no
  licence; the Zakon o slobodnom pristupu informacijama (2025) gives everyone a right to reuse, including commercially
  (conditions: content unchanged, source and date stated). Since 2026-12-16 a CBCG web firewall at times blocks
  automated requests (“Request Rejected” or another page unrelated to the CBCG; the run keeps such a response for 14 days as the artifact `diagnose`). The last state is then kept, the start of the block is recorded in
  `data/me/meta.json` („Sperre seit“) and on the website, and the run only reports a warning; if the block lasts
  longer than 14 days, Montenegro counts as failed.
- **Moldova:** the identifier has two characters and is not always the start of the BIC (Moldindconbank: `ML`,
  `MOLDMD2X`). The Banca Națională a Moldovei publishes the identifiers as a PDF (file name changes with each version)
  and the BICs on its page of licensed banks. Only the 11 participants with a BIC (banks and the BNM) are included,
  not the treasury, central depository, deposit guarantee fund and payment service providers. The mapping
  identifier → BIC is fixed in `laender/md.py`; every run checks it against both BNM pages and reports new or missing
  entries. Licence: CC BY 4.0 (Law No. 109/2025).

**Luxembourg – peculiarities of the source:**

- The three-digit codes are assigned by the banking association ABBL in coordination with the Luxembourg supervisory
  authorities. The current version of the register is an Excel file on the ABBL's document server; the link (with a
  token and the version number in the file name) is read from the publication page each time. The version number and
  the date of the page are kept as the data state.
- On request, the ABBL permitted redistribution by e-mail of 30 November 2026: data unmodified, kept up to date (at
  least weekly, here daily) and with the attribution “Source: ABBL, Luxembourg Register of IBAN-BIC Codes”
  including a link to the register. The values are therefore taken over unchanged; the original file is included in
  `data/lu/`.

**Italy – peculiarities of the source:**

- In its download area („Area download“ of the registers) the Banca d'Italia offers daily updated files as
  **XML** (zipped) – „Lista intermediari“, „Lista succursali banche“ and „Lista fusioni,
  incorporazioni …“ are used. The file names are not published as fixed; the script fetches the product list of the
  web application each time. Retrieval is possible without logging in; in the process the application automatically redirects via
  `auth.bancaditalia.it` and itself sends `username=OBLIXANONYMOUS` for anonymous visitors.
- The files also contain earlier versions of every entry; only the one valid today is used
  (`DATA_I_VAL`/`DATA_F_VAL`). Banks, payment and e-money institutions with an ABI code are adopted.
- The branch list is around 200 MB unzipped and is streamed while reading.
- BICs: GLEIF mapping BIC → LEI, then LEI records (`registeredAs` = Italian tax number) → institution.
  The main BIC is a fully connected BIC, preferably that of the head office (`…XXX`). If GLEIF cannot be reached,
  the BICs of the previous state are kept.
- A run takes about one minute (around 10 MB of downloads plus GLEIF).

### Web interface (GitHub Pages)

`web/` contains a static page with an Austria/Germany switch, search (bank code, BIC, name,
town, LEI; in Austria also further BICs from GLEIF, in Germany also branch BICs and branch names), filters by federal state and sector (Austria),
a detail view with a link to GLEIF or the branch list, and an overview of all changes per country.
A search can be linked directly via `#land=DE&q=…` in the address.

The menu at the very top (IBAN-Prüfung, BIC-Verzeichnis) is shared with the [IBAN-Prüfung](https://github.com/alexanderwendel8/iban-pruefung) (IBAN check):
`web/index.html` includes its `web/menue.js` directly from its site; entries and appearance are maintained only there.
Here only the width is adjusted to the content (`nav.menue ul` in `web/style.css`).

The workflow `.github/workflows/bic-pages.yml` assembles the site and data and publishes them
on GitHub Pages – after every daily update and on every change to the interface, data or code on `main`.
Building and publishing run in separate jobs.

**One-time setup:** Repository → Settings → Pages → „Build and deployment“ → Source: **GitHub Actions**.

If a publication fails (e.g. „No artifacts named github-pages“), **restart** the workflow via
„Run workflow“, not via „Re-run“. Otherwise a re-run finds two packages with the same name and aborts.

View locally:

```sh
python3 build_site.py /tmp/site
python3 -m http.server -d /tmp/site 8000   # dann http://localhost:8000
```

### Running

Automatically every day via GitHub Actions (`.github/workflows/bic-update.yml`), manually via
„Actions → BIC-Verzeichnis aktualisieren → Run workflow“ (BIC-Verzeichnis aktualisieren = update BIC directory) or locally. Every
request to a source is attempted up to five times on temporary errors (timeout, dropped connection, HTTP 5xx or 429),
with pauses of 10, 20, 30 and 40 seconds (`kern.VERSUCHE`, `kern.mit_versuchen`); on other errors (e.g. 404) the
country stops immediately. The Banca Națională a României is queried up to ten times because it often returns error pages.

```sh
python3 update.py                        # alle Länder herunterladen und vergleichen
python3 update.py DE                     # nur Deutschland
python3 update.py AT --input x.csv       # Österreich mit lokaler OeNB-Datei
python3 update.py DE --input a.xml b.xml --today 2026-12-07   # Deutschland: lokale Dateien, Stichtag testen
```

If a source returns significantly fewer entries than before (below 80 %), that country is not adopted, rather than
reporting masses of banks as „entfernt“ (removed). With `--force` the state is adopted anyway.
The countries run independently of each other: if one source fails, the others are still adopted and
published, but the workflow is marked as failed. The exception is a short block by the source (Montenegro, see
above): it only appears as a warning.

---

## Sources and licences

The data come from the central banks and bodies listed below. They permit redistribution but require
**attribution** and in some cases a notice of changes. On the website, the details for the selected country are shown in
the footer, right next to the CSV download.

**When using the API or the CSV files, the attribution must be displayed visibly** – with the wording from
the table for every country whose data are used, and a link to the terms of use, e.g. in the
footer, in the legal notice or directly next to the data displayed. For the further BICs from Austria and for BICs from Italy, Spain, France, Estonia, the Netherlands, Bulgaria, Malta, Greece, Portugal, Ireland, Monaco, San Marino, Andorra, Vatican City and Ukraine (in NL, BG, MT and IE also for the bank codes), the SWIFT notice
(below) is additionally mandatory. The sources accept no liability for accuracy and completeness; the same applies to this
directory.

| Country | Source | Required attribution (exact wording) | Terms |
|---|---|---|---|
| AT | Oesterreichische Nationalbank (CC BY 4.0) | Quelle: Oesterreichische Nationalbank (OeNB), SEPA-Zahlungsverkehrs-Verzeichnis, Lizenz CC BY 4.0. Geändert: Hinweiszeilen entfernt, in UTF-8 umgewandelt. Frühere BICs zusätzlich aus den OeNB-Bankenstammdaten (Historie zu Kreditinstituten, Lizenz CC BY 4.0); geändert: Fusionen und Einbringungen als Paare übertragende/übernehmende Bank ausgewertet. | [Legal notice & liability, section 2.2](https://www.oenb.at/Service/Impressum-und-Haftung.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) |
| DE | Deutsche Bundesbank | Quelle: Deutsche Bundesbank | [Terms of use, section 4](https://www.bundesbank.de/de/startseite/benutzerhinweise/nutzungsbedingungen-fuer-den-allgemeinen-gebrauch-der-website-763554): storing, redistributing and reproducing are free, „Die Informationen dürfen nicht verändert oder verfälscht werden.“ (the information must not be altered or falsified) |
| CH, LI | SIX Interbank Clearing | Quelle: SIX Interbank Clearing, Bank Master. BICs sind Eigentum von S.W.I.F.T. SCRL. | [Record Description](https://www.six-group.com/dam/download/banking-services/interbank-clearing/bc-bank-master/bankmaster-v3.0-record-description-en.pdf): „Information in the Download Bank Master may be used freely.“ |
| IT | Banca d'Italia (Open Data, CC BY 4.0) | Fonte: Banca d'Italia – Albi ed elenchi di vigilanza, Lizenz CC BY 4.0. Geändert: gefiltert, umformatiert, BICs von GLEIF ergänzt. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), datasets on [dati.gov.it](https://www.dati.gov.it) |
| IT, ES, FR, MC, EE, NL, BG, MT, GR, PT, IE, SM, AD, VA, UA (BICs) | SWIFT / GLEIF, BIC/LEI mapping | SWIFT-Hinweis, siehe unten | [License Agreement](https://www.gleif.org/lei-data/lei-mapping/download-bic-to-lei-relationship-files/2017-12-21_annex-2_bic-to-lei-mapping-table-license-agreement_final.pdf) |
| CZ | Česká národní banka | Source: the CNB (Zdroj: ČNB). | [Terms and conditions](https://www.cnb.cz/en/privacy-statement-and-disclaimer/disclaimer-copyright/) |
| SK | Národná banka Slovenska | Zdroj: Národná banka Slovenska. | [Disclaimer](https://nbs.sk/disclaimer-sk/) |
| HU | Magyar Nemzeti Bank | Forrás: Magyar Nemzeti Bank. | [Disclaimer](https://www.mnb.hu/en/the-central-bank/practical-issues/disclaimer) |
| SI | Banka Slovenije | Vir: Banka Slovenije. Geändert: umformatiert, Spalten umbenannt. | [Disclaimer and Copyright](https://www.bsi.si/en/disclaimer-and-copyright) |
| BE | Nationale Bank van België / Banque Nationale de Belgique | Source: National Bank of Belgium (NBB). | [Copyright and use information](https://www.nbb.be/en/disclaimer-and-legal-information/copyright-and-use-information): „may be distributed or reproduced, provided the integrity and accuracy thereof are maintained and the NBB is acknowledged as the source“ |
| FR | ACPR / Banque de France, REGAFI | Source : ACPR – REGAFI, données mises à jour le [Datum]. Geändert: gefiltert, umformatiert, BICs von GLEIF ergänzt. | REGAFI itself states no licence. Basis: French law on the reuse of public information ([CRPA L321-1 ff.](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000031366350/LEGISCTA000031367685/)) and the [legal notices of the Banque de France](https://www.banque-france.fr/fr/infos-legales): „faire clairement apparaître comme source la Banque de France ou l'Autorité de contrôle prudentiel et de résolution ainsi que la date de la dernière mise à jour“, do not falsify the data |
| PL | Narodowy Bank Polski, EWIB | Źródło: Narodowy Bank Polski – EWIB, ewib.nbp.pl (stan na [Datum], Pub.wer.[Nummer]); dane przetworzone. | The NBP states no terms of use for EWIB. Basis: Polish act on open data and the reuse of public sector information ([Dz.U. 2021 poz. 1641](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20210001641)): state the source, as-of date and processing |
| LT | Lietuvos bankas | Šaltinis: Lietuvos bankas. | [Informacijos naudojimo sąlygos](https://www.lb.lt/lt/informacijos-naudojimo-salygos): „prašome kaip šaltinį nurodyti Lietuvos banką“ (please cite Lietuvos bankas as the source) |
| LV | Latvijas Banka | Avots: Latvijas Banka. | No separate terms for the BIC list. The [terms for statistical information](https://www.bank.lv/statistika/informacija-statistikas-lietotajiem/datu-izmantosana) are applied: cite Latvijas Banka as the source, do not falsify the data |
| EE | Finantsinspektsioon | Allikas: Finantsinspektsioon. Geändert: zwei Listen zusammengeführt, BICs von GLEIF ergänzt. | [Veebilehe info ja kasutustingimused](https://www.fi.ee/et/veebilehe-info-ja-kasutustingimused): distribution only with prior permission; use is permitted „ajakirjanduses ja mittetulunduslikel eesmärkidel, kui märgitakse ära informatsiooni allikas“ (in the press and for non-commercial purposes with attribution), changes must be indicated. **Commercial reuse of the Estonian codes only with permission from the Finantsinspektsioon.** |
| NL | European Central Bank (MFI and PSRI lists) | Source: European Central Bank. Geändert: gefiltert; Bankcode und BIC abgeleitet über GLEIF, nicht amtlich. | [Disclaimer](https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html): „users of this website may make free use of the information obtained directly from it … it must appear accurately and the ECB must be cited as the source“; changes must be marked explicitly |
| HR | Hrvatska narodna banka | Izvor: Hrvatska narodna banka. | [Terms of use](https://www.hnb.hr/en/terms-of-use): „permits copying material from its web site under the condition that the CNB is stated as the source … It is not permitted to amend the contents of the material.“ |
| RO | Banca Națională a României | Sursa: Banca Națională a României. Geändert: aus der PDF übertragen, gefiltert. | [Termeni și condiții](https://www.bnr.ro/2281-termeni-si-conditii): „Redistribuirea … este permisă numai cu indicarea sursei“, changes must be marked explicitly |
| CY | Central Bank of Cyprus | Source: Central Bank of Cyprus. Geändert: Tabellen zusammengeführt. | [Terms of use](https://www.centralbank.cy/en/terms-of-use): „users may make free use of information … the CBC must be cited as the source … If the information is modified … this must be stated explicitly“ |
| BG | European Central Bank (MFI list) and Българска народна банка (TARGET/TIPS participants) | Source: European Central Bank; Източник: БНБ. Geändert: gefiltert, zusammengeführt; Bankcode und BIC abgeleitet über GLEIF. | ECB: see NL; [BNB](https://www.bnb.bg/AboutUs/PressOffice/PORightsUsing/index.htm): „разпространявате и възпроизвеждате данни при условие, че посочите източника и не променяте“ (redistribution with source, unchanged) |
| MT, GR, PT, IE | European Central Bank (MFI, PSRI lists) | Source: European Central Bank. Geändert: gefiltert; Bankcode (MT, IE) bzw. BIC abgeleitet über GLEIF. | as for NL |
| MC | ACPR / Banque de France, REGAFI | wie FR | as for FR |
| SM | Banca Centrale della Repubblica di San Marino | Fonte: Banca Centrale della Repubblica di San Marino. Von Hand übernommen, BICs von GLEIF. | No permission for redistribution on the website; the BCSM publishes the register details „ai sensi di legge“. Only the ABI codes of individual institutions are adopted, each with evidence. |
| AD | Andorran Banking | Font: Andorran Banking – Codificació de les oficines bancàries d'Andorra. Nur Bankcodes von Hand übernommen, BICs von GLEIF. | [Legal warning](https://www.andorranbanking.ad/en/footer-links/legal-warning-2/): reproduction and distribution only „with the prior written consent of ANDORRAN BANKING“. Only the four bank codes are adopted as individual facts, each with evidence, not the document. |
| VA | Holy See (official websites with IBAN details) | Bankcode 001 nach IBAN-Angaben des Heiligen Stuhls, von Hand übernommen; BIC von GLEIF. | [Terms of use](https://www.vatican.va/content/vatican/en/legal-notes.html): „The reproduction and collection of Contents for reasons other than personal use is expressly prohibited“. Only the bank code is adopted as an individual fact with a link to the evidence, no content of the pages. |
| ME | Centralna banka Crne Gore | Izvor: Centralna banka Crne Gore – Pregled bankarskih kodova za identifikaciju banaka u RTGS sistemu. Inhalt unverändert; Stand: Datum der Prüfung. | No licence on the website; [Zakon o slobodnom pristupu informacijama](https://www.cbcg.me/slike_i_fajlovi/fajlovi/javnost_rada/informacije/pristup_informacijama/zakon_o_slobodnom_pristupu_informacijama_2025.pdf), Art. 5: „Svako domaće i strano fizičko i pravno lice ima pravo na ponovnu upotrebu informacija“ |
| UA | Національний банк України (open data) | Джерело: Національний банк України, відкриті дані (https://bank.gov.ua/ua/open-data). Geändert: ohne Banken in Liquidation; BICs von GLEIF bzw. den Websites der Banken. | [Відкриті дані](https://bank.gov.ua/ua/open-data): „Будь-яка особа може вільно копіювати, публікувати, поширювати, використовувати, зокрема в комерційних цілях … з обов’язковим посиланням на джерело їх отримання“ |
| MD | Banca Națională a Moldovei | Sursa: Banca Națională a Moldovei, www.bnm.md. Lizenz CC BY 4.0. Geändert: nur Banken mit BIC, BIC aus der Bankenliste zugeordnet. | [Termeni și condiții](https://www.bnm.md/ro/content/termeni-si-conditii-privind-utilizarea-datelor-si-statisticilor-publicate-pe-site-ul-web-al): „date deschise și reutilizabile … sub condițiile licenței internaționale Creative Commons Attribution 4.0 (CC BY 4.0)“ |
| LU | ABBL (Luxembourg Bankers' Association) | Source: ABBL, Luxembourg Register of IBAN-BIC Codes. Mit Link zum Register; Inhalt unverändert, nur in CSV/JSON umgewandelt. | Permission from the ABBL by e-mail of 30 November 2026: redistribution allowed “provided that the data remains unmodified, is kept up to date … and includes the following attribution: ‘Source: ABBL, Luxembourg Register of IBAN-BIC Codes’”, with a link to the register. |
| NO | Bits AS | Kilde: Bits AS – IBAN-BIC Tabell for deltakende banker i NICS. Mit Erlaubnis von Bits AS; nur zur Information, kann einige Tage hinter dem NICS-Register liegen. | No published terms. Permission from Bits AS by e-mail of 30 November 2026: “We have no restrictions for the use that you request” (daily download, publication with attribution, change log, further reuse); no guarantee of technical availability. |
| ES | Banco de España | Fuente: Banco de España. Geändert: gefiltert, umformatiert, BICs von GLEIF ergänzt. | [Aviso legal](https://www.bde.es/wbe/es/pie/aviso-legal/): reproduction permitted if it is done „fielmente, sin manipular ni alterar los contenidos“ and the Banco de España is cited as the source |

**SWIFT notice for the BICs from the GLEIF mapping** (AT: further BICs, IT, ES, FR, MC, EE, NL, BG, MT, GR, PT, IE, SM, AD, VA, UA) (mandatory for every copy, including partial copies; `[Monat Jahr]` = as-of date of the
mapping table used, filled in on the website and in `data/at/`, `data/it/`, `data/es/`, `data/fr/`, `data/ee/`, `data/nl/`, `data/bg/`, `data/mt/`, `data/gr/`, `data/pt/`, `data/ie/`, `data/mc/`, `data/sm/`, `data/ad/`, `data/va/` and `data/ua/HINWEIS-BIC.txt` respectively):

> SWIFT © and database rights [Monat Jahr]. All rights reserved. This Mapping Table has been developed by SWIFT. Any use
> of the Mapping Table, in whole or in part, is subject to the BIC/LEI Mapping Table License Agreement as published with
> the Mapping Table available on GLEIF's website. The Mapping Table is updated monthly. For the latest BIC information and
> updates, always refer to www.swift.com/bic .

The LEI data from GLEIF (for matching via the tax number in Italy and Spain, and via the LEI in Spain and France) are available under
[CC0](https://www.gleif.org/en/meta/lei-data-terms-of-use).

**Unaltered originals:** the Deutsche Bundesbank, ČNB, NBS and MNB only permit redistribution without changes to the
content; the NBB requires that completeness and accuracy are preserved. The directory does not change the details, but it does reformat or restructure them (column names, „ja“/„nein“ (yes/no)
instead of „A“ or „x“, addresses split into fields, in Germany additional entries as branches and without
change indicator). The original files are therefore included unaltered: `data/de/original-bundesbank.xml` (the
bank code file currently in force), `data/cz/original-cnb.csv`, `data/sk/original-nbs.csv`, `data/hu/original-mnb.xlsx`,
`data/be/original-nbb.xlsx`,
`data/lt/original-lb.csv`, `data/hr/original-hnb.xlsx`, `data/ro/original-bnr.pdf`,
`data/cy/original-cbc.xlsx` – linked on
the website as „Originaldatei“ (original file). The Banco de España also requires reproduction without changes to the
content; its original file, new every day, is linked on the website directly at the Banco de España, as are the
original data of REGAFI (France), EWIB (Poland) and the `.xls` file of Latvijas Banka.

**Flags** of the country selector: [flag-icons](https://github.com/lipis/flag-icons) 7.6.0, © 2013 Panayiotis Lipiridis,
MIT licence (`web/flaggen/LICENSE`).

**Logos** of the central banks are not used; their use requires permission from every source.

**France and Poland** have no explicit terms of use for these data; redistribution is based on
the statutory rules on the reuse of public information. No written confirmation from the ACPR or the
NBP has been obtained.

Terms of use last reviewed: 27.11.2026. This is not legal advice.
