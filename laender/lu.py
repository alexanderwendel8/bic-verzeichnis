"""Luxemburg – Luxembourg Register of IBAN-BIC Codes der ABBL (Luxembourg Bankers' Association).

- Der Bankcode ist dreistellig und steht in der IBAN an den Stellen 5–7. Die ABBL vergibt die Codes in Abstimmung
  mit den Luxemburger Aufsichtsbehörden und führt das Register (Institut, IBAN-Code, BIC).
- Die aktuelle Fassung ist eine Excel-Datei auf dem Dokumentenserver der ABBL; der Link (mit Token und
  Versionsnummer im Dateinamen, z. B. „…IBANBICCodes392.xlsx“) wird jedes Mal von der Publikationsseite gelesen.
- Die ABBL hat die Weitergabe auf Anfrage (Mail vom 30.11.2026) erlaubt, unter drei Bedingungen: Daten
  unverändert, regelmäßig aktualisiert (mindestens wöchentlich; hier täglich), und die Quellenangabe
  „Source: ABBL, Luxembourg Register of IBAN-BIC Codes“ mit Link zum Register. Die Werte werden deshalb
  unverändert übernommen (nur in CSV/JSON umgewandelt), die Originaldatei liegt bei.
"""

from __future__ import annotations

import html
import re
import time
import urllib.parse

from kern import SCHLUESSEL, Stand, herunterladen, leer
from laender._xlsx import xlsx_lesen

CODE = "LU"
NAME = "Luxemburg"
BLZ_STELLEN = None
SEITE = "https://www.abbl.lu/professionals/payments/luxembourg-register-of-iban-bic-codes/"
PUBLIKATION = "https://www.abbl.lu/publications/abbl-luxembourg-register-of-iban-bic-codes/"
QUELLE = {
    "name": "ABBL – Luxembourg Register of IBAN-BIC Codes",
    "kurz": "ABBL",
    "url": SEITE,
    # Erlaubnis per Mail der ABBL vom 30.11.2026: Weitergabe erlaubt, wenn die Daten unverändert und aktuell sind
    # und die Quelle wie unten mit Link zum Register genannt wird.
    "bedingungen": "https://github.com/alexanderwendel8/bic-verzeichnis#quellen-und-lizenzen",
    "hinweis": "Source: ABBL, Luxembourg Register of IBAN-BIC Codes. Mit Erlaubnis der ABBL; Inhalt unverändert, "
               "nur in CSV/JSON umgewandelt, die Originaldatei liegt bei.",
}
ORIGINAL = "original-abbl.xlsx"
SPALTEN = ["Bankleitzahl", "BIC", "Bankenname"]


def _holen(url: str) -> bytes:
    for versuch in range(4):
        try:
            return herunterladen(url, timeout=120)
        except Exception as e:
            if versuch == 3:
                raise
            print(f"[{CODE}] Download fehlgeschlagen ({e}) – neuer Versuch")
            time.sleep(15 * (versuch + 1))


def _datei_url() -> tuple[str, str, str]:
    """-> (Link zur aktuellen Excel-Datei, Versionsnummer, Datum der Publikationsseite)."""
    seite = _holen(PUBLIKATION).decode("utf-8", "replace")
    links = re.findall(r'href="(https://office-membernet\.abbl\.lu/[^"]+\.xlsx)"', seite)
    if not links:
        raise RuntimeError("kein Link zum Register auf der Publikationsseite der ABBL gefunden – Seite geändert?")
    url = html.unescape(links[0])
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    m = re.search(r"(\d+)\.xlsx$", name)
    datum = re.search(r'article:modified_time" content="(\d{4}-\d{2}-\d{2})', seite)
    return url, m.group(1) if m else "", datum.group(1) if datum else ""


def laden(args, alte_meta: dict) -> Stand:
    if args.input:
        roh, version, datum = args.input[0].read_bytes(), "", ""
    else:
        url, version, datum = _datei_url()
        roh = _holen(url)
    _, zeilen = xlsx_lesen(roh)
    kopf = next((i for i, z in enumerate(zeilen) if [c.strip() for c in z[:3]] == ["Credit institution", "IBAN Code", "BICCode"]), None)
    if kopf is None:
        raise RuntimeError("Kopfzeile im Register der ABBL nicht gefunden – Format geändert?")
    banken: dict[str, dict] = {}
    for z in zeilen[kopf + 1:]:
        z = (z + ["", "", ""])[:3]
        name, blz, bic = (c.strip() for c in z)
        if not (name or blz or bic):
            continue
        if not re.fullmatch(r"\d{3}", blz) or (bic and not re.fullmatch(r"[A-Z0-9]{8}([A-Z0-9]{3})?", bic)):
            raise RuntimeError(f"unerwartete Zeile im Register der ABBL: {z}")
        if blz in banken:
            raise RuntimeError(f"Bankcode {blz} mehrfach im Register der ABBL")
        banken[blz] = {"Bankleitzahl": blz, "BIC": bic, "Bankenname": name}
    if len(banken) < 50:
        raise RuntimeError(f"nur {len(banken)} Bankcodes im Register der ABBL – Format geändert?")
    print(f"[{CODE}] ABBL-Register Version {version or '?'} ({datum or '?'}): {len(banken)} Bankcodes, "
          f"{sum(1 for z in banken.values() if z['BIC'])} mit BIC")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={"Quelle": PUBLIKATION, "Version": version, "Stand": datum},
                 dateien={ORIGINAL: roh})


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
    }


# ---------------------------------------------------------------- Webseite

WEB = {
    "suche_platzhalter": "Bankcode (3-stellig), BIC oder Name …",
    "suche": ["bankleitzahl", "bic", "name"],
    "filter": [],
    "spalte5": {"titel": "", "feld": "-"},  # das Register hat nur Institut, Code und BIC
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Die ABBL aktualisiert das Register bei jeder Änderung (neue Versionsnummer). Täglicher "
                           "Vergleich mit dem Vortag.",
    "details": [["Bankcode", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"]],
}


def stand_text(meta: dict) -> str:
    teile = [f"Version {meta['Version']}" if meta.get("Version") else "", f"vom {meta['Stand']}" if meta.get("Stand") else ""]
    return "ABBL-Register " + " ".join(t for t in teile if t) if any(teile) else ""
