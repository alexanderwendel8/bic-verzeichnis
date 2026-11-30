"""Erzeugt web/vorschau.png, das Vorschaubild beim Teilen eines Links (Open Graph, 1200 × 630).

Aufruf (nach dem Hinzufügen eines Landes erneut ausführen, damit Anzahl und Flaggen stimmen):

    python3 werkzeuge/vorschau.py

Braucht Node.js mit Playwright und Chromium (`npm i playwright && npx playwright install chromium`)
sowie die Schrift Inter. Die Flaggen kommen aus web/flaggen/ (flag-icons, MIT).
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASIS))
from laender import LAENDER  # noqa: E402

ZIEL = BASIS / "web" / "vorschau.png"
FLAGGEN = BASIS / "web" / "flaggen"
LOGO = ('<svg viewBox="0 0 32 32" class="logo"><rect width="32" height="32" rx="7" fill="#c8102e"/>'
        '<path d="M6 13h20v-2L16 5 6 11zM8 15h3v8H8zm6.5 0h3v8h-3zM21 15h3v8h-3zM6 25h20v2H6z" fill="#fff"/></svg>')


def html() -> str:
    flaggen = "".join(f'<img class="f" src="{(FLAGGEN / (c.lower() + ".svg")).as_uri()}">' for c in LAENDER)
    return f"""<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{width:1200px;height:630px;overflow:hidden;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;
  background:#f6f6f4;color:#1c1c1e;padding:72px 80px;display:flex;flex-direction:column;justify-content:center}}
.band{{position:absolute;left:0;top:0;width:100%;height:12px;background:#c8102e}}
.kopf{{display:flex;align-items:center;gap:28px}}.logo{{width:104px;height:104px}}
h1{{font-size:84px;margin:0;letter-spacing:-.02em;font-weight:800}}
p{{font-size:34px;line-height:1.35;color:#4a4a50;margin:34px 0 0;max-width:980px}}
.fl{{margin-top:64px;display:flex;flex-wrap:wrap;gap:12px}}
.f{{width:48px;height:36px;border-radius:5px;box-shadow:0 0 0 1px rgb(0 0 0/.12);object-fit:cover}}
</style><div class="band"></div><div class="kopf">{LOGO}<h1>BIC-Verzeichnis</h1></div>
<p>Bankleitzahlen und BICs aus {len(LAENDER)} Ländern – täglich aus den offiziellen Verzeichnissen, mit Quelle zu jedem
Eintrag.</p><div class="fl">{flaggen}</div>"""


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        seite = Path(tmp) / "vorschau.html"
        seite.write_text(html(), encoding="utf-8")
        skript = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
                  "const p=await b.newPage({viewport:{width:1200,height:630}});"
                  f"await p.goto({seite.as_uri()!r});await p.waitForTimeout(500);"
                  f"await p.screenshot({{path:{str(ZIEL)!r}}});await b.close();}})();")
        subprocess.run(["node", "-e", skript], check=True)
    print(f"{ZIEL.relative_to(BASIS)}: {len(LAENDER)} Länder, {ZIEL.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
