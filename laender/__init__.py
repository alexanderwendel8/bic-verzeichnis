"""Alle unterstützten Länder. Ein neues Land = ein Modul in diesem Ordner + ein Eintrag hier.

Jedes Land-Modul stellt bereit:
  CODE, NAME            Ländercode (ISO, Großbuchstaben) und Anzeigename
  BLZ_STELLEN           Stellen der Bankleitzahl in der IBAN, falls kürzere Schreibweisen
                        zusätzlich abrufbar sein sollen (sonst None)
  QUELLE                dict mit name, kurz, url, bedingungen
  laden(args, alte_meta) -> kern.Stand
  api_eintrag(zeile, filialen, meta, entfernt) -> dict   (mit Platzhaltern status / entfernt_am)
  WEB                   Einstellungen für die Webseite (Suche, Filter, Detailfelder …)
  stand_text(meta)      kurzer Text zur verwendeten Quelldatei (oder "")
Optional:
  zusatz_eintraege(eintraege, meta) -> dict   weitere API-Einträge, z. B. überführte Bankleitzahlen
  zusatz_hinweis(meta) -> str                 weiterer Pflichthinweis, z. B. SWIFT-Hinweis für BICs von GLEIF
  quellen_hinweis(meta) -> str                Quellenangabe mit Stand der Daten (statt QUELLE["hinweis"])
  ORIGINAL                                    Name der unverändert beigelegten Originaldatei in data/<land>/
  ORIGINAL_URL                                stattdessen Link zur Originaldatei bei der Quelle
  original_url(meta) -> str                   dasselbe, wenn der Link je Version wechselt
"""

from laender import ad, at, be, bg, ch, cy, cz, de, ee, es, fr, gr, hr, hu, ie, it, li, lt, lu, lv, mc, md, me, mt, nl, no, pl, pt, ro, si, sk, sm, ua, va

_ALLE = (ad, at, be, bg, ch, cy, cz, de, ee, es, fr, gr, hr, hu, ie, it, li, lt, lu, lv, mc, md, me, mt, nl, no, pl, pt, ro, si, sk, sm, ua, va)


def _sortierung(m) -> tuple:
    """Österreich zuerst, die übrigen alphabetisch nach deutschem Namen (Umlaute wie Grundbuchstaben)."""
    name = m.NAME.translate(str.maketrans("ÄÖÜäöü", "AOUaou"))
    return (m.CODE != "AT", name.casefold())


# Reihenfolge = Reihenfolge der Länderauswahl auf der Webseite und der Abarbeitung in update.py
LAENDER = {m.CODE: m for m in sorted(_ALLE, key=_sortierung)}
# Monaco übernimmt seine Einträge aus dem französischen Stand desselben Laufs
assert list(LAENDER).index("FR") < list(LAENDER).index("MC"), "Frankreich muss vor Monaco verarbeitet werden"
