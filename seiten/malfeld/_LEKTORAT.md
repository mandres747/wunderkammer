# Endlektorat – Malfeld-Seite

## 29.11.2026 – das Üben steht jetzt auch in der Tabletgalerie

Anlass: Android **0.9.2 (23)** ist bei Google in Prüfung und löst die heute live
gegangene 22 ab, sobald sie durch ist. Damit ist
Befund #725 draußen – die Lernkarte mit schlankem Kopf liegt im Querformat mittig statt
zweispaltig mit leerer linker Hälfte. Bis dahin zeigte die Seite auf dem Tablet nur Reise
und Brüche: **nicht aus Versehen.** Ein Bild des Übens hätte die halbleere Fläche
beworben, und zwar wahrheitsgemäß – nur eben als Werbung für einen Fehler.

Neuer Text (Punkt 1–3 und 5 des Endlektorats, Punkt 4 am Bild gegengelesen):

| Stelle | Text | Geprüft gegen |
|---|---|---|
| Bildunterschrift, drittes Tabletbild | „Auf dem Tablet: Üben mit Korrektur am Punktefeld“ | Form wie die Nachbarn („Auf dem Tablet: …“), Begriffe „Üben“ und „Punktefeld“ wie in App und Store |
| Alternativtext | Frage, Ergebniszeile, Rückmeldesatz und das Punktefeld aus zwei Blöcken | Wort für Wort am Bild `store/assets/screenshots-0.9.2/tablet10/02_ueben.png`; Malpunkt · mit geschützten Leerzeichen wie überall sonst |

**Bewusst so:** Der Alternativtext nennt die Zahlen der Aufgabe (4 · 7 = 28, getippt 24),
nicht den Fortschrittssatz „4 von 10 kannst du schon“. Er beschreibt, was zu sehen ist,
und soll keine zweite Werbezeile sein.

**Layout:** Drei Bilder in einem Zweispalter lassen eines allein. Das letzte nimmt deshalb
beide Spalten und sitzt mittig in derselben Breite (`stil.css`, Regel mit Begründung) –
eine leere Spalte neben ausgerechnet diesem Bild wäre eine unfreiwillige Pointe.


## 28.11.2026, abends – was die Einreichungen an der Seite ändern

Anlass: iOS 1.1 (21.1) und Android 0.9.1 (22) sind eingereicht, und bei Apple gibt es seit
heute die 7-Tage-Testphase. Geprüft wurde Punkt 4 des Endlektorats – **jede Behauptung
gegen den Laden, in dem sie gilt**, und diesmal gegen *beide* Läden.

| Stelle | Vorher | Jetzt | Warum |
|---|---|---|---|
| Fragen, „Gibt es Malfeld fürs iPhone?“ | „das neue ‚Üben‘ … kommt zuerst auf Android und danach dort“ | „… für iPhone und iPad ist es eingereicht und kommt, sobald Apple die Version freigegeben hat – zusammen mit dem Monatsabo“ | Der Vorbehalt stimmte, war aber unbestimmt. „Eingereicht“ ist prüfbar; ein Datum verspreche ich nicht, denn Apples Prüfdauer kennt niemand |
| Preise, Kleingedrucktes | „Ein Abo lässt sich jederzeit in Google Play kündigen“ | Gratistage **in beiden Läden**, Einführungspreis **nur bei Google Play**, Kündigen in Play *und* in den iPhone-Einstellungen | Seit heute haben beide Abos auch bei Apple sieben Gratistage. Den Jahres-Einführungspreis von 19,99 € gibt es dort nicht: Apple lässt je Abo **ein** Einstiegsangebot zu, und das ist die Testphase |
| Fragen, „Braucht die App Internet?“ | „nur für Käufe über Google Play“ | „… über Google Play oder den App Store“ | Die Seite wirbt seit Oktober für beide Plattformen |
| Fragen, „neues Gerät“ | „Käufe hängen am Google-Konto“ | „am Google- bzw. Apple-Konto“ | Dasselbe |
| Preise, Fußnote | „Stand Oktober 2026“ | „Stand November 2026“ | – |

**Bewusst nicht geändert:** Die Preistabelle nennt weiter alle drei Wege ohne Plattform-Vermerk.
Das Monatsabo ist bei Apple noch in Prüfung; stehen bleibt es trotzdem, weil die Fußnote jetzt
sagt, wo was gilt, und die Frage daneben das Monatsabo ausdrücklich nennt.

**War offen, am 29.11.2026 geschlossen:** Die Seite versprach das Üben an sechs Stellen und
zeigte es in **keinem einzigen Bild** – die Galerie stammte aus dem Store-Satz 0.8.1 (Start,
Reise, Frei erkunden, Zahlenraum, Zahlenstrahl, Brüche). Jetzt steht das Üben an **zweiter**
Stelle der Handy-Galerie: 4 · 7, getippt 24, darunter das in zwei Blöcke getrennte Punktefeld
und der Satz, woher die 28 kommt – also genau das, was die Seite mit „mit dem Feld als
Korrektur“ verspricht. Aufgenommen am Emulator in 1080×1920 wie der übrige Satz, nicht aus dem
Prüf-Screenshot vom 27.11. (1080×2400, Aufgabe 1·7, fremde Gerätehöhe). Dasselbe Bild steht seit
heute im Play-Eintrag; damit ist auch APMS-Punkt **O8** (Befund #674) zu.

**Weiter offen – und seit dem Abend des 29.11.2026 mit Grund:** Die Tablet-Galerie zeigt zwei
Bilder (Reise, Brüche) und das Üben nicht. Beide sind 10-Zoll-Aufnahmen quer, und genau dort
sieht der Übungsbildschirm schlecht aus: ab 700 dp legt die App den Kopf links und die Bühne
rechts, beim Üben bleibt die linke Hälfte leer (Befund **#725**, dazu der zurückgestellte
**#717** vom iPad). Ein Bild davon würde der Seite schaden, nicht helfen. Im Play-Eintrag hat
der **7-Zoll-Satz** das Üben seit demselben Tag – hochkant, einspaltig, dort stimmt das Bild.
**Nachtrag vom selben Abend:** #725 ist in **0.9.2** behoben – der Übungsbildschirm liegt im
Querformat jetzt als mittige Karte statt in zwei Spalten, und das 10-Zoll-Bild ist aufgenommen
(`malfeld/store/assets/screenshots-0.9.2/tablet10/`). In die Galerie kommt es trotzdem erst,
wenn 0.9.2 veröffentlicht ist: Die Seite wirbt für die App, die man heute laden kann, und das
ist 0.9.0. Dann in einem Zug mit dem Play-Satz.

---

# Endlektorat – Malfeld-Seite (`seiten/malfeld/`), 03.10.2026

Nur Deutsch: Der Store-Eintrag hat kein en-US → keine `/en/`.

**Status: noch nicht in Produktion.** Track `production` = 0.8.1 (15), Erstrelease, liegt in der Google-Prüfung;
die öffentliche Store-Seite liefert 404 (curl 03.10.). Deshalb: `<meta name="robots" content="noindex">`,
„Erscheint bald bei Google Play“ statt Badge (Badge-HTML als Kommentar an beiden Stellen), FAQ „Wann gibt es …“.
Code-Stand = malfeld `main` 35f919f (versionCode 15, versionName 0.8.1).

**Umfang:** alle sichtbaren Texte (Titel, Meta-Description, OG-Texte und -Alt, Navigation, Held, Probier-Feld
samt Rückmeldungen in `probier.js`, So geht’s, Was drin ist, Lehrplan-Kasten, Bildunterschriften und Alt-Texte,
Für wen, Preise, Fragen, Abschluss, Fußzeile), JSON-LD.

## Faktenabgleich (Prüfpunkt 4)

| Aussage | Beleg |
|---|---|
| Punktefeld, Zerlegen, Tausch-, Umkehr-, Quadrataufgaben, „Ein Bild, vier Aufgaben“, Vorlesen-Taste | Store-Text de-DE (API); Screenshots 0.8.1 |
| Themen und Klassenangaben (ZR 20 Kl. 1, ZR 100 Kl. 2, Stellenwert 2–6, Schriftlich 3–4, Teiler/Brüche/Negativ 5–6) | `EinstufungScreen.kt` `ModulKarte(…)` |
| Stellenwert- und Bruch-Inhalte, Prozentstreifen als Ausblick Kl. 7 | Store-Text; Versionshinweise 15; `docs/business/12_AUSBAU_STELLENWERT_BRUCH.md` |
| Gratis: Einstufung, Reihen ·1 ·2 ·4 ·5 ·10 + Quadrate, je Thema 3 Karten und 3 Übungen | `billing/Freischaltung.kt` (`FREIE_REIHEN`, `FREIE_KARTEN_JE_MODUL`); `PlusScreen.kt` Umfangszeile |
| Plus monatlich 3,99 € mit 7 Tagen Test | API: `plus_monatlich`/`monatlich` DE 3,99 EUR, Angebot `testphase-7-tage` ACTIVE (P7D frei) |
| Plus jährlich 24,99 €, 7 Tage Test, 1. Jahr 19,99 € | API: `plus_jaehrlich` DE 24,99 EUR; Angebot `start-19-99` ACTIVE: P7D frei, dann P1Y −20 %; Regel „thisSubscription“ = nur Neuabschluss; `BillingManager.bestesAngebot` wählt das Testangebot |
| Einmalkauf „Malfeld komplett“ 39,99 € | API: `einmalkauf_komplett` ACTIVE, DE 39,99 EUR |
| Plus/Einmalkauf für alle Kinder des Geräts, Erwachsenen-Sperre, „Käufe wiederherstellen“ | Store-Text; `ParentalGateway.kt`; `PlusScreen.kt` |
| Familiensprache EN/TR/AR/UK/RU | `didaktik/Zahlwort.kt` `enum class Sprache` |
| Ruhiger Modus „ersetzt keine Förderung“ | `ElternbereichScreen.kt` (wörtlich), Store „keine Therapie“ |
| Umzugskoffer, mehrere Kinder, „Ich kann“-Sätze, Einmaleins-Karte, „Fertig für heute“ | Store-Text; `ElternbereichScreen.kt` |
| Klassenmodus mit Pilot-Code | Store-Text; `KlassenmodusAnsicht.kt` |
| Lehrplan-Zitate | `malfeld-app/docs/business/10_ROADMAP_UND_RECHERCHE.md` §3.1 (wörtlich aus Lehrplan Mathematik Primarstufe NRW 2021; KMK 2022); Sek I: §3.2 und `12_AUSBAU…` §5 |
| Probier-Feld | Mechanik „Teile geschickt“ der App (Screenshot 02); Kernaufgaben ·1 ·2 ·5 ·10 wie `FREIE_REIHEN`/Store-Text |

## Geändert beim Lektorat
- „Mit ‚Merken‘ werden die Aufgaben danach sicher“ → „‚Merken‘ übt die abgeleiteten Aufgaben danach ein“ (kein Erfolgsversprechen).
- „nur beim ersten Abschluss“ → „beim ersten Abschluss des jeweiligen Abos“ (Play-Regel `thisSubscription`).
- Probier-Titel „teile geschickt!“ → „geschickt teilen“ (Seite siezt Erwachsene durchgehend; Nutzerentscheidung 26.09.).
- Formeln mit geschützten Leerzeichen (`4 · 6` brach am Handy zwischen 4 und ·).
- Fakten im Held nicht mehr als umrandete Kästen (wirkten wie Knöpfe), sondern mit Leuchtstift-Unterstrich.
- Dunkles Design: Leuchtstift-Strich unter statt durch die hellen Titelbuchstaben (Lesbarkeit).

**Typografie** maschinell geprüft: keine geraden Anführungszeichen, keine Doppel-Leerzeichen, Gedankenstrich –,
Malpunkt ·, geschützte Leerzeichen vor € und in Formeln.

## Bewusst belassen / weggelassen
- Preise stehen auf der Seite (im Store-Text bewusst nicht) – mit „Stand Oktober 2026“ und Verbindlichkeitssatz.
- Keine Wirkversprechen („vergisst es nicht wieder“ aus dem Store nicht übernommen), Rechenschwäche nur mit „keine Therapie“.
- Lehrwerksnamen nicht genannt (wie im Store, Prüfbericht Eltern 24.09.).
- Plättchenfarben Rot/Blau aus der Canva-Feature-Grafik, nicht die Salbeigrün-Punkte der App-Oberfläche.
- Kein Sprachwechsel (keine EN-Seite). Kontakt überall `kontakt@wunderkammer-apps.de`.

## Wenn die App live ist
1. `curl` auf die Store-Seite (200), Version prüfen.
2. In `index.html`: robots-Zeile + Kommentar oben entfernen, beide „Erscheint bald“-Blöcke durch die auskommentierten
   Badges ersetzen (`.badge` in `stil.css` ergänzen: `display:inline-block; width:230px`), FAQ „Wann gibt es …“ streichen,
   Satz unter den Bildern („zur Veröffentlichung eingereicht“) und Schluss-Vorspann anpassen.
3. `seiten/hochladen.sh malfeld --sauber`.
