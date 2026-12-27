[Deutsch](CHANGELOG.md) · **English**

# Project changelog

New countries, sources, website and API, by date (most recent first), with a reference to the pull request. Changes
to the **data** (new, changed, removed bank codes) are not listed here; they are in `changes/<land>/` per country
and on the website in the „Änderungen“ (changes) tab.

## 2026-12-27

### Fixed

- Montenegro: any CBCG response without the table and unrelated to the CBCG counts as a block, whatever its size (on 26 December 2026 the web firewall returned a 45 KB page without a title and the run failed); the run keeps such responses for 14 days as the artifact `diagnose` (#47)

## 2026-12-24

### Fixed

- Moldova: the new version of the BNM list (`Lista iban SAPI - ro_0.pdf`, since 22 December 2026) stores its objects in an object stream; `laender/_pdf.py` now reads object streams, mirrored text matrices and slightly offset baselines within a table row. The daily run had been failing since 22 December 2026. Spacing around „B.C.“ and „S.A.“ in bank names is normalised (#46)
- Montenegro: if the CBCG returns another short page unrelated to the CBCG instead of the RTGS page (between 18 and 23 December 2026), this counts as a block like “Request Rejected”: the last state is kept and the run only reports a warning; the error message gives size and title of the response (#46)

## 2026-12-17

### Added

- Austria: former BICs from the mergers and transfers in the OeNB bank master data since 2016 (`data/at/fusionen.csv`), merger chains followed to today's successor; `fruehere_bics` grows from 20 to 256 BICs, new fields `bankleitzahl`, `ueber` and `quelle`; the lookup by BIC finds these BICs (e.g. `RZOOAT2L129` → Raiffeisenbank Wels); note on the validity of old BICs and on the IBAN in the detail view (#45)

### Changed

- Austria: the hand-maintained list `laender/at_fruehere_bics.csv` is checked against the OeNB mergers on every run; BICs from these mergers no longer count as candidates in `data/at/bic-kandidaten.csv` (#45)

## 2026-12-16

### Added

- Austria: further BICs of the banks from the GLEIF BIC/LEI mapping, linked via the LEI (e.g. branch BICs and BICs of banks taken over such as `RLNWATWWASC`), in `data/at/weitere-bics.csv`, in the API field `weitere_bics`, in the search and in the lookup by BIC; SWIFT notice on the website and in `data/at/HINWEIS-BIC.txt` (#42)
- Austria: former BICs with successor, event, date and source (hand-maintained list `laender/at_fruehere_bics.csv`, initially 20 BICs, e.g. `KRECAT2G` → Steiermärkische Sparkasse); in the API field `fruehere_bics`, in the search (also by former bank names), in the detail view and in the lookup by BIC (`gefunden_in: "fruehere_bics"`, details under `frueherer_bic`) (#44)
- Austria: detect BICs that disappear – every run compares the Austrian BICs of the BIC/LEI mapping with the last state (`data/at/gleif-bics.csv`); BICs not yet listed go to `data/at/bic-kandidaten.csv` and appear as a warning in the log (#44)

### Fixed

- Montenegro: a block by the CBCG web firewall no longer turns the run red; the last state is kept, the start of the block is recorded in `data/me/meta.json` and on the website, only a block of more than 14 days counts as a failure (#44)
- Montenegro: since the afternoon of 2026-12-16 the CBCG web firewall rejects automated requests (block page “Request Rejected” instead of the RTGS page). The block is now detected and reported clearly instead of assuming a changed page; three attempts with a pause, the last state is kept (#43)

## 2026-12-14

### Added

- API: lookup by BIC (`/api/v1/bic/{bic}.json`), returns all entries with this BIC from all countries (#40)

### Changed

- Website, API and README: addresses switched to the own domain `https://bic-verzeichnis.wendel.co.at` (the old github.io address redirects); IBAN check menu loaded from `https://iban-pruefung.wendel.co.at` (#41)

## 2026-12-11

### Changed

- All countries: up to five attempts per request on temporary errors, centrally in `kern.py` (previously only some countries with four attempts) (#39)

### Fixed

- Croatia: several BICs in one cell of the HNB list (HPB after taking over Croatia banka); the daily run had been failing since 7 December 2026 (#39)

## 2026-12-03

### Added

- Ukraine: bank codes from the open data of the Національний банк України; BICs via GLEIF and from the banks' websites (#38)

## 2026-12-02

### Added

- Montenegro: bank codes and BICs of the Centralna banka Crne Gore (#37)
- Moldova: IBAN identifiers of the Banca Națională a Moldovei, banks with BIC (#37)

### Changed

- PDF reader (`laender/_pdf.py`): also PDFs from Cairo (relative text positions, streams without line break) (#37)

## 2026-11-30

### Added

- Luxembourg: Luxembourg Register of IBAN-BIC Codes of the ABBL, with permission from the ABBL (#36)
- Norway: bank codes and BICs from Bits AS (participants in the NICS clearing), with permission from Bits AS (#33)
- Andorra and Vatican City: small hand-maintained lists with evidence per entry, BICs via GLEIF (#27)
- Preview image when the link is shared (Open Graph) and script `werkzeuge/vorschau.py` to regenerate it (#32)
- English README (`README.en.md`) and rule to keep both versions in sync, checked in every pull request (#31)
- This changelog in German and English (#33)

### Changed

- Country selector: Austria first, the other countries in alphabetical order (#35)
- Footer: link to the changelog (#34)
- Header: favicon before the title, country selector after the title (#30)
- Footer: „Alle Quellen“ (all sources) as a heading like in the IBAN check (#28), flag credit moved into the list of
  sources (#29)

## 2026-11-29

### Added

- Portugal and Ireland: derived from ECB lists and GLEIF (#20)
- Monaco (from REGAFI) and San Marino (hand-maintained list based on the BCSM register) (#21)
- Shared menu with the IBAN check, country selector as a drop-down menu (#22)
- Real SVG flags in the country selector (#23)

### Changed

- Sources and legal notices clearly separated from the content, smaller font (#24)
- Slovenia: link to the terms of use on `www.bsi.si` (#25)

### Fixed

- Croatia: up to four download attempts when the HNB server does not respond in time (#26)

## 2026-11-28

### Added

- France (REGAFI) and Poland (EWIB of the NBP) (#14)
- Lithuania and Latvia (#15)
- Estonia: bank codes of the Finantsinspektsioon, BICs via GLEIF (#16)
- Netherlands: derived from ECB lists and GLEIF (#17)
- Croatia and Romania (#18)
- Cyprus, Bulgaria, Malta and Greece (#19)

## 2026-11-27

### Added

- Static JSON API: bank data per country and bank code (#4)
- Germany: bank code file of the Deutsche Bundesbank (#5)
- Country modules; Switzerland, Liechtenstein, Czech Republic and Slovakia (#7)
- Hungary and Slovenia (#9)
- Italy: register of the Banca d'Italia, BICs via GLEIF (#10)
- Belgium and Spain (#13)

### Changed

- Attributions and licence notices according to each source's terms of use (#11, #12)
- README: Swiss example with a real IID (#8)

### Fixed

- Publishing on GitHub Pages: build and deploy in separate jobs (#6)

## 2026-11-26

### Added

- Project taken over from the “tools” repository: Austrian SEPA payment directory of the OeNB, daily comparison with
  change log, web interface (#1)
- Web interface: author, README link and CSV download (#2)
- README with an easy-to-understand introduction (#3)
