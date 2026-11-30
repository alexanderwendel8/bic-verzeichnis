# Hinweise für Claude Code

## README und Changelog in zwei Sprachen

- `README.md` (Deutsch) und `README.en.md` (Englisch) sind zwei Fassungen desselben Inhalts, ebenso
  `CHANGELOG.md` und `CHANGELOG.en.md`. **Jede Änderung an der
  einen wird im selben Commit auch in der anderen gemacht**, Abschnitt für Abschnitt in derselben Reihenfolge.
- Gleicher Aufbau: dieselben Überschriften, Listen, Tabellenzeilen und Code-Blöcke. Die Prüfung
  `.github/workflows/readme-sync.yml` schlägt im Pull Request fehl, wenn nur eine Datei eines Paares geändert wurde oder Anzahl
  der Überschriften, Tabellenzeilen, Code-Blöcke oder Listenpunkte abweicht.
- In der englischen Fassung bleiben unverändert: Code, URLs, Pfade, API-Feldnamen (sie sind absichtlich deutsch),
  Zitate aus Nutzungsbedingungen in Originalsprache und die Quellenangaben, die Website und API ausgeben.
- Bei Abweichungen gilt die deutsche Fassung.

## Changelog

- Jeder Pull Request, der Länder, Quellen, Website, API oder Werkzeuge ändert, ergänzt `CHANGELOG.md` und
  `CHANGELOG.en.md`: Eintrag unter dem Datum des Merges (jüngstes oben), Abschnitte „Neu“ / „Geändert“ / „Behoben“
  bzw. „Added“ / „Changed“ / „Fixed“, mit PR-Nummer, sobald sie bekannt ist. Änderungen an den Daten gehören nicht
  hinein (die stehen in `changes/`).

## Sprache

- Antworten und Commit-Nachrichten auf Deutsch; englische Fachbegriffe sind in Ordnung.
