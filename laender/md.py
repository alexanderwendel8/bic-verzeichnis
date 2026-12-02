"""Moldau – IBAN-Kennungen der Banca Națională a Moldovei (BNM), Banken mit BIC.

- Die IBAN hat 24 Zeichen; die Stellen 5–6 sind eine zweistellige Kennung, die die BNM den Teilnehmern am
  Interbanken-Zahlungssystem SAPI zuteilt. Sie ist nicht immer der Anfang des BIC (Moldindconbank: ML / MOLDMD2X).
- Die BNM veröffentlicht die Kennungen als PDF („Lista identificatorilor băncilor și ai altor participanți la SAPI,
  utilizați la formarea codurilor IBAN“) auf https://www.bnm.md/ro/content/iban; der Dateiname wechselt je Fassung
  und wird jedes Mal von der Seite gelesen. Die BICs stehen nicht in der Liste, sondern auf der Seite der
  lizenzierten Banken der BNM.
- Übernommen werden nur die Banken und die BNM, d. h. die Teilnehmer mit BIC (11). Staatskasse, Zentralverwahrer,
  Einlagensicherung und Zahlungsdienstleister ohne BIC werden weggelassen.
- Weil das PDF keine sauberen Spalten hat und Kennung und BIC aus zwei Quellen kommen, ist die Zuordnung
  Kennung → BIC unten fest eingetragen. Jeder Lauf prüft sie: Kennungen müssen im PDF stehen, BICs auf der Seite der
  lizenzierten Banken; neue oder fehlende Einträge werden gemeldet (dann die Tabelle von Hand anpassen).
- Bedingungen der BNM: Daten sind offene Daten unter CC BY 4.0 (Gesetz Nr. 109/2025); die allgemeinen Bedingungen
  erlauben die Verbreitung „numai cu indicarea sursei“.
"""

from __future__ import annotations

import html
import re
import time
import urllib.parse

from kern import SCHLUESSEL, Stand, herunterladen, leer
from laender import _pdf

CODE = "MD"
NAME = "Moldau"
BLZ_STELLEN = None
SEITE = "https://www.bnm.md/ro/content/iban"
BANKEN_SEITE = "https://www.bnm.md/ro/content/bancile-licentiate-din-republica-moldova"
QUELLE = {
    "name": "Banca Națională a Moldovei – Lista identificatorilor participanților la SAPI (IBAN) und Băncile licențiate",
    "kurz": "Banca Națională a Moldovei",
    "url": SEITE,
    # „… sunt date deschise și reutilizabile … sub condițiile licenței … Creative Commons Attribution 4.0 (CC BY 4.0)“
    "bedingungen": "https://www.bnm.md/ro/content/termeni-si-conditii-privind-utilizarea-datelor-si-statisticilor-"
                   "publicate-pe-site-ul-web-al",
    "hinweis": "Sursa: Banca Națională a Moldovei, www.bnm.md – Lista identificatorilor băncilor și ai altor "
               "participanți la SAPI, utilizați la formarea codurilor IBAN; BIC: Băncile licențiate din Republica "
               "Moldova. Lizenz CC BY 4.0. Geändert: nur Banken mit BIC, BIC aus der Bankenliste zugeordnet.",
}
SPALTEN = ["Bankleitzahl", "BIC", "Bankenname"]

# Kennung → BIC (geprüft am 02.12.2026 gegen PDF und Bankenliste der BNM)
ZUORDNUNG = {
    "AG": "AGRNMD2X", "CM": "CMTBMD2X", "EC": "ECBMMD2X", "EN": "ENEGMD22", "EX": "EXMMMD22", "FT": "FTMDMD2X",
    "ML": "MOLDMD2X", "MO": "MOBBMD22", "NB": "NBMDMD2X", "PR": "PRCBMD22", "VI": "VICBMD2X",
}
# Teilnehmer ohne BIC (nicht übernommen) und Wörter, die im PDF wie eine Kennung am Zeilenende stehen
_OHNE_BIC = {"TR", "TI", "DC", "FG", "PN", "AR", "QW", "PM", "MC", "SA", "Id"}


def _holen(url: str) -> bytes:
    for versuch in range(4):
        try:
            return herunterladen(url, timeout=120)
        except Exception as e:
            if versuch == 3:
                raise
            print(f"[{CODE}] Download fehlgeschlagen ({e}) – neuer Versuch")
            time.sleep(15 * (versuch + 1))


def _pdf_url() -> tuple[str, str]:
    seite = _holen(SEITE).decode("utf-8", "replace")
    links = re.findall(r'href="([^"]*Lista[^"]*iban[^"]*SAPI[^"]*-\s*ro[^"]*\.pdf)"', html.unescape(seite), re.I)
    if not links:
        raise RuntimeError("kein Link zur Liste der IBAN-Kennungen auf der Seite der BNM gefunden – Seite geändert?")
    url = urllib.parse.urljoin(SEITE, links[0].replace(" ", "%20"))
    return url, urllib.parse.unquote(url.rsplit("/", 1)[-1])


def laden(args, alte_meta: dict) -> Stand:
    if args.input:
        pdf, datei = args.input[0].read_bytes(), args.input[0].name
    else:
        url, datei = _pdf_url()
        pdf = _holen(url)
    zeilen = [z for z in _pdf.zeilen(pdf) if z]
    if not any("IBAN" in z for z in zeilen):
        raise RuntimeError("Liste der IBAN-Kennungen der BNM nicht lesbar – Format geändert?")
    gefunden: dict[str, str] = {}
    for z in zeilen:
        m = re.fullmatch(r"(?:\d+\s+)?(|.*?[\s.\"”])([A-Z]{2})", z)  # Kennung am Zeilenende, nicht Teil eines Worts
        if m:
            gefunden[m.group(2)] = m.group(1).strip()
    neu = sorted(set(gefunden) - set(ZUORDNUNG) - _OHNE_BIC)
    if neu:
        print(f"[{CODE}] Warnung: unbekannte Kennung(en) im PDF der BNM: {', '.join(neu)} – ZUORDNUNG in laender/md.py prüfen")

    bics_seite = set()
    if not args.input:
        try:
            text = html.unescape(_holen(BANKEN_SEITE).decode("utf-8", "replace"))
            bics_seite = {re.sub(r"\s+", "", b) for b in re.findall(r"SWIFT\s*(?:<[^>]+>\s*)*([A-Z0-9][A-Z0-9 ]{6,13}[A-Z0-9])", text)}
        except Exception as e:
            print(f"[{CODE}] Warnung: Bankenliste der BNM nicht verfügbar ({e}) – BICs nicht gegengeprüft")

    banken: dict[str, dict] = {}
    for kennung, bic in ZUORDNUNG.items():
        if kennung not in gefunden:
            print(f"[{CODE}] Warnung: Kennung {kennung} ({bic}) steht nicht mehr im PDF der BNM – nicht übernommen")
            continue
        if bics_seite and kennung != "NB" and bic not in bics_seite:
            print(f"[{CODE}] Warnung: BIC {bic} ({kennung}) steht nicht in der Bankenliste der BNM – prüfen")
        name = gefunden[kennung] or kennung
        banken[kennung] = {"Bankleitzahl": kennung, "BIC": bic, "Bankenname": name}
    if bics_seite:
        fremd = sorted(b for b in bics_seite - set(ZUORDNUNG.values()) if b.endswith(("MD2X", "MD22")) or "MD" in b[4:6])
        if fremd:
            print(f"[{CODE}] Warnung: BIC(s) der Bankenliste ohne Kennung: {', '.join(fremd)} – ZUORDNUNG prüfen")
    if len(banken) < 8:
        raise RuntimeError(f"nur {len(banken)} Banken aus der Liste der BNM – Format geändert?")
    print(f"[{CODE}] BNM-Liste {datei}: {len(gefunden)} Kennungen, davon {len(banken)} Banken mit BIC übernommen")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={"Quelle": SEITE, "Datei": datei})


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
    "suche_platzhalter": "Kennung (2 Buchstaben), BIC oder Name …",
    "suche": ["bankleitzahl", "bic", "name"],
    "filter": [],
    "spalte5": {"titel": "", "feld": "-"},
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Nur Banken mit BIC; Staatskasse und Zahlungsdienstleister aus der Liste der BNM sind nicht "
                           "enthalten. Täglicher Vergleich mit dem Vortag.",
    "details": [["Kennung", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"]],
}


def stand_text(meta: dict) -> str:
    return f"BNM-Liste {meta['Datei']}" if meta.get("Datei") else "Liste der BNM"
