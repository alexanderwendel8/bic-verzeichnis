"""Ukraine – Bankcodes (MFO / Код ID НБУ) aus den offenen Daten der Nationalbank der Ukraine (NBU).

- Der Bankcode ist sechsstellig und steht in der IBAN an den Stellen 5–10 (UA + 2 Prüfziffern + 6 Bankcode
  + 19 Kontonummer). Er ist der „Код ID НБУ“, für bestehende Banken gleich dem früheren MFO.
- Quelle der Codes: technologisches Verzeichnis der Teilnehmer am Zahlungssystem SEP (rcukru, JSON). Übernommen
  werden aktive Teilnehmer (REESTR „1“: Banken, deren Regionaldirektionen mit eigenem Code, die NBU; REESTR „0“:
  Staatskasse und ihre Regionalverwaltungen, sonstige), nicht Banken in Liquidation (REESTR „Л“). Englische
  Namen und Websites aus dem Verzeichnis der lizenzierten Banken (get_data_branch_glbank).
- BICs: Die NBU führt keine (SEP4 Identifikacia 2.5: „Реквізити BIC і LEI не вміщуються в довідник учасників
  СЕП“). Sie kommen deshalb aus der BIC/LEI-Zuordnung von GLEIF (Zuordnung über die EDRPOU-Nummer, die GLEIF als
  Registernummer führt, ersatzweise über den Bankcode) und für Banken ohne GLEIF-Eintrag aus einer von Hand
  gepflegten Liste (laender/ua_bic_korrekturen.csv) mit der Website der Bank als Beleg je Eintrag. BICs nur für
  den Hauptsitz; Regionaldirektionen verweisen auf ihre Bank.
- Bedingungen der NBU (offene Daten nach Art. 10-1 des Gesetzes über den Zugang zu öffentlichen Informationen):
  freie Nutzung, auch kommerziell, mit Pflichtangabe der Quelle samt Hyperlink auf die Open-Data-Seite.
"""

from __future__ import annotations

import json
import re
import time
import urllib.parse
from pathlib import Path

from kern import SCHLUESSEL, Stand, herunterladen, leer
from laender import _gleif

CODE = "UA"
NAME = "Ukraine"
BLZ_STELLEN = None
SEITE = "https://bank.gov.ua/ua/open-data"
TEILNEHMER = "https://bank.gov.ua/NBU_BankInfo/rcukru?json"
BANKEN = "https://bank.gov.ua/NBU_BankInfo/get_data_branch_glbank?json"
KORREKTUREN = Path(__file__).with_name("ua_bic_korrekturen.csv")
QUELLE = {
    "name": "Національний банк України – відкриті дані (Довідник учасників СЕП, Довідник банків); BIC über GLEIF und Websites der Banken",
    "kurz": "Національний банк України",
    "url": SEITE,
    # „Будь-яка особа може вільно копіювати, публікувати, поширювати, використовувати, зокрема в комерційних цілях …
    # з обов’язковим посиланням на джерело їх отримання“
    "bedingungen": "https://bank.gov.ua/ua/open-data",
    "hinweis": "Джерело: Національний банк України, відкриті дані (https://bank.gov.ua/ua/open-data) – Довідник "
               "учасників СЕП und Довідник банків. Geändert: ohne Banken in Liquidation; BICs nicht von der NBU, "
               "sondern aus der BIC/LEI-Zuordnung von GLEIF bzw. von den Websites der Banken (Beleg je Eintrag).",
}
SPALTEN = ["Bankleitzahl", "BIC", "Weitere BICs", "Bankenname", "Name (englisch)", "Art", "Code der Bank", "EDRPOU",
           "LEI", "BIC-Quelle", "Website"]


def _holen(url: str) -> bytes:
    for versuch in range(4):
        try:
            return herunterladen(url, timeout=180)
        except Exception as e:
            if versuch == 3:
                raise
            print(f"[{CODE}] Download fehlgeschlagen ({e}) – neuer Versuch")
            time.sleep(15 * (versuch + 1))


def _text(w) -> str:
    return re.sub(r"\s+", " ", str(w or "").replace("\xa0", " ")).strip()


def _gleif_bics() -> tuple[dict[str, tuple[list[str], str]], str]:
    """-> ({EDRPOU oder Bankcode (ohne führende Nullen): ([BICs], LEI)}, Stand der Tabelle)."""
    paare, tabelle, _ = _gleif.zuordnung()
    nach_lei: dict[str, list[str]] = {}
    for bic, lei in paare:
        if bic[4:6] == "UA":
            nach_lei.setdefault(lei, []).append(bic)
    ergebnis: dict[str, tuple[list[str], str]] = {}
    leis = sorted(nach_lei)
    for i in range(0, len(leis), 50):
        q = urllib.parse.urlencode({"filter[lei]": ",".join(leis[i:i + 50]), "page[size]": 200})
        for d in json.loads(_gleif.holen(f"{_gleif.LEI_API}?{q}"))["data"]:
            reg = _text(d["attributes"]["entity"].get("registeredAs")).lstrip("0")
            if reg:
                ergebnis[reg] = (sorted(nach_lei[d["id"]]), d["id"])
    return ergebnis, tabelle


def laden(args, alte_meta: dict) -> Stand:
    teilnehmer = json.loads(_holen(TEILNEHMER))
    lizenziert = {_text(b["GLMFO"]): b for b in json.loads(_holen(BANKEN))}
    if len(teilnehmer) < 50 or len(lizenziert) < 30:
        raise RuntimeError(f"Verzeichnisse der NBU unvollständig ({len(teilnehmer)} Teilnehmer, {len(lizenziert)} Banken)")
    gleif, tabelle = _gleif_bics()

    banken: dict[str, dict] = {}
    for t in teilnehmer:
        if _text(t.get("REESTR")) not in ("0", "1"):
            continue
        blz, haupt = _text(t["MFO"]).zfill(6), _text(t["GLMFO"]).zfill(6)
        if not re.fullmatch(r"\d{6}", blz):
            raise RuntimeError(f"unerwarteter Bankcode im Verzeichnis der NBU: {t}")
        edrpou = _text(t.get("IKOD"))
        lb = lizenziert.get(haupt.lstrip("0")) or lizenziert.get(haupt)
        if blz == "300001":
            art = "Nationalbank"
        elif _text(t.get("REESTR")) == "0":
            art = "Staatskasse" if haupt == "820172" else "Sonstige"
        else:
            art = "Bank" if blz == haupt else "Regionaldirektion"
        z = {"Bankleitzahl": blz, "BIC": "", "Weitere BICs": "", "Bankenname": _text(t.get("SHORTNAME") or t.get("FULLNAME")),
             "Name (englisch)": _text(lb.get("SHORTNAME_EN")) if lb and blz == haupt else "", "Art": art,
             "Code der Bank": haupt if haupt != blz else "", "EDRPOU": edrpou, "LEI": "", "BIC-Quelle": "",
             "Website": _text(lb.get("WEBSITE")) if lb else ""}
        if art in ("Bank", "Nationalbank"):
            treffer = gleif.get(edrpou.lstrip("0")) or gleif.get(blz.lstrip("0"))
            if treffer:
                h, w = _gleif.bic_wahl(treffer[0])
                z.update({"BIC": h, "Weitere BICs": " ".join(w), "LEI": treffer[1], "BIC-Quelle": "GLEIF"})
        if blz in banken:
            raise RuntimeError(f"Bankcode {blz} mehrfach im Verzeichnis der NBU")
        banken[blz] = z

    korrigiert = _gleif.korrekturen_anwenden(CODE, KORREKTUREN, r"\d{6}", banken, "dem Verzeichnis der NBU")
    n_bank = sum(1 for z in banken.values() if z["Art"] == "Bank")
    n_bic = sum(1 for z in banken.values() if z["Art"] == "Bank" and z["BIC"])
    print(f"[{CODE}] NBU: {len(banken)} Codes, davon {n_bank} Banken ({n_bic} mit BIC, {korrigiert} aus der Liste von Hand)")
    meta = {"Quelle": TEILNEHMER, "GLEIF-Tabelle": tabelle}
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta=meta,
                 dateien={"HINWEIS-BIC.txt": _gleif.hinweis_datei(tabelle, QUELLE["hinweis"]
                                                                  + " BICs mit BIC-Quelle „manuell“ stammen von der "
                                                                    "Website der jeweiligen Bank (laender/ua_bic_korrekturen.csv).")})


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
        "name_englisch": g("Name (englisch)"),
        "art": g("Art"),
        "code_der_bank": g("Code der Bank"),
        "weitere_bics": (z.get("Weitere BICs") or "").split(),
        "bic_quelle": g("BIC-Quelle"),
        "edrpou": g("EDRPOU"),
        "lei": g("LEI"),
        "website": g("Website"),
    }


# ---------------------------------------------------------------- Webseite

WEB = {
    "suche_platzhalter": "Bankcode (6-stellig), BIC, Name oder EDRPOU …",
    "suche": ["bankleitzahl", "bic", "name", "name_englisch", "edrpou"],
    "suche_listen": ["weitere_bics"],
    "filter": [{"feld": "art", "alle": "Alle Arten"}],
    "spalte5": {"titel": "Art", "feld": "art"},
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Täglicher Vergleich mit dem Vortag (Verzeichnis der NBU). Banken in Liquidation sind nicht "
                           "enthalten. BICs nur für den Hauptsitz; die NBU führt keine BICs, sie stammen von GLEIF oder "
                           "von der Website der Bank.",
    "details": [
        ["Bankcode", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"], ["BIC-Quelle", "bic_quelle"],
        ["Weitere BICs", "weitere_bics"], ["Name (englisch)", "name_englisch"], ["Art", "art"],
        ["Code der Bank", "code_der_bank"], ["EDRPOU", "edrpou"], ["LEI", "lei", "lei"], ["Website", "website"],
    ],
}


def stand_text(meta: dict) -> str:
    return "Verzeichnis der NBU (laufend aktualisiert)"


def zusatz_hinweis(meta: dict) -> str:
    return _gleif.swift_hinweis(meta.get("GLEIF-Tabelle"))
