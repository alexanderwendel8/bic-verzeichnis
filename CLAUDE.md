# Hinweise für Claude Code

## README in zwei Sprachen

- `README.md` (Deutsch) und `README.en.md` (Englisch) sind zwei Fassungen desselben Inhalts. **Jede Änderung an der
  einen wird im selben Commit auch in der anderen gemacht**, Abschnitt für Abschnitt in derselben Reihenfolge.
- Gleicher Aufbau: dieselben Überschriften, Listen, Tabellenzeilen und Code-Blöcke. Die Prüfung
  `.github/workflows/readme-sync.yml` schlägt im Pull Request fehl, wenn nur eine Datei geändert wurde oder Anzahl der
  Überschriften, Tabellenzeilen oder Code-Blöcke abweicht.
- In der englischen Fassung bleiben unverändert: Code, URLs, Pfade, API-Feldnamen (sie sind absichtlich deutsch),
  Zitate aus Nutzungsbedingungen in Originalsprache und die Quellenangaben, die Website und API ausgeben.
- Bei Abweichungen gilt die deutsche Fassung.

## Sprache

- Antworten und Commit-Nachrichten auf Deutsch; englische Fachbegriffe sind in Ordnung.
