"""Gemeinsame Hilfen für Länder mit einer von Hand gepflegten Liste (Andorra, Vatikan).

Die Liste (CSV, Trennzeichen „;“) hat mindestens die Spalten Bankleitzahl, BIC, Bankenname, Art, LEI, Hinweis,
Beleg und Geprüft am. Jede Zeile braucht einen öffentlichen Beleg für den Bankcode. BICs stammen aus der
BIC/LEI-Zuordnung von GLEIF; beim täglichen Lauf wird geprüft, ob sie dort noch zum angegebenen LEI gehören.
Abweichungen werden nur gemeldet, nicht automatisch übernommen.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from kern import SCHLUESSEL, Stand, leer
from laender import _gleif

SPALTEN = ["Bankleitzahl", "BIC", "Bankenname", "Art", "LEI", "Hinweis", "Beleg", "Geprüft am"]


def laden(code: str, liste: Path, blz_muster: str, quelle_hinweis: str, args, meta: dict) -> Stand:
    with liste.open(encoding="utf-8", newline="") as f:
        zeilen = [{k: (v or "").strip() for k, v in z.items()} for z in csv.DictReader(f, delimiter=";")]
    banken = {}
    for z in zeilen:
        if not re.fullmatch(blz_muster, z["Bankleitzahl"]) or not z["Beleg"] \
                or (z["BIC"] and not re.fullmatch(r"[A-Z0-9]{8}([A-Z0-9]{3})?", z["BIC"])):
            raise RuntimeError(f"ungültige Zeile in {liste.name}: {z}")
        if z["Bankleitzahl"] in banken:
            raise RuntimeError(f"Bankcode {z['Bankleitzahl']} mehrfach in {liste.name}")
        banken[z["Bankleitzahl"]] = {s: z.get(s, "") for s in SPALTEN}

    paare, tabelle, datei = _gleif.zuordnung()
    nach_lei: dict[str, set[str]] = {}
    for bic, lei in paare:
        nach_lei.setdefault(lei, set()).add(bic)
    for z in banken.values():
        if z["BIC"] and z["LEI"] and z["BIC"] not in nach_lei.get(z["LEI"], set()):
            print(f"[{code}] Warnung: {z['BIC']} gehört laut GLEIF ({datei}) nicht mehr zu LEI {z['LEI']} – "
                  f"{liste.name} prüfen")

    print(f"[{code}] Liste von Hand: {len(banken)} Bankcodes, {sum(1 for z in banken.values() if z['BIC'])} mit BIC")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={**meta, "GLEIF-Tabelle": tabelle},
                 dateien={"HINWEIS-BIC.txt": _gleif.hinweis_datei(tabelle, quelle_hinweis)})


def api_eintrag(code: str, z: dict) -> dict:
    g = lambda s: leer(z.get(s))
    return {
        "land": code,
        "bankleitzahl": g("Bankleitzahl"),
        "bic": g("BIC"),
        "name": g("Bankenname"),
        "status": None,
        "entfernt_am": None,
        "bic_quelle": "GLEIF" if g("BIC") else None,
        "art": g("Art"),
        "lei": g("LEI"),
        "hinweis": g("Hinweis"),
        "beleg": g("Beleg"),
    }


def web(platzhalter: str, hinweis: str) -> dict:
    return {
        "suche_platzhalter": platzhalter,
        "suche": ["bankleitzahl", "bic", "name", "lei"],
        "filter": [],
        "spalte5": {"titel": "Art", "feld": "art"},
        "aenderung_name": "Bankenname",
        "aenderung_bic": "BIC",
        "hinweis_aenderungen": hinweis,
        "details": [
            ["Bankcode", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"], ["BIC-Quelle", "bic_quelle"],
            ["Art", "art"], ["Hinweis", "hinweis"], ["LEI", "lei", "lei"], ["Beleg", "beleg"],
        ],
    }
