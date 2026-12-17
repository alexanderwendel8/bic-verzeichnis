"""Österreich – Fusionen aus den Bankenstammdaten der OeNB („Historie zu Kreditinstituten und § 9 Institute“).

Die OeNB veröffentlicht je Jahr eine Excel-Datei mit Verschmelzungen, Einbringungen, Umbenennungen, Schließungen usw.
(2016–2025 gesammelt als ZIP, das laufende Jahr als eigene .xlsx). Jede Zeile nennt Bankleitzahl (ILZ), BIC und
Firmenwortlaut. Daraus entstehen hier Paare „übertragende Bank → übernehmende Bank“ (nur Verschmelzung, Fusion und
Einbringung; Spaltungen nicht, weil die übertragende Bank weiterbesteht).

Zwei Formate:
  bis 2022  Ereignis beginnt mit einer Zeile mit Datum; die übernehmende Bank folgt nach „mit“ oder ist mit
            „(= übernehmendes KI)“ bzw. „NEU:“ markiert
  ab 2023   Spalte ID je Ereignis; Grund „Verschmelzung (übertragend)“ bzw. „(übernehmend)“
Die Datei 2001–2015 liegt nur als Word-Dokument vor und wird nicht ausgewertet.
"""

from __future__ import annotations

import datetime as dt
import io
import re
import zipfile

from kern import herunterladen
from laender._xlsx import xlsx_lesen

SEITE = "https://www.oenb.at/daten-und-forschung/verzeichnisse/verzeichnisse-finanzinstitute.html"
SPALTEN = ["Datum", "Ereignis", "BIC", "Bankleitzahl", "Institut", "Nachfolge-BIC", "Nachfolge-Bankleitzahl",
           "Nachfolger", "Datei"]
_BIC = re.compile(r"[A-Z]{6}[A-Z0-9]{2}([A-Z0-9]{3})?")
_FUSION = re.compile(r"verschmelz|fusion|einbring", re.I)


def dateien_laden() -> tuple[dict[str, bytes], list[str]]:
    """-> ({Dateiname: Inhalt} aller Jahres-Dateien als .xlsx, Links). Die Links stehen auf der OeNB-Seite."""
    seite = herunterladen(SEITE).decode("utf-8", "replace")
    links = sorted(set(re.findall(r'href="(/dam/[^"]*bankenstammdaten[^"]*\.(?:zip|xlsx))"', seite, re.I)))
    if not any(l.lower().endswith(".zip") for l in links) or not any(l.lower().endswith(".xlsx") for l in links):
        raise RuntimeError(f"Links zu den Bankenstammdaten auf der OeNB-Seite nicht gefunden – Seite geändert? {links}")
    dateien = {}
    for link in links:
        roh = herunterladen("https://www.oenb.at" + link)
        if link.lower().endswith(".zip"):
            z = zipfile.ZipFile(io.BytesIO(roh))
            dateien.update({n: z.read(n) for n in z.namelist() if n.lower().endswith(".xlsx")})
        else:
            dateien[link.rsplit("/", 1)[-1]] = roh
    return dateien, ["https://www.oenb.at" + l for l in links]


def _datum(wert: str) -> str:
    wert = (wert or "").strip()
    if re.fullmatch(r"\d{5}(\.0+)?", wert):
        return (dt.date(1899, 12, 30) + dt.timedelta(days=int(float(wert)))).isoformat()
    m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", wert)
    return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}" if m else ""


def _name(wert: str) -> str:
    """Firmenwortlaut ohne Markierungen wie „ALT:“ oder „(= übernehmendes KI)“."""
    wert = re.sub(r"\(\s*=\s*übernehm[^)]*\)?", "", wert or "", flags=re.I)
    return re.sub(r"^(ALT|NEU)\s*:\s*", "", " ".join(wert.split())).strip()


def ereignisse(name: str, roh: bytes) -> list[dict]:
    """Ereignisse einer Jahres-Datei: [{datum, grund, zeilen: [{grund, blz, bic, name, mit, uebernehmend}]}]."""
    zeilen = xlsx_lesen(roh)[1]
    try:
        k = next(i for i, z in enumerate(zeilen) if "Grund" in z and "ILZ" in z)
    except StopIteration:
        raise RuntimeError(f"{name}: Kopfzeile (Grund, ILZ) nicht gefunden – Format geändert?")
    kopf = zeilen[k]
    spalte = {t: kopf.index(t) for t in kopf if t}
    for pflicht in ("Datum", "Grund", "ILZ", "BIC", "Firmenwortlaut"):
        if pflicht not in spalte:
            raise RuntimeError(f"{name}: Spalte {pflicht} fehlt – Format geändert?")
    hat_id = "ID" in spalte
    liste: list[dict] = []
    akt = None
    mit = False
    for z in zeilen[k + 1:]:
        def g(t):
            i = spalte.get(t)
            return z[i].strip() if i is not None and i < len(z) else ""
        neu = (hat_id and g("ID") and (akt is None or akt["id"] != g("ID"))) or (not hat_id and g("Datum"))
        if neu:
            akt = {"id": g("ID") or g("Datum"), "datum": _datum(g("Datum")), "grund": g("Grund"), "zeilen": []}
            liste.append(akt)
            mit = False
        if akt is None:
            continue
        if g("Grund") and g("Grund") not in akt["grund"]:
            akt["grund"] += " " + g("Grund")
        roher_name = g("Firmenwortlaut")
        if g("Grund").lower() == "mit" or roher_name.lower() == "mit":
            mit = True
        blz, bic = re.sub(r"\D", "", g("ILZ")), g("BIC").replace(" ", "").upper()
        if not blz and not bic:
            continue
        akt["zeilen"].append({
            "grund": g("Grund"), "blz": blz, "bic": bic if _BIC.fullmatch(bic) else "", "name": _name(roher_name),
            "mit": mit and roher_name.lower() != "mit",
            "uebernehmend": bool(re.search(r"\(übernehmend\)", g("Grund"), re.I)
                                 or re.search(r"\(\s*=\s*übernehm", roher_name, re.I)
                                 or re.match(r"NEU\s*:", roher_name)),  # BLZ-Tausch: „ALT:“ / „NEU:“
        })
        mit = False
    return liste


def paare(dateien: dict[str, bytes]) -> list[dict]:
    """Alle Paare übertragende → übernehmende Bank (Zeilen mit SPALTEN), sortiert nach Datum und BIC."""
    ergebnis = []
    for name in sorted(dateien):
        for e in ereignisse(name, dateien[name]):
            grund = " ".join((e["grund"] + " " + " ".join(z["grund"] for z in e["zeilen"])).split())
            if not _FUSION.search(grund) or re.search(r"spaltung", grund, re.I):
                continue
            zs = e["zeilen"]
            ziele = [z for z in zs if z["uebernehmend"]] or [z for z in zs if z["mit"]] or zs[-1:]
            for z in zs:
                if z in ziele:
                    continue
                # nächste übernehmende Bank nach dieser Zeile, sonst die letzte davor
                nach = [u for u in ziele if zs.index(u) > zs.index(z)] or ziele
                u = nach[0]
                if not z["bic"] or not u["bic"] or z["bic"][:8] + (z["bic"][8:] or "XXX") == u["bic"][:8] + (u["bic"][8:] or "XXX"):
                    continue
                ereignis = "Einbringung" if re.search(r"einbring", grund, re.I) else "Verschmelzung"
                ergebnis.append({"Datum": e["datum"], "Ereignis": ereignis, "BIC": z["bic"], "Bankleitzahl": z["blz"],
                                 "Institut": z["name"], "Nachfolge-BIC": u["bic"], "Nachfolge-Bankleitzahl": u["blz"],
                                 "Nachfolger": u["name"], "Datei": name})
    ergebnis.sort(key=lambda p: (p["Datum"], p["BIC"]))
    return ergebnis
