# Endlektorat – Kopfkarte (`seiten/kopfkarte/`, DE + EN), 03.10.2026

Regeln: `Apps/CLAUDE.md`, Abschnitt „Endlektorat der Texte“. Datei beginnt mit `_` und wird nicht hochgeladen.

**Umfang:** alle sichtbaren Texte beider Seiten (Titel, Meta-Description, Open-Graph-Texte und -Alt, Navigation,
Held, Wegkarte samt SVG-Beschriftungen, Probierrunde in `data-texte`, So geht’s, Übungen, Bildunterschriften und
Alt-Texte, Hintergrund mit Belegen, Für wen, Preise, FAQ, Abschluss, Fußzeile), JSON-LD, HTML-Kommentare.

**Stand der App:** **nicht in Produktion.** Per API gelesen (03.10.): `production` leer, `alpha` und `internal`
= 3 (0.2.0). Store-Seite `play.google.com/…?id=de.kopfkarte.app` liefert 404. Deshalb `noindex`, kein Badge
(als Kommentar vorbereitet), „Erscheint bald bei Google Play“, kein `installUrl` im JSON-LD.

**Faktenabgleich (Prüfpunkt 4)** gegen Code 0.2.0 (Commit `ddd5b84`, nur gelesen) und Live-Store-Text de-DE/en-US:

| Aussage | Beleg |
|---|---|
| Zur Einführung alles kostenlos, beliebig viele Paläste | `ALLES_FREI = true` in `app/build.gradle.kts` (0.2.0); Store-Text de/en letzter Satz; String `kauf_einfuehrung` |
| Keine Werbung, kein Abo, kein Konto, Daten auf dem Gerät | String `ueber_text`; Store-Text „Fair und privat“ |
| Vier Übungen, 5–50 Begriffe, 10–100 Ziffern, 5–52 Karten | `Stufen.leiter` in `Auswertung.kt` |
| 380 Begriffe, „vom Anker bis zur Zitrone“ / „from anchor to zebra“ | `Wortbank.PAARE` (380 Paare, Anker/Zitrone/Zebra enthalten) |
| Abruf bei Begriffen mit gleich vielen Ablenkern; Karten erst Farbe, dann Wert | `RundenBauer.woerter`; String `abruf_farbe_waehlen` |
| Eigenes Tempo mit Stoppuhr oder getaktet | Strings `tempo_eigen`, `tempo_getaktet`, `tempo_eigen_hilfe` |
| Stufenvorschlag: fehlerfrei +1, unter 60 % −1, Start mit 5 Begriffen | `Stufen.vorschlag`, `Stufen.empfohlen` |
| Neues Handy: Paläste, Listen, Bildliste, Verlauf gehen mit Sicherung/Übertragung mit | `res/xml/datenrettung.xml` (`kopfkarte.json`) |
| Kein Internet nötig | keine Netzwerkzugriffe im Code, nur Play Billing |
| Probierrunde: Begriffe und Beispielpalast | 40 Paare wörtlich aus `Wortbank`, Stationen aus `beispiel_stationen` DE/EN; 5 Begriffe + 5 Ablenker wie `RundenBauer.woerter` |
| Bildbeschreibungen | gegen die Store-Screenshots DE/EN geprüft (Begriffe „Krawatte“/„hippo“, „Soße/Seide/Sahne“ bzw. „seas/suit/sun“) |

**Gedächtnisforschung – nur belegt, keine Wirkversprechen:**
- Herkunft (Simonides, Regel der Orte): Cicero, *De oratore* II, 351–354.
- Gedächtnissportler und räumliche Strategie: Maguire u. a., *Nature Neuroscience* 6 (2003) 90–95,
  doi:10.1038/nn988 – Abstract (PubMed 12483214) gelesen; die Seite gibt nur dessen Aussage wieder.
- Ausdrücklich: „Kopfkarte verspricht dir kein besseres Gedächtnis.“ Die Store-Formulierung „eine der …
  wirksamsten Merktechniken“ wurde **bewusst nicht** übernommen (kein Beleg auf der Seite).

**Geändert beim Lektorat:**
- Simonides-Satz hatte kein Verb („– und daraus die Regel“) und war ungenau → Hergang nach Cicero (Einsturz,
  Plätze der Toten), Regel als eigener Satz. EN entsprechend.
- „Du tippst die Antwort an – zwischen Ablenkern“ galt nicht für Zahlen und Karten → „bei Begriffen zwischen gleich
  vielen Ablenkern“.
- FAQ Stufenvorschlag präzisiert (60 %-Grenze wie im Code). EN „less than … was correct“ → „fewer than 60 percent of
  the locations were right“.
- Abkürzungen geschützt: „u. a.“, „v. Chr.“ mit schmalem geschütztem Leerzeichen, „S. 90“, „pp. 90“ geschützt.
- FAQ-Karten im Nachtband waren hell auf hell (Kontrast 1,2 : 1) → Textfarbe der Karte gesetzt.

**Typografie geprüft:** „…“ bzw. “…”, Apostroph ’, Gedankenstrich –, Auslassungspunkte …, Bis-Strich 00–99,
geschützte Leerzeichen vor € und %, keine Doppel-Leerzeichen. Anrede durchgehend „du“. Britische Schreibung im
Englischen (memorise, practise) wie im Store-Eintrag und in der App.

**Bewusst belassen:**
- Kein Preis für die Vollversion (Produkt `vollversion` steht in der Console auf 2,99 € / 2,89 $), weil er mit
  `ALLES_FREI` in keiner Version gilt und der Store-Eintrag „Zur Einführung ist alles kostenlos“ sagt.
- „Gedächtnissportler“ (generisches Maskulinum wie in App und Store).
- Datenschutz/Impressum auf Deutsch, auf der EN-Seite als „(German)“ gekennzeichnet.

**Vor dem Produktionsstart zu ändern:** `noindex` raus, Badge-Kommentare einschalten, `installUrl` ins JSON-LD,
„Erscheint bald“ und den Satz zum geschlossenen Test ersetzen, Preise neu gegen Code und API prüfen
(vor allem, wenn `ALLES_FREI` auf `false` geht).

## 23.10.2026: Produktionsstart nachgezogen (DE + EN)

Die App ist seit 19.10. in Produktion (Build 4 / 0.2.1, `ALLES_FREI = false`, vgl. `Apps/kopfkarte`-Gedächtnis),
die Werbeseite stand aber noch auf dem Vor-Produktions-Text. Nutzer hatte den 0-€-„Einführungspreis“ bemängelt.
Nachgezogen in beiden Sprachen:
- `noindex`-Meta + Kommentar entfernt, `installUrl` ins JSON-LD.
- Held + Abschluss: „Erscheint bald/Coming soon“ durch den echten Play-Badge-Link ersetzt; `stil.css` bekam dafür
  erst eine `.badge`-Breite (220 px) – vorher nur für den jetzt entfernten `.bald`-Hinweis gestylt.
- Preise: „Zur Einführung 0 €“ (stimmte mit `ALLES_FREI = true` in 0.2.0, nicht mehr mit 0.2.1) ersetzt durch das
  tatsächliche Modell – Gratis (1 Palast, Begriffe) + Vollversion 2,99 € einmalig, Preis gegen `store/eintrag.md`
  und die Play-Produktseite `vollversion` abgeglichen.
- FAQ „Wann erscheint Kopfkarte?“ gestrichen (beantwortet durch den Badge/„gibt es jetzt“).

## 05.12.2026: der App Store ist nachgezogen (DE + EN)

**Anlass:** Durchsicht der Wunderkammer nach der iOS-Einreichung von Wortgenau. Dabei
gemessen, welche Seite ein App-Store-Abzeichen trägt und welche App laut `_ios/apps.json`
live ist. Von elf Seiten fehlte es bei zweien – hier und bei Zunft der Sechs.

**Gegenprobe vor der Änderung, öffentlich und ohne Anmeldung** (iTunes-Lookup,
`https://itunes.apple.com/lookup?id=6821131720&country=de`): Kopfkarte steht seit dem **03.12.2026** im App Store, Fassung **0.3.0**, ab iOS 16, gratis, Deutsch und Englisch.

**Geändert (DE + EN):**

- Apple-Abzeichen neben dem von Play, an beiden Stellen (Held und Abschluss),
  in einem `.badges`-Rahmen wie auf den übrigen Seiten.
- **Die FAQ war überholt:** »Die iPhone- und iPad-Fassung ist in Arbeit und wird gerade
  getestet.« Jetzt mit Datum und Verweis.
- Titel und JSON-LD (`operatingSystem`) nennen beide Plattformen.
- Der Hinweis unter den Abzeichen sagte »Für Android-Handys und -Tablets«.
- Die Gerätewechsel-FAQ kannte nur die Android-Sicherung – jetzt beide, iCloud mitgenannt,
  und der Kauf ist als an den jeweiligen Laden gebunden benannt.
- Das Preis-Kleingedruckte sagte »der Preis, den **Google Play** beim Kauf anzeigt« –
  jetzt »der jeweilige Laden«. Die genannten 2,99 € gelten in beiden Läden
  (`kopfkarte/docs/ENDABNAHME.md` E8: »Preis 2,99 €, de-DE und en-US«).

**Prüfpunkt 4 (inhaltlich wahr):** Maßstab war der ausgelieferte Apple-Store-Text
(`kopfkarte/store/appstore/de-DE/description.txt`). Der Vergleich mit dem Play-Text ergab genau **einen** Unterschied: den Preissatz (Play nennt den Betrag, Apple nicht). Der Funktionsumfang
ist derselbe – deshalb steht dieser Satz jetzt in der FAQ.

**Gesehen, nicht nur gebaut:** beide Seiten lokal ausgeliefert und im Browser gemessen –
Play-Abzeichen 220 px breit, 85 px hoch, Apple-Abzeichen daneben, beide Bilder geladen, kein
Querlauf. HTML gegengeprüft (keine offenen Elemente), CRLF der Dateien erhalten.
