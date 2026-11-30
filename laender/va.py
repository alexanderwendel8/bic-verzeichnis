"""Vatikanstadt – ein Eintrag von Hand: das Istituto per le Opere di Religione (IOR).

- Die IBAN-Stellen 5–7 sind der dreistellige Bankcode. Einziges Institut ist das IOR; alle vatikanischen IBANs
  tragen den Code 001.
- Eine Liste gibt es nicht. Beleg sind IBANs der Form „VA.. 001 …“ mit dem BIC IOPRVAVX, die offizielle Seiten
  des Heiligen Stuhls veröffentlichen (Petersbasilika, Biblioteca Apostolica Vaticana). Kontonummern daraus werden
  nicht übernommen, nur der Bankcode (laender/va_banken.csv).
- Das Musterbeispiel im IBAN-Register von SWIFT ist kein Beleg und wird nicht verwendet.
- BIC aus der BIC/LEI-Zuordnung von GLEIF (SWIFT-Hinweis).
"""

from __future__ import annotations

from pathlib import Path

from laender import _gleif, _handliste

CODE = "VA"
NAME = "Vatikanstadt"
BLZ_STELLEN = None
SEITE = "https://www.basilicasanpietro.va/en/donate"
LISTE = Path(__file__).with_name("va_banken.csv")
QUELLE = {
    "name": "Heiliger Stuhl – IBAN-Angaben auf offiziellen Seiten (Bankcode von Hand übernommen; BIC: GLEIF)",
    "kurz": "Heiliger Stuhl",
    "url": SEITE,
    "bedingungen": "https://www.vatican.va/content/vatican/en/legal-notes.html",
    "hinweis": "Bankcode 001 des Istituto per le Opere di Religione nach IBAN-Angaben auf offiziellen Seiten des "
               "Heiligen Stuhls (u. a. Petersbasilika, Biblioteca Apostolica Vaticana), von Hand übernommen; BIC aus "
               "der BIC/LEI-Zuordnung von GLEIF. Nicht amtlich zusammengestellt.",
}
SPALTEN = _handliste.SPALTEN


def laden(args, alte_meta: dict):
    return _handliste.laden(CODE, LISTE, r"\d{3}", QUELLE["hinweis"], args, {"Quelle": SEITE})


def api_eintrag(z: dict, filialen: list, meta: dict, entfernt: bool) -> dict:
    return _handliste.api_eintrag(CODE, z)


WEB = _handliste.web(
    "Bankcode (3-stellig), BIC oder Name …",
    "Ein Eintrag von Hand: Bankcode 001 des IOR an den IBAN-Stellen 5–7, belegt durch IBANs auf offiziellen "
    "Seiten des Heiligen Stuhls.")


def stand_text(meta: dict) -> str:
    return "von Hand gepflegt nach IBAN-Angaben des Heiligen Stuhls"


def zusatz_hinweis(meta: dict) -> str:
    return _gleif.swift_hinweis(meta.get("GLEIF-Tabelle"))
