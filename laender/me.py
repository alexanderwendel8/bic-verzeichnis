"""Montenegro – Bankcodes und BICs der Centralna banka Crne Gore (CBCG).

- Der Bankcode („fiksni broj pružaoca platnih usluga“) ist dreistellig und steht in der IBAN an den Stellen 5–7
  (Odluka o strukturi … transakcionih računa, Sl. list CG 80/20).
- Die CBCG veröffentlicht auf ihrer Seite zum RTGS-System die Tabelle „Pregled bankarskih kodova za identifikaciju
  banaka u RTGS sistemu“ (Bank, BIC, fiksni broj) als HTML. Kein Datum, keine Version, kein Last-Modified; Änderungen
  erkennt der tägliche Vergleich. Gelesen ohne Zusatzbibliothek (html.parser).
- Nutzung: Die Website nennt keine Lizenz („Sva prava zadržana“). Nach dem Zakon o slobodnom pristupu informacijama
  (2025, Art. 5 und 26) hat jeder das Recht, Informationen öffentlicher Stellen weiterzuverwenden, auch kommerziell;
  zulässige Bedingungen sind unveränderter Inhalt sowie Angabe von Quelle und Stand. Die Werte werden deshalb
  unverändert übernommen, Quelle und Abrufdatum werden genannt.
- Sperrt die Web-Firewall der CBCG den Abruf (Sperrseite „Request Rejected“ oder eine andere Seite ohne Bezug zur
  CBCG statt der RTGS-Seite), bleibt der letzte Stand; der Beginn
  der Sperre steht in meta.json („Sperre seit“) und auf der Webseite. Der Lauf meldet das nur als Warnung, nach
  MAX_SPERRE_TAGE Tagen aber als Fehler, damit eine dauerhafte Sperre nicht unbemerkt bleibt.
"""

from __future__ import annotations

import re
import time
from html.parser import HTMLParser

import datetime as dt

from kern import BASIS, SCHLUESSEL, Stand, csv_lesen, daten_ordner, herunterladen, leer, mit_versuchen

CODE = "ME"
NAME = "Montenegro"
BLZ_STELLEN = None
SEITE = "https://www.cbcg.me/me/kljucne-funkcije/platni-promet/platni-sistemi/rtgs-sistem"
QUELLE = {
    "name": "Centralna banka Crne Gore – Pregled bankarskih kodova za identifikaciju banaka u RTGS sistemu",
    "kurz": "Centralna banka Crne Gore",
    "url": SEITE,
    # Zakon o slobodnom pristupu informacijama (2025), Art. 5: „Svako … lice ima pravo na ponovnu upotrebu informacija“
    "bedingungen": "https://www.cbcg.me/slike_i_fajlovi/fajlovi/javnost_rada/informacije/pristup_informacijama/"
                   "zakon_o_slobodnom_pristupu_informacijama_2025.pdf",
    "hinweis": "Izvor: Centralna banka Crne Gore – Pregled bankarskih kodova za identifikaciju banaka u RTGS sistemu. "
               "Inhalt unverändert übernommen (Weiterverwendung nach dem Zakon o slobodnom pristupu informacijama); "
               "Stand: Datum der Prüfung („geprüft am“).",
}
SPALTEN = ["Bankleitzahl", "BIC", "Bankenname"]


class _Tabellen(HTMLParser):
    """Sammelt alle Tabellen als Listen von Zeilen (Zellentext)."""

    def __init__(self):
        super().__init__()
        self.tabellen: list[list[list[str]]] = []
        self._zeile: list[str] | None = None
        self._zelle: list[str] | None = None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tabellen.append([])
        elif tag == "tr" and self.tabellen:
            self._zeile = []
        elif tag in ("td", "th") and self._zeile is not None:
            self._zelle = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._zelle is not None and self._zeile is not None:
            self._zeile.append(re.sub(r"\s+", " ", "".join(self._zelle)).strip())
            self._zelle = None
        elif tag == "tr" and self._zeile is not None:
            self.tabellen[-1].append(self._zeile)
            self._zeile = None

    def handle_data(self, data):
        if self._zelle is not None:
            self._zelle.append(data.replace("\xa0", " "))


class _Abgelehnt(ConnectionError):
    """Die Web-Firewall der CBCG hat die Anfrage abgelehnt („Request Rejected“, HTTP 200 mit Sperrseite)."""


class _Gesperrt(RuntimeError):
    """Abruf nach allen Versuchen weiter gesperrt."""


# Ab so vielen Tagen Sperre bricht der Lauf ab (vorher nur Warnung, letzter Stand bleibt)
MAX_SPERRE_TAGE = 14
# Bei einer Sperre durch die Web-Firewall: VERSUCHE_SPERRE Versuche, Pause vor dem n-ten neuen Versuch n × PAUSE_SPERRE s
VERSUCHE_SPERRE = 3
PAUSE_SPERRE = 60


def _abgelehnt(roh: bytes) -> str | None:
    """Support-ID der Sperrseite der Web-Firewall, sonst None."""
    text = roh[:2000].decode("utf-8", "replace")
    if "<title>Request Rejected</title>" not in text:
        return None
    m = re.search(r"support ID is:\s*<?(\d+)", text)
    return m.group(1) if m else "?"


def _holen(url: str) -> bytes:
    def abruf() -> bytes:
        roh = herunterladen(url, timeout=120)  # bis zu kern.VERSUCHE Versuche bei Netz- und Serverfehlern
        sperre = _abgelehnt(roh)
        if sperre:
            raise _Abgelehnt(f"Web-Firewall der CBCG lehnt die Anfrage ab (Support-ID {sperre})")
        return roh
    try:
        return mit_versuchen(abruf, "www.cbcg.me", versuche=VERSUCHE_SPERRE, pause=PAUSE_SPERRE)
    except _Abgelehnt as e:
        raise _Gesperrt(f"{e} – keine Änderung der Seite, sondern eine Sperre des Abrufs") from None


# Unerwartete Antworten der CBCG landen hier; der Workflow lädt den Ordner als Artefakt hoch (nicht im Repository)
DIAGNOSE = "diagnose/me-antwort.html"


def _antwort_ablegen(roh: bytes) -> None:
    """Unerwartete Antwort der CBCG zur Diagnose speichern (BASIS/diagnose, von Git ignoriert)."""
    pfad = BASIS / DIAGNOSE
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_bytes(roh)


def _letzter_stand(args, alte_meta: dict, grund: Exception) -> Stand:
    """Bei gesperrtem Abruf: letzten Stand unverändert behalten und den Beginn der Sperre vermerken."""
    import sys
    spalten, banken = csv_lesen(daten_ordner(sys.modules[__name__]) / "bankleitzahlen.csv")
    if not banken:
        raise RuntimeError(f"{grund}; kein früherer Stand vorhanden") from None
    seit = alte_meta.get("Sperre seit") or args.today.isoformat()
    tage = (args.today - dt.date.fromisoformat(seit)).days
    if tage > MAX_SPERRE_TAGE:
        raise RuntimeError(f"{grund}; gesperrt seit {seit} ({tage} Tage) – bitte bei der CBCG um Freigabe bitten "
                           "oder eine andere Quelle suchen") from None
    print(f"::warning::[{CODE}] {grund}; gesperrt seit {seit} ({tage} Tage), letzter Stand bleibt "
          f"(Fehler erst nach {MAX_SPERRE_TAGE} Tagen)")
    return Stand(spalten=spalten or SPALTEN, banken=banken, datum=args.today.isoformat(),
                 meta={"Quelle": SEITE, "Sperre seit": seit})


def laden(args, alte_meta: dict) -> Stand:
    if args.input:
        roh = args.input[0].read_bytes()
    else:
        try:
            roh = _holen(SEITE)
        except _Gesperrt as e:
            return _letzter_stand(args, alte_meta, e)
    if _abgelehnt(roh):
        raise RuntimeError("Eingabedatei ist die Sperrseite der Web-Firewall der CBCG, nicht die RTGS-Seite")
    p = _Tabellen()
    p.feed(roh.decode("utf-8", "replace"))
    tabelle = next((t for t in p.tabellen if t and "BIC kod" in t[0] and "Fiksni broj" in t[0]), None)
    if tabelle is None:
        text = roh.decode("utf-8", "replace")
        titel = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
        info = f"{len(roh)} Bytes, Titel „{' '.join(titel.group(1).split())[:80] if titel else '–'}“"
        if not args.input:
            _antwort_ablegen(roh)
        # Eine Seite ohne Bezug zur CBCG ist eine andere Sperr- oder Prüfseite der Web-Firewall (zwischen dem 18. und
        # 23.12.2026 kurz, am 26.12.2026 mit 45 KB ohne Titel), keine geänderte RTGS-Seite: wie eine Sperre behandeln.
        if not args.input and "cbcg" not in text.lower():
            return _letzter_stand(args, alte_meta, _Gesperrt(
                f"Antwort der CBCG ist nicht die RTGS-Seite ({info}) – vermutlich Sperre durch die Web-Firewall; "
                f"Antwort als Artefakt des Laufs abgelegt ({DIAGNOSE})"))
        raise RuntimeError(f"Tabelle „BIC kod / Fiksni broj“ auf der RTGS-Seite der CBCG nicht gefunden ({info}) – "
                           "Seite geändert?")
    kopf = tabelle[0]
    p_name, p_bic, p_blz = kopf.index("Naziv banke"), kopf.index("BIC kod"), kopf.index("Fiksni broj")
    banken: dict[str, dict] = {}
    for z in tabelle[1:]:
        if len(z) <= max(p_name, p_bic, p_blz) or not z[p_blz]:
            continue
        blz, bic, name = z[p_blz], z[p_bic].replace(" ", "").upper(), z[p_name]
        if not re.fullmatch(r"\d{3}", blz) or not re.fullmatch(r"[A-Z0-9]{8}([A-Z0-9]{3})?", bic):
            raise RuntimeError(f"unerwartete Zeile in der Tabelle der CBCG: {z}")
        if blz in banken:
            raise RuntimeError(f"Bankcode {blz} mehrfach in der Tabelle der CBCG")
        banken[blz] = {"Bankleitzahl": blz, "BIC": bic, "Bankenname": name}
    if len(banken) < 5:
        raise RuntimeError(f"nur {len(banken)} Bankcodes in der Tabelle der CBCG – Seite geändert?")
    print(f"[{CODE}] CBCG: {len(banken)} Bankcodes, alle mit BIC")
    return Stand(spalten=SPALTEN, banken=sorted(banken.values(), key=lambda z: z[SCHLUESSEL]),
                 datum=args.today.isoformat(), meta={"Quelle": SEITE})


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
    "spalte5": {"titel": "", "feld": "-"},  # die Tabelle hat nur Bank, BIC und Code
    "aenderung_name": "Bankenname",
    "aenderung_bic": "BIC",
    "hinweis_aenderungen": "Die CBCG nennt kein Datum zur Tabelle; täglicher Vergleich mit dem Vortag.",
    "details": [["Bankcode", "bankleitzahl", "kopieren"], ["BIC", "bic", "kopieren"]],
}


def stand_text(meta: dict) -> str:
    if meta.get("Sperre seit"):
        d = meta["Sperre seit"]
        return f"Tabelle der CBCG (ohne Datum); Abruf seit {d[8:10]}.{d[5:7]}.{d[:4]} gesperrt, letzter Stand"
    return "Tabelle der CBCG (ohne Datum)"
