"""Norwegen – Bankcodes und BICs von Bits AS (IBAN-BIC-Tabelle der Teilnehmer am Clearing NICS).

- Der Bankcode (bankregisternummer, „Bank identifier“) ist vierstellig und steht in der IBAN an den Stellen 5–8.
  Eine Bank hat meist viele Codes.
- Quelle ist Bits AS, die Infrastrukturgesellschaft der norwegischen Banken (Eigentümer: Finans Norge). Bits
  veröffentlicht die Tabelle als Excel-Datei (https://bits.no/document/iban/) und als JSON-Schnittstelle
  (https://api.bits.no/public-ws/api/v1/banks, mit Stand „lastUpdated“ und Organisationsnummer).
  Gelesen wird die Schnittstelle; ist sie nicht erreichbar, die Excel-Datei. Die Excel-Datei hat keine
  Organisationsnummern; sie werden dann aus dem letzten Stand übernommen.
- Bits hat die Nutzung auf Anfrage (Mail vom 30.11.2026) ohne Einschränkungen erlaubt: täglicher Abruf,
  Veröffentlichung mit Quellenangabe, Änderungsprotokoll, Weitergabe. Die Liste dient laut Bits nur der
  Information, wird bei Änderungen aus NICS nachgeführt und kann einige Tage hinter dem NICS-Register liegen;
  eine technische Verfügbarkeit garantiert Bits nicht.
"""

from __future__ import annotations

import json
import re
import sys
import time

import kern
from kern import SCHLUESSEL, Stand, herunterladen, leer
from laender._xlsx import xlsx_lesen

CODE = "NO"
NAME = "Norwegen"
BLZ_STELLEN = None
SEITE = "https://bits.no/iban"
API = "https://api.bits.no/public-ws/api/v1/banks"
EXCEL = "https://bits.no/document/iban/"
QUELLE = {
    "name": "Bits AS – IBAN-BIC Tabell for deltakende banker i NICS",
    "kurz": "Bits AS",
    "url": SEITE,
    # Erlaubnis per Mail von Bits AS vom 30.11.2026: „We have no restrictions for the use that you request“
    "bedingungen": "https://github.com/alexanderwendel8/bic-verzeichnis#quellen-und-lizenzen",
    "hinweis": "Kilde: Bits AS – IBAN-BIC Tabell for deltakende banker i NICS. Mit Erlaubnis von Bits AS; nur zur "
               "Information, kann einige Tage hinter dem NICS-Register liegen. Inhalt unverändert, nur umformatiert "
               "(Leerzeichen am Ende der Namen entfernt).",
}
SPALTEN = ["Bankleitzahl", "BIC", "Bankenname", "Organisationsnummer"]


def _holen(url: str) -> bytes:
    for versuch in range(4):
        try:
            return herunterladen(url, timeout=120)
        except Exception as e:
            if versuch == 3:
                raise
            print(f"[{CODE}] Download fehlgeschlagen ({e}) – neuer Versuch")
            time.sleep(15 * (versuch + 1))


def _text(wert) -> str:
    return re.sub(r"\s+", " ", str(wert or "").replace("\xa0", " ")).strip()


def _aus_api() -> tuple[list[dict], str]:
    d = json.loads(_holen(API))
    zeilen = [{"Bankleitzahl": _text(e.get("bankIdentifier")), "BIC": _text(e.get("BIC")).replace(" ", "").upper(),
               "Bankenname": _text(e.get("bankName")), "Organisationsnummer": _text(e.get("organizationNumber"))}
              for e in d["banks"]]
    return zeilen, _text(d.get("lastUpdated"))


def _aus_excel() -> list[dict]:
    _, tabelle = xlsx_lesen(_holen(EXCEL))
    kopf = [_text(c).lower() for c in tabelle[0]]
    if kopf[:3] != ["bank identifier", "bic", "bank"]:
        raise RuntimeError(f"unerwartete Kopfzeile in der Excel-Datei von Bits: {tabelle[0]}")
    _, alt = kern.csv_lesen(kern.daten_ordner(sys.modules[__name__]) / "bankleitzahlen.csv")
    orgnr = {z["Bankleitzahl"]: z.get("Organisationsnummer", "") for z in alt}
    return [{"Bankleitzahl": _text(z[0]), "BIC": _text(z[1]).replace(" ", "").upper(), "Bankenname": _text(z[2]),
             "Organisationsnummer": orgnr.get(_text(z[0]), "")}
            for z in tabelle[1:] if len(z) >= 3 and _text(z[0])]


def laden(args, alte_meta: dict) -> Stand:
    quelle, stand = API, ""
    if args.input:
        roh = args.input[0].read_bytes()
        d = json.loads(roh)
        zeilen = [{"Bankleitzahl": _text(e.get("bankIdentifier")), "BIC": _text(e.get("BIC")).upper(),
                   "Bankenname": _text(e.get("bankName")), "Organisationsnummer": _text(e.get("organizationNumber"))}
                  for e in d["banks"]]
        stand = _text(d.get("lastUpdated"))
    else:
        try:
            zeilen, stand = _aus_api()
        except Exception as e:
            print(f"[{CODE}] Warnung: Schnittstelle von Bits nicht verfügbar ({e}) – Excel-Datei als Ersatz")
            zeilen, quelle, stand = _aus_excel(), EXCEL, alte_meta.get("Stand", "")
    banken: dict[str, dict] = {}
    for z in zeilen:
        if not re.fullmatch(r"\d{4}", z["Bankleitzahl"]):
            raise RuntimeError(f"unerwarteter Bankcode in der Liste von Bits: {z}")
        if z["BIC"] and not re.fullmatch(r"[A-Z0-9]{8}([A-Z0-9]{3})?", z["BIC"]):
            raise RuntimeError(f"unerwarteter BIC in der Liste von Bits: {z}")
        if z["Bankleitzahl"] in banken:
            raise RuntimeError(f"Bankcode {z['Bankleitzahl']} mehrfach in der Liste von Bits")
        banken[z["Bankleitzahl"]] = z
    if len(banken) < 1000:
        raise RuntimeError(f"nur {len(banken)} Bankcodes in der Liste von Bits – Format geändert?")
    print(f"[{CODE}] Bits AS ({'Schnittstelle' if quelle == API else 'Excel'}, Stand {stand or '?'}): "
          f"{len(banken)} Bankcodes, {len({z['BIC'] for z in banken.values()})} BICs")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={"Quelle": quelle, "Stand": stand})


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
        "organisationsnummer": g("Organisationsnummer"),
    }


# ---------------------------------------------------------------- Webseite

WEB = {
    "suche_platzhalter": "Bankcode (4-stellig), BIC, Name oder Organisationsnummer …",
    "suche": ["bankleitzahl", "bic", "name", "organisationsnummer"],
    "filter": [],
    "spalte5": {"titel": "Org.-Nr.", "feld": "organisationsnummer"},
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Bits AS führt die Liste bei Änderungen im Clearing NICS nach, teils mit einigen Tagen "
                           "Verzug. Täglicher Vergleich mit dem Vortag. Eine Bank hat meist viele Codes.",
    "details": [["Bankcode", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"],
                ["Organisationsnummer", "organisationsnummer"]],
}


def stand_text(meta: dict) -> str:
    return f"Liste von Bits AS, Stand {meta['Stand']}" if meta.get("Stand") else "Liste von Bits AS"
