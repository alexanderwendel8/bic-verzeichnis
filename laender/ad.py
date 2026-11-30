"""Andorra – von Hand gepflegte Liste der Bankcodes, Beleg: Codierung der Bankfilialen von Andorran Banking.

- Die IBAN-Stellen 5–8 sind der vierstellige Bankcode („Entitat“), die Stellen 9–12 der Filialcode („Oficina“).
- Die Codes vergibt der Bankenverband Andorran Banking (ABA) und veröffentlicht sie jährlich als PDF
  („Codificació de les oficines bancàries d'Andorra – Format IBAN“). Die Bedingungen der ABA verbieten jede
  Vervielfältigung ohne schriftliche Zustimmung; deshalb wird das PDF weder geladen noch gespiegelt. Übernommen
  werden nur die vier Bankcodes als einzelne Angaben, je mit Beleg (laender/ad_banken.csv); die Filialliste
  (Adressen, Telefonnummern) nicht.
- Banken laut Aufsicht AFA: Andbank, Creand Crèdit Andorrà, MoraBanc. Der Code 0008 stammt von der früheren
  BancSabadell d'Andorra und wird heute unter MoraBanc geführt; für ihn ist kein eigener BIC belegt.
- BICs aus der BIC/LEI-Zuordnung von GLEIF (SWIFT-Hinweis). Neue Einträge nur mit Beleg; das PDF der ABA
  erscheint jährlich (zuletzt April 2026) und sollte einmal im Jahr von Hand abgeglichen werden.
"""

from __future__ import annotations

from pathlib import Path

from laender import _gleif, _handliste

CODE = "AD"
NAME = "Andorra"
BLZ_STELLEN = None
SEITE = "https://www.andorranbanking.ad/wp-content/uploads/2026/04/Codificacio-oficines-bancaries-CAT-2026.pdf"
LISTE = Path(__file__).with_name("ad_banken.csv")
QUELLE = {
    "name": "Andorran Banking – Codificació de les oficines bancàries d'Andorra (Bankcodes von Hand übernommen; BIC: GLEIF)",
    "kurz": "Andorran Banking",
    "url": SEITE,
    "bedingungen": "https://www.andorranbanking.ad/en/footer-links/legal-warning-2/",
    "hinweis": "Font: Andorran Banking – Codificació de les oficines bancàries d'Andorra, Format IBAN (2026). Nur die "
               "Bankcodes von Hand übernommen, mit Beleg je Eintrag, ohne Filialliste; BICs nicht von Andorran Banking, "
               "sondern aus der BIC/LEI-Zuordnung von GLEIF. Nicht amtlich zusammengestellt.",
}
SPALTEN = _handliste.SPALTEN


def laden(args, alte_meta: dict):
    return _handliste.laden(CODE, LISTE, r"\d{4}", QUELLE["hinweis"], args, {"Quelle": SEITE})


def api_eintrag(z: dict, filialen: list, meta: dict, entfernt: bool) -> dict:
    return _handliste.api_eintrag(CODE, z)


WEB = _handliste.web(
    "Bankcode (4-stellig), BIC oder Name …",
    "Von Hand gepflegte Liste nach der Codierung von Andorran Banking; Bankcode an den IBAN-Stellen 5–8, "
    "Filialcodes (Stellen 9–12) nicht enthalten.")


def stand_text(meta: dict) -> str:
    return "von Hand gepflegt nach der Codierung von Andorran Banking (2026)"


def zusatz_hinweis(meta: dict) -> str:
    return _gleif.swift_hinweis(meta.get("GLEIF-Tabelle"))
