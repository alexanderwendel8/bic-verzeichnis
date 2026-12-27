**Deutsch** · [English](CHANGELOG.en.md)

# Änderungen am Projekt

Neue Länder, Quellen, Website und API, nach Datum (jüngste zuerst), mit Verweis auf den Pull Request. Änderungen an
den **Daten** (neue, geänderte, entfernte Bankleitzahlen) stehen nicht hier, sondern je Land unter `changes/<land>/`
und auf der Website im Reiter „Änderungen“.

## 2026-12-27

### Behoben

- Montenegro: Jede Antwort der CBCG ohne die Tabelle und ohne Bezug zur CBCG gilt als Sperre, unabhängig von der Größe (am 26.12.2026 lieferte die Web-Firewall eine 45 KB große Seite ohne Titel, der Lauf brach ab); solche Antworten legt der Lauf 14 Tage lang als Artefakt `diagnose` ab (#47)

## 2026-12-24

### Behoben

- Moldau: Die neue Fassung der BNM-Liste (`Lista iban SAPI - ro_0.pdf`, seit 22.12.2026) speichert ihre Objekte in einem Objekt-Stream; `laender/_pdf.py` liest jetzt Objekt-Streams, gespiegelte Textmatrizen und leicht versetzte Grundlinien einer Tabellenzeile. Der tägliche Lauf brach seit dem 22.12.2026 ab. Abstände um „B.C.“ und „S.A.“ in den Banknamen werden vereinheitlicht (#46)
- Montenegro: Liefert die CBCG statt der RTGS-Seite eine andere kurze Seite ohne Bezug zur CBCG (zwischen 18. und 23.12.2026), gilt das wie „Request Rejected“ als Sperre: Der letzte Stand bleibt, der Lauf meldet nur eine Warnung; die Fehlermeldung nennt Größe und Titel der Antwort (#46)

## 2026-12-17

### Neu

- Österreich: frühere BICs aus den Fusionen und Einbringungen der Bankenstammdaten der OeNB ab 2016 (`data/at/fusionen.csv`), Fusionsketten bis zum heutigen Nachfolger verfolgt; `fruehere_bics` wächst von 20 auf 256 BICs, neue Felder `bankleitzahl`, `ueber` und `quelle`; die Abfrage über den BIC findet diese BICs (z. B. `RZOOAT2L129` → Raiffeisenbank Wels); Hinweis zur Gültigkeit alter BICs und zur IBAN in der Detailansicht (#45)

### Geändert

- Österreich: Die von Hand gepflegte Liste `laender/at_fruehere_bics.csv` wird bei jedem Lauf gegen die Fusionen der OeNB geprüft; BICs aus diesen Fusionen gelten nicht mehr als Kandidaten in `data/at/bic-kandidaten.csv` (#45)

## 2026-12-16

### Neu

- Österreich: weitere BICs der Banken aus der BIC/LEI-Zuordnung von GLEIF, verknüpft über den LEI (z. B. Filial-BICs und BICs übernommener Banken wie `RLNWATWWASC`), in `data/at/weitere-bics.csv`, im API-Feld `weitere_bics`, in der Suche und in der Abfrage über den BIC; SWIFT-Hinweis auf der Website und in `data/at/HINWEIS-BIC.txt` (#42)
- Österreich: frühere BICs mit Nachfolger, Ereignis, Datum und Beleg (von Hand gepflegte Liste `laender/at_fruehere_bics.csv`, Startbestand 20 BICs, z. B. `KRECAT2G` → Steiermärkische Sparkasse); im API-Feld `fruehere_bics`, in der Suche (auch nach früheren Banknamen), in der Detailansicht und in der Abfrage über den BIC (`gefunden_in: "fruehere_bics"`, Angaben unter `frueherer_bic`) (#44)
- Österreich: verschwundene BICs erkennen – jeder Lauf vergleicht die österreichischen BICs der BIC/LEI-Zuordnung mit dem letzten Stand (`data/at/gleif-bics.csv`); noch nicht erfasste BICs landen in `data/at/bic-kandidaten.csv` und als Warnung im Protokoll (#44)

### Behoben

- Montenegro: Eine Sperre durch die Web-Firewall der CBCG macht den Lauf nicht mehr rot; der letzte Stand bleibt, der Beginn der Sperre steht in `data/me/meta.json` und auf der Webseite, als Fehler gilt erst eine Sperre von mehr als 14 Tagen (#44)
- Montenegro: Die Web-Firewall der CBCG lehnt seit dem 16.12.2026 nachmittags automatische Abrufe ab (Sperrseite „Request Rejected“ statt der RTGS-Seite). Die Sperre wird jetzt erkannt und klar gemeldet, statt eine geänderte Seite zu vermuten; drei Versuche mit Pause, der letzte Stand bleibt erhalten (#43)

## 2026-12-14

### Neu

- API: Abfrage über den BIC (`/api/v1/bic/{bic}.json`), liefert alle Einträge mit diesem BIC aus allen Ländern (#40)

### Geändert

- Website, API und README: Adressen auf die eigene Domain `https://bic-verzeichnis.wendel.co.at` umgestellt (die alte Adresse unter github.io leitet weiter); Menü der IBAN-Prüfung von `https://iban-pruefung.wendel.co.at` geladen (#41)

## 2026-12-11

### Geändert

- Alle Länder: bis zu fünf Abrufversuche je Anfrage bei vorübergehenden Fehlern, zentral in `kern.py` (vorher nur einzelne Länder mit vier Versuchen) (#39)

### Behoben

- Kroatien: mehrere BICs in einer Zelle der HNB-Liste (HPB nach Übernahme der Croatia banka); der tägliche Lauf brach seit dem 07.12.2026 ab (#39)

## 2026-12-03

### Neu

- Ukraine: Bankcodes aus den offenen Daten der Національний банк України; BICs über GLEIF und von den Websites der Banken (#38)

## 2026-12-02

### Neu

- Montenegro: Bankcodes und BICs der Centralna banka Crne Gore (#37)
- Moldau: IBAN-Kennungen der Banca Națională a Moldovei, Banken mit BIC (#37)

### Geändert

- PDF-Leser (`laender/_pdf.py`): auch PDFs aus Cairo (relative Textpositionen, Streams ohne Zeilenumbruch) (#37)

## 2026-11-30

### Neu

- Luxemburg: Luxembourg Register of IBAN-BIC Codes der ABBL, mit Erlaubnis der ABBL (#36)
- Norwegen: Bankcodes und BICs von Bits AS (Teilnehmer am Clearing NICS), mit Erlaubnis von Bits AS (#33)
- Andorra und Vatikanstadt: kleine Listen von Hand mit Beleg je Eintrag, BICs über GLEIF (#27)
- Vorschaubild beim Teilen des Links (Open Graph) und Skript `werkzeuge/vorschau.py` zum Neuerzeugen (#32)
- README auf Englisch (`README.en.md`) und Regel, beide Fassungen gemeinsam zu pflegen, mit Prüfung im Pull Request (#31)
- Dieses Changelog auf Deutsch und Englisch (#33)

### Geändert

- Länderauswahl: Österreich zuerst, die übrigen Länder alphabetisch (#35)
- Fußzeile: Link zum Changelog (#34)
- Kopf: Favicon vor der Überschrift, Länderauswahl nach der Überschrift (#30)
- Fußbereich: „Alle Quellen“ als Überschrift wie in der IBAN-Prüfung (#28), Flaggen-Hinweis in die Quellenliste
  verschoben (#29)

## 2026-11-29

### Neu

- Portugal und Irland: abgeleitet aus Listen der EZB und GLEIF (#20)
- Monaco (aus REGAFI) und San Marino (Liste von Hand nach dem Register der BCSM) (#21)
- Gemeinsames Menü mit der IBAN-Prüfung, Länderauswahl als Aufklappmenü (#22)
- Echte Flaggen als SVG in der Länderauswahl (#23)

### Geändert

- Quellen und rechtliche Hinweise klar vom Inhalt getrennt, kleinere Schrift (#24)
- Slowenien: Link zu den Nutzungsbedingungen auf `www.bsi.si` (#25)

### Behoben

- Kroatien: bis zu vier Abrufversuche, wenn der Server der HNB nicht rechtzeitig antwortet (#26)

## 2026-11-28

### Neu

- Frankreich (REGAFI) und Polen (EWIB der NBP) (#14)
- Litauen und Lettland (#15)
- Estland: Bankcodes der Finantsinspektsioon, BICs über GLEIF (#16)
- Niederlande: abgeleitet aus Listen der EZB und GLEIF (#17)
- Kroatien und Rumänien (#18)
- Zypern, Bulgarien, Malta und Griechenland (#19)

## 2026-11-27

### Neu

- Statische JSON-API: Bankdaten je Land und Bankleitzahl (#4)
- Deutschland: Bankleitzahlendatei der Bundesbank (#5)
- Länder-Module; Schweiz, Liechtenstein, Tschechien und Slowakei (#7)
- Ungarn und Slowenien (#9)
- Italien: Register der Banca d'Italia, BICs über GLEIF (#10)
- Belgien und Spanien (#13)

### Geändert

- Quellenangaben und Lizenzhinweise nach den Nutzungsbedingungen jeder Quelle (#11, #12)
- README: Schweizer Beispiel mit echter IID (#8)

### Behoben

- Veröffentlichung auf GitHub Pages: Bauen und Veröffentlichen in getrennten Jobs (#6)

## 2026-11-26

### Neu

- Projekt aus dem Repository „tools“ übernommen: österreichisches SEPA-Zahlungsverkehrs-Verzeichnis der OeNB,
  täglicher Abgleich mit Änderungsprotokoll, Weboberfläche (#1)
- Weboberfläche: Autor, README-Link und CSV-Download (#2)
- README mit leicht verständlicher Einleitung (#3)
