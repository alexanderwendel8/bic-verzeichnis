"""San Marino – von Hand gepflegte Liste nach dem Register der Banca Centrale della Repubblica di San Marino (BCSM).

- Die IBAN-Stellen 6–10 (nach der Kontrollziffer CIN an Stelle 5) sind der fünfstellige ABI-Code, die Stellen 11–15
  der CAB-Code der Filiale – wie in Italien.
- Die BCSM führt die ABI-Codes im „Registro dei soggetti autorizzati“ (Detailseite je Institut, „Codice ABI“).
  Eine Datei oder Schnittstelle gibt es nicht, und die Website ist urheberrechtlich geschützt; deshalb wird
  keine automatische Kopie gezogen, sondern eine kleine Liste von Hand gepflegt (laender/sm_banken.csv), mit der
  Detailseite der BCSM als Beleg je Eintrag.
- BICs stammen aus der BIC/LEI-Zuordnung von GLEIF; zugeordnet über den „Codice Operatore Economico“, den GLEIF
  als Registernummer führt.
- Die Liste ist klein (4 Banken, 3 Zahlungs- und E-Geld-Institute) und ändert sich selten; neue Einträge nur mit
  Beleg. Für die BICs gilt der SWIFT-Hinweis der GLEIF-Zuordnung.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from kern import SCHLUESSEL, Stand, leer
from laender import _gleif

CODE = "SM"
NAME = "San Marino"
BLZ_STELLEN = None
SEITE = "https://www.bcsm.sm/registro-soggetti-autorizzati-imprese-finanziarie-sammarinesi"
LISTE = Path(__file__).with_name("sm_banken.csv")
QUELLE = {
    "name": "Banca Centrale della Repubblica di San Marino – Registro dei soggetti autorizzati (von Hand übernommen; BIC: GLEIF)",
    "kurz": "BCSM",
    "url": SEITE,
    "bedingungen": "https://www.bcsm.sm/note-legali",
    "hinweis": "Fonte: Banca Centrale della Repubblica di San Marino – Registro dei soggetti autorizzati (Codice ABI), "
               "von Hand übernommen mit Beleg je Eintrag; BICs nicht von der BCSM, sondern aus der BIC/LEI-Zuordnung von "
               "GLEIF. Nicht amtlich zusammengestellt.",
}
SPALTEN = ["Bankleitzahl", "BIC", "Bankenname", "Art", "Codice Operatore Economico", "LEI", "Hinweis", "Beleg", "Geprüft am"]


def laden(args, alte_meta: dict) -> Stand:
    with LISTE.open(encoding="utf-8", newline="") as f:
        zeilen = [{k: (v or "").strip() for k, v in z.items()} for z in csv.DictReader(f, delimiter=";")]
    banken = {}
    for z in zeilen:
        if not re.fullmatch(r"\d{5}", z["Bankleitzahl"]) or (z["BIC"] and not re.fullmatch(r"[A-Z0-9]{8}([A-Z0-9]{3})?", z["BIC"])):
            raise RuntimeError(f"ungültige Zeile in {LISTE.name}: {z}")
        if z["Bankleitzahl"] in banken:
            raise RuntimeError(f"ABI {z['Bankleitzahl']} mehrfach in {LISTE.name}")
        banken[z["Bankleitzahl"]] = {s: z.get("Institut" if s == "Bankenname" else s, "") for s in SPALTEN}
    _, tabelle, _ = _gleif.zuordnung()
    print(f"[{CODE}] Liste von Hand: {len(banken)} ABI-Codes, {sum(1 for z in banken.values() if z['BIC'])} mit BIC")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={"Quelle": SEITE, "GLEIF-Tabelle": tabelle},
                 dateien={"HINWEIS-BIC.txt": _gleif.hinweis_datei(tabelle, QUELLE["hinweis"])})


# ---------------------------------------------------------------- API

def api_eintrag(z: dict, filialen: list, meta: dict, entfernt: bool) -> dict:
    g = lambda s: leer(z.get(s))
    return {
        "land": CODE,
        "bankleitzahl": g("Bankleitzahl"),
        "bic": g("BIC"),
        "name": g("Bankenname"),
        "status": None,
        "entfernt_am": None,
        "bic_quelle": "GLEIF" if g("BIC") else None,
        "art": g("Art"),
        "codice_operatore_economico": g("Codice Operatore Economico"),
        "lei": g("LEI"),
        "hinweis": g("Hinweis"),
        "beleg": g("Beleg"),
    }


# ---------------------------------------------------------------- Webseite

WEB = {
    "suche_platzhalter": "ABI-Code (5-stellig), BIC oder Name …",
    "suche": ["bankleitzahl", "bic", "name", "lei"],
    "filter": [],
    "spalte5": {"titel": "Art", "feld": "art"},
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Von Hand gepflegte Liste nach dem Register der Banca Centrale della Repubblica di San Marino; "
                           "ABI-Code an den IBAN-Stellen 6–10.",
    "details": [
        ["ABI-Code", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"], ["BIC-Quelle", "bic_quelle"],
        ["Art", "art"], ["Hinweis", "hinweis"], ["Codice Operatore Economico", "codice_operatore_economico"],
        ["LEI", "lei", "lei"], ["Beleg", "beleg"],
    ],
}


def stand_text(meta: dict) -> str:
    return "von Hand gepflegt nach dem Register der BCSM"


def zusatz_hinweis(meta: dict) -> str:
    return _gleif.swift_hinweis(meta.get("GLEIF-Tabelle"))
