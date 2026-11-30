"""Monaco – Banken aus REGAFI der ACPR / Banque de France (wie Frankreich), BICs über GLEIF.

- Monaco nutzt das französische System der Bankcodes: Die IBAN-Stellen 5–9 sind der fünfstellige code
  interbancaire (CIB), vergeben im französischen System. REGAFI führt die monegassischen Banken und die
  Filialen von Banken aus Drittstaaten mit Sitz in Monaco (Land „MONACO“).
- Die Einträge werden aus dem französischen Stand übernommen (data/fr/bankleitzahlen.csv), der im selben Lauf
  vorher aus REGAFI erzeugt wird; Frankreich muss deshalb vor Monaco verarbeitet werden (alphabetisch
  gegeben, in laender/__init__.py geprüft). BICs kommen
  dort aus der GLEIF-Zuordnung (BICs aus Frankreich, Monaco und den Überseegebieten).
- Filialen französischer Banken in Monaco (z. B. BNP Paribas, Société Générale) nutzen in monegassischen IBANs
  ihren französischen CIB; sie stehen unter Frankreich und hier nicht.
- Die Liste des monegassischen Bankenverbands AMAF darf nur persönlich genutzt werden und wird nicht verwendet.
- Grundlage und Quellenangabe wie in Frankreich (CRPA L321-1 ff., rechtliche Hinweise der Banque de France).
"""

from __future__ import annotations

import kern
from kern import SCHLUESSEL, Stand
from laender import _gleif, fr

CODE = "MC"
NAME = "Monaco"
BLZ_STELLEN = None
QUELLE = {**fr.QUELLE, "hinweis": fr.QUELLE["hinweis"].replace("auf Institute mit code interbancaire gefiltert",
                                                               "auf Institute in Monaco mit code interbancaire gefiltert")}
ORIGINAL_URL = fr.URL
SPALTEN = fr.SPALTEN


def laden(args, alte_meta: dict) -> Stand:
    fr_ordner = kern.daten_ordner(fr)
    _, zeilen = kern.csv_lesen(fr_ordner / "bankleitzahlen.csv")
    if not zeilen:
        raise RuntimeError("kein französischer Stand vorhanden – Frankreich zuerst aktualisieren")
    banken = [{s: z.get(s, "") for s in SPALTEN} for z in zeilen if z.get("Land", "").upper() == "MONACO"]
    if not banken:
        raise RuntimeError("keine Institute mit Sitz in Monaco im französischen Stand")
    fr_meta = kern.meta_lesen(fr)
    banken.sort(key=lambda z: z[SCHLUESSEL])
    print(f"[{CODE}] aus REGAFI (Stand {fr_meta.get('Stand', '?')}): {len(banken)} Codes, "
          f"{sum(1 for z in banken if z['BIC'])} mit BIC")
    meta = {"Quelle": fr.URL, "Stand": fr_meta.get("Stand", ""), "GLEIF-Tabelle": fr_meta.get("GLEIF-Tabelle", "")}
    return Stand(spalten=SPALTEN, banken=banken, datum=args.today.isoformat(), meta=meta,
                 dateien={"HINWEIS-BIC.txt": _gleif.hinweis_datei(meta["GLEIF-Tabelle"], QUELLE["hinweis"])})


def api_eintrag(z: dict, filialen: list, meta: dict, entfernt: bool) -> dict:
    e = fr.api_eintrag(z, filialen, meta, entfernt)
    e["land"] = CODE
    return e


WEB = {**fr.WEB,
       "hinweis_aenderungen": "Täglicher Vergleich mit dem Vortag (REGAFI der ACPR, Institute mit Sitz in Monaco). "
                              "Filialen französischer Banken nutzen ihren französischen Code und stehen unter Frankreich."}


def quellen_hinweis(meta: dict) -> str:
    return fr.quellen_hinweis(meta).replace("auf Institute mit code interbancaire gefiltert",
                                            "auf Institute in Monaco mit code interbancaire gefiltert")


def stand_text(meta: dict) -> str:
    return fr.stand_text(meta)


def zusatz_hinweis(meta: dict) -> str:
    return _gleif.swift_hinweis(meta.get("GLEIF-Tabelle"))
