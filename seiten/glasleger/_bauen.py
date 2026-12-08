# -*- coding: utf-8 -*-
u"""Baut Schriften und Bilder der Seite „Glasleger".

Quelle ist nur lesend das App-Repo (Spiele/faltpuzzle, 0.1.0 (2)):
  Schriften   shared/.../composeResources/font/*.ttf          (OFL, dieselben Schnitte wie in der App)
  Lizenzen    shared/.../composeResources/files/lizenzen/*.txt
  Bilder      store/screenshots/<de-DE|en-US>/*.png           (1080 x 1920, aus SchirmbilderTest)
  Zeichen     docs/store/play-icon-512.png
  Motiv       docs/bilder/icon/masswerk-frei.png              (Canva-Export, Seite 5 „Glasleger — Zeichen")

Das OG-Bild wird hier **gesetzt**, nicht gezeichnet: derselbe Satzspiegel wie die
Feature-Grafik (`Spiele/faltpuzzle/tools/zeichen_feature.py`), nur 1200 x 630 und in
beiden Sprachen. Grund steht dort: Die Canva-Schnittstelle laesst keine eigene Schrift
zu, und die Linie verlangt Faustina. Die Farben des Motivs kommen aus `zeichen_farben`
- das Gruen des Zeichens ist gerechnet (Gelb x Blau), nicht gewaehlt.

Aufruf:  python seiten/glasleger/_bauen.py     (braucht fonttools, brotli, pillow)
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "werkzeug"))
from helfer import png, webp, woff2  # noqa: E402

APP = Path(r"D:/Apps/Spiele/faltpuzzle")
RES = APP / "shared/src/commonMain/composeResources"
FONTS = RES / "font"
sys.path.insert(0, str(APP / "tools"))
from zeichen_farben import echte_farben  # noqa: E402

S = HIER / "schrift"
B = HIER / "bilder"
Q = HIER / "_quelle"
B.mkdir(parents=True, exist_ok=True)

ZINK = (242, 243, 241)
TINTE = (30, 34, 36)
BLEI = (90, 96, 99)

# --- Schriften (OFL, als WOFF2-Teilmenge) ------------------------------------
for ttf, ziel in [
    ("faustina_semibold", "faustina-semibold"),
    ("faustina_bold", "faustina-bold"),
    ("hankengrotesk_regular", "hankengrotesk-regular"),
    ("hankengrotesk_semibold", "hankengrotesk-semibold"),
    ("splinesansmono_regular", "splinesansmono-regular"),
]:
    woff2(FONTS / f"{ttf}.ttf", S / f"{ziel}.woff2")
for lizenz in ("faustina-ofl.txt", "hanken-grotesk-ofl.txt", "spline-sans-mono-ofl.txt"):
    shutil.copy(RES / "files/lizenzen" / lizenz, S / lizenz)

# --- Schirmbilder ------------------------------------------------------------
# Die rohen aus store/screenshots, nicht die gesetzten aus store/ladenbilder: Die
# gesetzten tragen schon eine Unterschrift im Bild, die Seite setzt ihre eigene.
DIE_ACHT = ["01-fenster", "02-lichttisch", "03-abschluss", "04-meisterfenster",
            "05-eigenes-bild", "06-bruchbuch", "07-kapitelblatt", "08-dunkel"]
for sprache, ordner in (("de", "de-DE"), ("en", "en-US")):
    for name in DIE_ACHT:
        for breite in (360, 720):
            masse = webp(APP / f"store/screenshots/{ordner}/{name}.png",
                         B / f"{sprache}-{name}-{breite}.webp", breite)
            print(sprache, name, masse)

# --- Zeichen -----------------------------------------------------------------
ZEICHEN = APP / "docs/store/play-icon-512.png"
png(ZEICHEN, B / "icon-192.png", 192)
png(ZEICHEN, B / "apple-touch-icon.png", 180)
png(ZEICHEN, B / "favicon-32.png", 32)

# --- OG-Bild je Sprache (1200 x 630) -----------------------------------------
TEXTE = {
    "de": (u"Gelb über Blau ergibt Grün.", u"Lege die Scheiben, bis das Bild stimmt."),
    "en": (u"Yellow over blue gives green.", u"Lay the panes until the picture is right."),
}
titel = ImageFont.truetype(str(FONTS / "faustina_bold.ttf"), 124)
zeile = ImageFont.truetype(str(FONTS / "hankengrotesk_regular.ttf"), 34)
mono = ImageFont.truetype(str(FONTS / "splinesansmono_regular.ttf"), 25)

motiv = echte_farben(Image.open(APP / "docs/bilder/icon/masswerk-frei.png").convert("RGBA"))
motiv = motiv.crop(motiv.getbbox())

for sprache, (satz1, satz2) in TEXTE.items():
    W, H = 1200, 630
    blatt = Image.new("RGB", (W, H), ZINK)
    d = ImageDraw.Draw(blatt)

    # Passerkreuze - die stille Randnotiz der Linie (Spiele/faltpuzzle/CLAUDE.md)
    arm, kreis = 20, 8
    for px in (40, W - 40):
        for py in (40, H - 40):
            d.line((px - arm, py, px + arm, py), fill=BLEI, width=1)
            d.line((px, py - arm, px, py + arm), fill=BLEI, width=1)
            d.ellipse((px - kreis, py - kreis, px + kreis, py + kreis), outline=BLEI, width=1)

    hoch = 430
    breit = int(round(hoch * motiv.size[0] / float(motiv.size[1])))
    klein = motiv.resize((breit, hoch), Image.LANCZOS)
    blatt.paste(klein, (84 + (380 - breit) // 2, (H - hoch) // 2), klein)

    x, rand_rechts = 500, W - 72
    d.text((x + 4, 120), u"L A S U R G L A S", font=mono, fill=BLEI)
    d.text((x, 166), u"Glasleger", font=titel, fill=TINTE)
    y = 360
    d.line((x + 4, y, x + 580, y), fill=BLEI, width=1)
    d.line((x + 4, y + 5, x + 580, y + 5), fill=BLEI, width=1)
    d.text((x + 4, 390), satz1, font=zeile, fill=TINTE)
    d.text((x + 4, 438), satz2, font=zeile, fill=TINTE)

    # Nichts darf ueber den Satzspiegel hinauslaufen - lieber hier scheitern.
    for text, schrift in ((satz1, zeile), (satz2, zeile), (u"Glasleger", titel)):
        gemessen = d.textlength(text, font=schrift)
        if x + 4 + gemessen > rand_rechts:
            raise SystemExit(u"zu breit: %s (%d > %d)" % (text, x + 4 + gemessen, rand_rechts))
        print(u"  %-44s %4d px" % (text, gemessen))
    blatt.save(B / f"og-{sprache}.png")
    print("og", sprache, blatt.size)

# --- Ladenabzeichen: nur kopieren, nie veraendern ----------------------------
# Werden erst eingeschaltet, wenn die App oeffentlich steht; bis dahin sagt die
# Seite „erscheint bald". Sie liegen trotzdem schon hier, damit das Einschalten
# ein Entkommentieren ist und keine Materialsuche.
for datei in ("google-play-badge-de.png", "google-play-badge-en.png",
              "apple-appstore-badge-de.svg", "apple-appstore-badge-en.svg"):
    if (Q / datei).exists():
        shutil.copy(Q / datei, B / datei)
    else:
        print("fehlt in _quelle:", datei)
print("fertig")
