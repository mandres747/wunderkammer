# -*- coding: utf-8 -*-
u"""Sichtpruefung der Seite „Glasleger" – Bilder und Messwerte, hell und dunkel.

Dieselbe Regel wie bei den Ladenbildern der App: **am gerenderten Bild entscheiden,
nicht am Code.** Deshalb beide Modi und beide Breiten, und deshalb auch der
halb bearbeitete Zustand des Probierfelds (`_grundgeruest/TESTLESER.md`, Belegsatz).

Aufruf (lokaler Server muss laufen):
    python -m http.server 8976 --bind 127.0.0.1    # im Ordner seiten/glasleger
    python seiten/glasleger/_pruefen.py
Die Bilder landen in seiten/_pruefung/ (gitignoriert).
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

WURZEL = "http://127.0.0.1:8976"
ZIEL = Path(__file__).resolve().parent.parent / "_pruefung"
ZIEL.mkdir(parents=True, exist_ok=True)

SEITEN = {"de": WURZEL + "/", "en": WURZEL + "/en/"}
BREITEN = [390, 1440]

MESSUNG = """() => {
  const ueber = [...document.querySelectorAll('body *')].filter(e => {
    const b = e.getBoundingClientRect();
    return b.width > 0 && b.right > innerWidth + 1 && !e.closest('.galerie');
  }).map(e => e.tagName + '.' + (e.className || ''));
  // Gemessen werden eigenstaendige Bedienelemente. Verweise im Fliesstext sind
  // keine Tippflaechen im Sinne der 44-px-Regel – sonst meldet jede Fussnote.
  const klein = [...document.querySelectorAll('a, button, summary')].filter(e => {
    const b = e.getBoundingClientRect();
    return b.width > 0 && b.height > 0 && b.height < 44 && !e.closest('.fuss, .kopf, p, li');
  }).map(e => e.textContent.trim().slice(0, 28) + ' h=' + Math.round(e.getBoundingClientRect().height));
  return {
    quer: document.documentElement.scrollWidth > innerWidth + 1,
    scrollW: document.documentElement.scrollWidth,
    ueberbreit: ueber.slice(0, 6),
    kleine_ziele: klein.slice(0, 6),
    h1: document.querySelectorAll('h1').length,
    bilder_kaputt: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src),
  };
}"""

fehler = 0
with sync_playwright() as p:
    browser = p.chromium.launch()
    for sprache, url in SEITEN.items():
        for breite in BREITEN:
            for modus in ("light", "dark"):
                seite = browser.new_page(viewport={"width": breite, "height": 900}, color_scheme=modus)
                seite.goto(url, wait_until="networkidle")
                seite.evaluate("""() => new Promise(r => {
                    document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
                    setTimeout(r, 400);
                })""")
                werte = seite.evaluate(MESSUNG)
                name = f"glasleger-{sprache}-{breite}-{modus}"
                seite.screenshot(path=str(ZIEL / f"{name}.png"), full_page=True)
                marken = []
                if werte["quer"]:
                    marken.append("QUERSCROLL")
                if werte["ueberbreit"]:
                    marken.append("UEBERBREIT " + "; ".join(werte["ueberbreit"]))
                if werte["kleine_ziele"]:
                    marken.append("KLEIN " + "; ".join(werte["kleine_ziele"]))
                if werte["h1"] != 1:
                    marken.append("H1=%d" % werte["h1"])
                if werte["bilder_kaputt"]:
                    marken.append("BILD " + "; ".join(werte["bilder_kaputt"]))
                fehler += len(marken)
                print(name, "scrollW=%d" % werte["scrollW"], " | ".join(marken) or "ok")
                seite.close()

    # Der halb bearbeitete Zustand: einmal gewendet, einmal gedreht – weder Anfang noch Ende.
    seite = browser.new_page(viewport={"width": 390, "height": 900})
    seite.goto(SEITEN["de"], wait_until="networkidle")
    seite.click('[data-griff="wenden"]')
    seite.click('[data-griff="drehen"]')
    seite.locator(".werkbank").screenshot(path=str(ZIEL / "glasleger-de-probierfeld-halb.png"))
    print("glasleger-de-probierfeld-halb", seite.locator("[data-meldung]").inner_text()[:40])
    seite.close()
    browser.close()

print("Befunde:", fehler)
sys.exit(1 if fehler else 0)
