"""Österreich – SEPA-Zahlungsverkehrs-Verzeichnis der Oesterreichischen Nationalbank (OeNB).

Die OeNB aktualisiert die CSV täglich. Sie ist Latin-1-kodiert, nutzt Semikolons und hat vor
der Kopfzeile einige Hinweiszeilen sowie die Zeile „SEPA-Verzeichnis-Abfrage vom TT.MM.JJJJ“.
Die Bankleitzahl ist eindeutig und in der IBAN fünfstellig (Stellen 5–9).

Die OeNB nennt je Bankleitzahl nur einen BIC. Weitere österreichische BICs derselben Bank (z. B.
Filial-BICs und BICs übernommener Banken) kommen über den LEI aus der BIC/LEI-Zuordnung von SWIFT
und GLEIF. Sie stehen getrennt in data/at/weitere-bics.csv, damit die OeNB-Datei unverändert bleibt,
und hängen an der Hauptanstalt (bei Zweigniederlassungen ausländischer Banken an der Filiale).

Frühere BICs, die es nicht mehr gibt (Fusion, Umbenennung, aufgegebene Filial-BICs), stehen mit Nachfolger,
Ereignis und Beleg in der von Hand gepflegten Liste laender/at_fruehere_bics.csv. Sie hängen am Eintrag des
Nachfolgers (fruehere_bics) und werden bei jedem Lauf gegen das OeNB-Verzeichnis geprüft.

Damit neue Fälle auffallen, speichert jeder Lauf alle österreichischen BICs der Zuordnung (data/at/gleif-bics.csv).
Verschwindet einer, der nicht schon als früherer BIC erfasst ist, landet er als Kandidat in
data/at/bic-kandidaten.csv und als Warnung im Protokoll; Nachfolger und Beleg trägt man von Hand nach.
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
from pathlib import Path

from kern import BASIS, KODIERUNG, SCHLUESSEL, Stand, csv_lesen, herunterladen, leer
from laender import _gleif

CODE = "AT"
NAME = "Österreich"
BLZ_STELLEN = 5  # kürzere Bankleitzahlen zusätzlich fünfstellig abrufbar (100 -> 00100)
URL = "https://www.oenb.at/docroot/downloads_observ/sepa-zv-vz_gesamt.csv"
QUELLE = {
    "name": "Oesterreichische Nationalbank – SEPA-Zahlungsverkehrs-Verzeichnis",
    "kurz": "OeNB",
    "url": "https://www.oenb.at/Statistik/Klassifikationen/SEPA-Zahlungsverkehrs-Verzeichnis.html",
    "bedingungen": "https://www.oenb.at/Service/Impressum-und-Haftung.html",
    # Nutzungsbedingungen Abschnitt 2.2: Daten der OeNB unter CC BY 4.0, auch kommerziell, ohne Zustimmung
    "hinweis": "Quelle: Oesterreichische Nationalbank (OeNB), SEPA-Zahlungsverkehrs-Verzeichnis, Lizenz CC BY 4.0. "
               "Geändert: Hinweiszeilen am Dateianfang entfernt, in UTF-8 umgewandelt; Inhalte unverändert.",
    "lizenz": "https://creativecommons.org/licenses/by/4.0/deed.de",
}
# frühere Adresse der Gesamtliste, wird beim Veröffentlichen weiter bedient
ALTE_CSV_ADRESSE = "data/sepa-zv-vz_gesamt.csv"


def laden(args, alte_meta: dict) -> Stand:
    roh = args.input[0].read_bytes() if args.input else herunterladen(URL)
    text = roh.decode("latin-1")
    zeilen = text.splitlines()

    stichtag = None
    for z in zeilen:
        m = re.search(r"Abfrage vom (\d{2})\.(\d{2})\.(\d{4})", z)
        if m:
            stichtag = dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
            break
    try:
        start = next(i for i, z in enumerate(zeilen) if z.startswith("Kennzeichen;"))
    except StopIteration:
        raise RuntimeError("Kopfzeile im OeNB-CSV nicht gefunden – Format geändert?")

    reader = csv.DictReader(io.StringIO("\n".join(zeilen[start:])), delimiter=";")
    spalten = [c.strip() for c in reader.fieldnames or []]
    if SCHLUESSEL not in spalten:
        raise RuntimeError(f"Spalte '{SCHLUESSEL}' fehlt im OeNB-CSV.")
    banken = []
    for r in reader:
        z = {c: (r.get(c) or "").strip() for c in spalten}
        if z[SCHLUESSEL]:
            banken.append(z)
    datum = (stichtag or args.today).isoformat()
    print(f"[{CODE}] OeNB-Verzeichnis vom {datum}: {len(banken)} Einträge")
    fruehere_bics_pruefen(banken)
    meta, dateien = {}, {}
    try:
        zeilen_gleif, tabelle, datei = weitere_bics_ermitteln(banken)
        meta = {"GLEIF-Tabelle": tabelle, "GLEIF-Datei": datei}
        alle = alle_bics(_gleif.zuordnung()[0])
        kandidaten = kandidaten_ermitteln(alle, banken, tabelle)
        dateien = {WEITERE_BICS: weitere_bics_csv(zeilen_gleif), GLEIF_BICS: _csv_bytes(GLEIF_SPALTEN, alle),
                   KANDIDATEN: _csv_bytes(KANDIDATEN_SPALTEN, kandidaten), "HINWEIS-BIC.txt": _hinweis_datei(tabelle)}
        print(f"[{CODE}] GLEIF {tabelle}: {len(zeilen_gleif)} weitere BICs, {len(alle)} österreichische BICs, "
              f"{len(kandidaten)} Kandidaten für frühere BICs")
    except Exception as e:  # GLEIF ist Zusatz: bei Fehlern bleibt der letzte Stand der weiteren BICs erhalten
        print(f"[{CODE}] Weitere BICs von GLEIF nicht geladen ({e}) – letzter Stand bleibt.")
    return Stand(spalten=spalten, banken=banken, datum=datum, meta=meta, dateien=dateien)


# ---------------------------------------------------------------- weitere BICs (GLEIF)

WEITERE_BICS = "weitere-bics.csv"
WEITERE_SPALTEN = ["Bankleitzahl", "BIC", "LEI"]


def _bic11(bic: str) -> str:
    bic = (bic or "").strip().upper()
    return bic + "XXX" if len(bic) == 8 else bic


def weitere_bics_ermitteln(banken: list[dict]) -> tuple[list[dict], str, str]:
    """-> ([{Bankleitzahl, BIC, LEI}, …], Stand der GLEIF-Tabelle JJJJ-MM, Dateiname).

    Je LEI alle österreichischen BICs der Zuordnung außer Test-BICs und dem BIC, den die OeNB schon nennt.
    Ziel ist die Hauptanstalt; gibt es zu einem LEI keine, die Filiale(n), sonst alle Einträge mit dem LEI."""
    paare, tabelle, datei = _gleif.zuordnung()
    nach_lei: dict[str, set[str]] = {}
    for bic, lei in paare:
        b = _bic11(bic)
        if len(b) == 11 and b[4:6] == CODE and _gleif.ort_rang(b) > 0:
            nach_lei.setdefault(lei, set()).add(b)
    je_lei: dict[str, list[dict]] = {}
    for z in banken:
        if z.get("LEI"):
            je_lei.setdefault(z["LEI"], []).append(z)
    zeilen = []
    for lei, zs in je_lei.items():
        bics = nach_lei.get(lei)
        if not bics:
            continue
        ziele = [z for z in zs if z.get("Kennzeichen") == "Hauptanstalt"] \
            or [z for z in zs if z.get("Kennzeichen") == "Filiale"] or zs
        oenb = {_bic11(z.get("SWIFT-Code", "")) for z in zs}
        for z in ziele:
            zeilen += [{"Bankleitzahl": z[SCHLUESSEL], "BIC": b, "LEI": lei} for b in sorted(bics - oenb)]
    zeilen.sort(key=lambda r: (r["Bankleitzahl"].zfill(5), r["BIC"]))
    return zeilen, tabelle, datei


def _csv_bytes(spalten: list[str], zeilen: list[dict]) -> bytes:
    puffer = io.StringIO()
    w = csv.DictWriter(puffer, fieldnames=spalten, delimiter=";", lineterminator="\n")
    w.writeheader()
    w.writerows(zeilen)
    return puffer.getvalue().encode(KODIERUNG)


def weitere_bics_csv(zeilen: list[dict]) -> bytes:
    return _csv_bytes(WEITERE_SPALTEN, zeilen)


# ---------------------------------------------------------------- verschwundene BICs erkennen

GLEIF_BICS = "gleif-bics.csv"
GLEIF_SPALTEN = ["BIC", "LEI"]
KANDIDATEN = "bic-kandidaten.csv"
KANDIDATEN_SPALTEN = ["BIC", "LEI", "Institut laut OeNB", "Bankleitzahl", "Zuletzt in Zuordnung", "Fehlt seit"]


def alle_bics(paare: list[tuple[str, str]]) -> list[dict]:
    """Alle österreichischen BICs der Zuordnung (ohne Test-BICs), sortiert."""
    alle = {}
    for bic, lei in paare:
        b = _bic11(bic)
        if len(b) == 11 and b[4:6] == CODE and _gleif.ort_rang(b) > 0:
            alle.setdefault(b, lei)
    return [{"BIC": b, "LEI": alle[b]} for b in sorted(alle)]


def kandidaten_ermitteln(alle: list[dict], banken: list[dict], tabelle: str) -> list[dict]:
    """Bisherige Kandidaten plus BICs, die seit dem letzten Lauf aus der Zuordnung verschwunden sind.

    Ausgenommen sind BICs, die schon als frühere BICs erfasst sind oder (wieder) in der Zuordnung bzw. im
    OeNB-Verzeichnis stehen. Neue Kandidaten erscheinen als Warnung (in GitHub Actions als Hinweis)."""
    ordner = BASIS / "data" / CODE.lower()
    vorher = {r["BIC"]: r for r in csv_lesen(ordner / GLEIF_BICS)[1]}
    alt_stand = json.loads((ordner / "meta.json").read_text(encoding="utf-8")).get("GLEIF-Tabelle", "") \
        if (ordner / "meta.json").exists() else ""
    jetzt = {r["BIC"] for r in alle}
    erfasst = {_bic11(k["BIC"]) for k in fruehere_bics_lesen()}
    oenb = {_bic11(z.get("SWIFT-Code", "")) for z in banken}
    nach_lei = {}
    for z in banken:
        if z.get("LEI") and (z.get("Kennzeichen") == "Hauptanstalt" or z.get("LEI") not in nach_lei):
            nach_lei[z["LEI"]] = z
    kandidaten = {r["BIC"]: r for r in csv_lesen(ordner / KANDIDATEN)[1]}
    for bic, r in vorher.items():
        if bic not in jetzt and bic not in kandidaten:
            z = nach_lei.get(r["LEI"], {})
            kandidaten[bic] = {"BIC": bic, "LEI": r["LEI"], "Institut laut OeNB": z.get("Bankenname", ""),
                               "Bankleitzahl": z.get(SCHLUESSEL, ""), "Zuletzt in Zuordnung": alt_stand,
                               "Fehlt seit": tabelle}
            if bic not in erfasst and bic not in oenb:
                print(f"::warning::[{CODE}] BIC {bic} fehlt in der BIC/LEI-Zuordnung {tabelle} "
                      f"(LEI {r['LEI']}{', ' + z['Bankenname'] if z else ''}) – Kandidat für "
                      f"laender/at_fruehere_bics.csv")
    return sorted((k for b, k in kandidaten.items() if b not in jetzt and b not in erfasst and b not in oenb),
                  key=lambda k: k["BIC"])


def _hinweis_datei(tabelle: str) -> bytes:
    """Inhalt von data/at/HINWEIS-BIC.txt."""
    return (f"Die BICs in {WEITERE_BICS}, {GLEIF_BICS} und {KANDIDATEN} stammen aus der BIC/LEI-Zuordnung\n"
            f"von SWIFT und GLEIF ({WEITERE_BICS}: verknüpft über den LEI im OeNB-Verzeichnis). Für sie gilt:\n\n" + _gleif.swift_hinweis(tabelle) +
            "\n\nLizenz: " + _gleif.LIZENZ + "\n\nbankleitzahlen.csv (einschließlich Spalte SWIFT-Code): "
            + QUELLE["hinweis"] + "\n").encode("utf-8")


_weitere: dict[str, list[str]] | None = None


# ---------------------------------------------------------------- frühere BICs (von Hand gepflegt)

FRUEHERE_BICS = Path(__file__).with_name("at_fruehere_bics.csv")
FRUEHERE_SPALTEN = ["BIC", "Institut", "Nachfolge-BIC", "Nachfolge-Bankleitzahl", "Ereignis", "Datum", "Beleg", "Geprüft am"]
_BIC = r"[A-Z0-9]{8}([A-Z0-9]{3})?"


def fruehere_bics_lesen() -> list[dict]:
    """Zeilen von laender/at_fruehere_bics.csv, geprüft auf Format; Fehler brechen ab."""
    if not FRUEHERE_BICS.exists():
        return []
    with FRUEHERE_BICS.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        if reader.fieldnames != FRUEHERE_SPALTEN:
            raise RuntimeError(f"{FRUEHERE_BICS.name}: Spalten {reader.fieldnames}, erwartet {FRUEHERE_SPALTEN}")
        zeilen = [{k: (v or "").strip() for k, v in z.items()} for z in reader]
    gesehen = set()
    for k in zeilen:
        ok = (re.fullmatch(_BIC, k["BIC"]) and k["BIC"][4:6] == CODE and re.fullmatch(_BIC, k["Nachfolge-BIC"])
              and re.fullmatch(r"\d{1,5}", k["Nachfolge-Bankleitzahl"]) and k["Institut"] and k["Ereignis"]
              and re.fullmatch(r"(\d{4}(-\d{2}(-\d{2})?)?)?", k["Datum"]) and k["Beleg"].startswith("https://")
              and re.fullmatch(r"\d{4}-\d{2}-\d{2}", k["Geprüft am"]))
        if not ok:
            raise RuntimeError(f"ungültige Zeile in {FRUEHERE_BICS.name}: {k}")
        if _bic11(k["BIC"]) in gesehen:
            raise RuntimeError(f"{FRUEHERE_BICS.name}: BIC {k['BIC']} doppelt")
        gesehen.add(_bic11(k["BIC"]))
    return zeilen


def fruehere_bics_pruefen(banken: list[dict]) -> None:
    """Warnt, wenn ein Nachfolger nicht (mehr) im OeNB-Verzeichnis steht, einen anderen BIC hat oder ein früherer
    BIC wieder als BIC der OeNB auftaucht."""
    nach_blz = {z[SCHLUESSEL]: z for z in banken}
    aktiv = {_bic11(z.get("SWIFT-Code", "")) for z in banken}
    for k in fruehere_bics_lesen():
        z = nach_blz.get(k["Nachfolge-Bankleitzahl"])
        if z is None:
            print(f"[{CODE}] Warnung: früherer BIC {k['BIC']} – Nachfolger {k['Nachfolge-Bankleitzahl']} nicht im OeNB-Verzeichnis")
        elif _bic11(z.get("SWIFT-Code", "")) != _bic11(k["Nachfolge-BIC"]):
            print(f"[{CODE}] Warnung: früherer BIC {k['BIC']} – Nachfolger {k['Nachfolge-Bankleitzahl']} hat jetzt "
                  f"den BIC {z.get('SWIFT-Code')} statt {k['Nachfolge-BIC']}")
        if _bic11(k["BIC"]) in aktiv:
            print(f"[{CODE}] Warnung: früherer BIC {k['BIC']} steht wieder im OeNB-Verzeichnis")


_fruehere: dict[str, list[dict]] | None = None


def _fruehere_bics(blz: str | None) -> list[dict]:
    global _fruehere
    if _fruehere is None:
        _fruehere = {}
        for k in fruehere_bics_lesen():
            _fruehere.setdefault(k["Nachfolge-Bankleitzahl"], []).append(
                {"bic": k["BIC"], "institut": k["Institut"], "ereignis": k["Ereignis"], "datum": k["Datum"] or None,
                 "beleg": k["Beleg"]})
    return _fruehere.get(blz or "", [])


def _weitere_bics(blz: str | None) -> list[str]:
    global _weitere
    if _weitere is None:
        _weitere = {}
        for r in csv_lesen(BASIS / "data" / CODE.lower() / WEITERE_BICS)[1]:
            _weitere.setdefault(r["Bankleitzahl"], []).append(r["BIC"])
    return _weitere.get(blz or "", [])


# ---------------------------------------------------------------- API

def _leer(wert):
    wert = leer(wert)
    return None if wert == "nullnull" else wert


def _datum(wert):
    wert = _leer(wert)
    m = re.fullmatch(r"(\d{2})\.(\d{2})\.(\d{4})", wert or "")
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else wert


def _homepage(wert):
    wert = _leer(wert)
    if wert and not re.match(r"https?://", wert):
        wert = "https://" + wert
    return wert


def api_eintrag(z: dict, filialen: list, meta: dict, entfernt: bool) -> dict:
    g = z.get
    return {
        "land": CODE,
        "bankleitzahl": _leer(g("Bankleitzahl")),
        "bic": _leer(g("SWIFT-Code")),
        # weitere österreichische BICs derselben Bank aus der BIC/LEI-Zuordnung (GLEIF); nur aktive Einträge
        "weitere_bics": [] if entfernt else _weitere_bics(_leer(g("Bankleitzahl"))),
        # frühere BICs, deren Nachfolger diese Bankleitzahl ist (von Hand gepflegt, mit Beleg)
        "fruehere_bics": [] if entfernt else _fruehere_bics(_leer(g("Bankleitzahl"))),
        "name": _leer(g("Bankenname")),
        "status": None,
        "entfernt_am": None,
        "art": _leer(g("Kennzeichen")),
        "sektor": _leer(g("Sektor")),
        "institutsart": _leer(g("Institutsart")),
        "identnummer": _leer(g("Identnummer")),
        "firmenbuchnummer": _leer(g("Firmenbuchnummer")),
        "lei": _leer(g("LEI")),
        "gruendungsdatum": _datum(g("Gründungsdatum")),
        "adresse": {"strasse": _leer(g("Straße")), "plz": _leer(g("PLZ")), "ort": _leer(g("Ort")),
                    "bundesland": _leer(g("Bundesland"))},
        "postadresse": {"strasse": _leer(g("Postadresse / Straße")), "plz": _leer(g("Postadresse / PLZ")),
                        "ort": _leer(g("Postadresse / Ort")), "postfach": _leer(g("Postfach"))},
        "kontakt": {"telefon": _leer(g("Telefon")), "fax": _leer(g("Fax")), "email": _leer(g("E-Mail")),
                    "homepage": _homepage(g("Homepage"))},
    }


# ---------------------------------------------------------------- Webseite

WEB = {
    "suche_platzhalter": "Bankleitzahl, BIC, Bankname, Ort oder LEI …",
    "suche": ["bankleitzahl", "bic", "name", "adresse.plz", "adresse.ort", "lei", "adresse.bundesland", "sektor"],
    "suche_listen": ["weitere_bics", "fruehere_bics"],
    "filter": [{"feld": "adresse.bundesland", "alle": "Alle Bundesländer"}, {"feld": "sektor", "alle": "Alle Sektoren"}],
    "spalte5": {"titel": "Sektor", "feld": "sektor"},
    "aenderung_name": "Bankenname",
    "aenderung_bic": "SWIFT-Code",
    "hinweis_aenderungen": "Täglicher Vergleich mit dem Vortag. Banken, die aus dem OeNB-Verzeichnis "
                           "verschwinden, bleiben hier mit ihrem letzten Stand erhalten.",
    "details": [
        ["Bankleitzahl", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"],
        ["Weitere BICs (GLEIF)", "weitere_bics", "liste"], ["Frühere BICs", "fruehere_bics", "fruehere"],
        ["LEI", "lei", "lei"],
        ["Art", "art"], ["Sektor", "sektor"], ["Institutsart", "institutsart"],
        ["Identnummer", "identnummer"], ["Firmenbuchnummer", "firmenbuchnummer"],
        ["Adresse", "adresse", "adresse"], ["Postadresse", "postadresse", "adresse"],
        ["Bundesland", "adresse.bundesland"], ["Telefon", "kontakt.telefon"], ["Fax", "kontakt.fax"],
        ["E-Mail", "kontakt.email", "email"], ["Homepage", "kontakt.homepage", "url"],
        ["Gründungsdatum", "gruendungsdatum", "datum"],
    ],
}


def stand_text(meta: dict) -> str:
    return ""


def zusatz_hinweis(meta: dict) -> str:
    """SWIFT-Hinweis für die weiteren BICs aus der BIC/LEI-Zuordnung (Pflicht nach Abschnitt 2 der Lizenz)."""
    return _gleif.swift_hinweis(meta["GLEIF-Tabelle"]) if meta.get("GLEIF-Tabelle") else ""
