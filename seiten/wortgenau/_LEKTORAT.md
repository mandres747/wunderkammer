# Endlektorat Wortgenau-Seite – `seiten/wortgenau/` (DE + EN), 03.10.2026

**Umfang:** alle sichtbaren Texte beider Seiten (Titel, Meta-Description, Open-Graph-Texte und -Alt,
Navigation, Held, „Erscheint bald“, RSVP-Probe samt Probetext, Zonen- und Knopftexten, So geht’s,
Forschungsleiste, Funktionen, Bildunterschriften und Alt-Texte, Für wen, Preise, FAQ, Abschluss, Fußzeile), JSON-LD.

**Stand:** Wortgenau ist **nicht öffentlich** bei Google Play (Webseite des Eintrags: „Nicht gefunden“, 03.10.).
Per API steht 1.0.3 (18) im Track `production` – eingereicht 01.10. nach Ablehnung von 17, Prüfung läuft.
Deshalb `noindex`, „Erscheint bald bei Google Play“, Badge als Kommentar.

**Faktenabgleich (Prüfpunkt 4)** gegen 1.0.3 (18) (Branch `master` be7aa15) und Store-Text de-DE/en-US (API):

| Aussage | Beleg |
|---|---|
| 5 eigene Dokumente gratis, Klassiker zählen nicht, nie gesperrt | `Freemium.kt` (`FREE_DOCUMENT_LIMIT`, `UNCOUNTED_ORIGINS`, „Nichts wird gelöscht“) |
| EPUB/PDF/DOCX/FB2/HTML/Ordner nur Vollversion | `Freemium.PRO_ORIGINS` |
| Vorlesen, 2–3 Wörter, Fixations-Hervorhebung, Statistik, Stufen ab 3, Lesezeichen, Sicherung = Vollversion | `ProFeature` |
| Barrierefreiheit nie hinter Kaufschranke | `ProFeature`-Kommentar, Store-Text |
| 24 Klassiker (16 DE, 8 EN), Download von Project Gutenberg | `classics.json`, `ClassicsCatalog.download` |
| 350 / 400 WPM, Voreinstellung 250 | `Timing.kt` `SAFE_WPM`, `GIST_WPM`, `DEFAULT_WPM`; String `wpm_zone_gist` |
| Erkennungspunkt und Zeitregel der Probe | `Orp.kt`, `Timing.durationMs` (ohne Rampe/Seltenheit) nach `probier.js` portiert |
| Augenpausen-Hinweis, Lautstärketasten, TalkBack-Aktionen, Ordner-Verknüpfung | Strings/Code auf `master` |
| Vollversion 4,99 € / $4.89 | `onetimeproducts` `pro_freischaltung` (API, DE/US) |
| „Kauf wiederherstellen“ / „Restore purchase“ | String `pro_restore` |
| Android 8, Oberfläche DE/EN | `minSdk = 26`, `values` + `values-de` |

**Geändert beim Lektorat:**
- FAQ neues Handy: Sicherung als Datei ist Vollversion → „Mit der Vollversion nimmst du auch deine Bibliothek … mit“.
- „Für Android-Handys und -Tablets“ → „Für Android ab Version 8“ (Tablets nicht belegt).
- Für wen/Training: Hinweis ergänzt, dass Stufe 3–10 zur Vollversion gehören.
- FAQ Internet: ehrlich „Klassiker beim ersten Öffnen von Project Gutenberg laden“ (Screenshot-Text sagt
  „direkt in der App“ – auf der Seite nicht übernommen).

**Typografie geprüft:** „…“ bzw. “…”, Apostroph ’, Gedankenstrich –, ≈, geschützte Leerzeichen vor €,
keine geraden Anführungszeichen, keine Doppel-Leerzeichen (maschinell).

**Bewusst belassen / weggelassen:**
- Vokabelblitz (1.1.0, Branch `feature/vokabelblitz`, nicht eingereicht) – weggelassen.
- Seite trägt die Gestaltung „Fokuslinie“ (Store-Icon, Feature-Grafik, Lexend). 1.0.3 hat in der App noch die
  alte blaue Oberfläche mit Systemschrift; Lexend und die neue Palette kommen erst mit 1.1.0. Die Seite behauptet
  nichts über die Oberflächenschrift.
- Probetext ist eigener Text (erklärt die App), keine Inhalte aus dem App-Repo.
- Preise „Stand Oktober 2026“ – bei Erscheinen und bei Preisänderung prüfen.

---

# Endlektorat Forschungsseite – `forschung/` und `en/research/`, 29.11.2026

**Umfang:** beide neuen Unterseiten vollständig (Titel, Meta-Description, Open-Graph, Navigation,
Vorspann, „Kurz gesagt", elf Abschnitte, Zahlenleiste, Karten, Quellenliste mit 19 Einträgen,
Abschluss, Fußzeile), JSON-LD `Article` und `BreadcrumbList`, dazu die geänderten Stellen auf
`index.html` und `en/index.html`.

**Nachweise (Prüfpunkt 4).** Alle 19 Quellen maschinell gegen Crossref geprüft, die medizinischen und
psychologischen zusätzlich gegen PubMed (`esearch` über DOI). Dabei drei Fehler im Rechercheheft des
App-Repos (`wortgenau/docs/01_RECHERCHE_WISSENSCHAFT.md`) gefunden und hier richtiggestellt:

| Stelle | Falsch | Richtig |
|---|---|---|
| Castelhano & Muter 2001 | DOI 10.1080/01449290110066288 (404) | 10.1080/01449290110069400 |
| Öquist & Goldstein 2003 | DOI …00039-5 (404) | 10.1016/S0953-5438(03)00039-0 |
| Aquilante u. a. 2001 | nur PubMed-Nummer, DOI geraten | 10.1097/00006324-200105000-00012, S. 290–296 |

Fine, Peli & Reeves 1997 trägt 10.1016/S0042-6989(97)00051-5 (nicht …00085-1) und heißt
„Simulated cataract does not reduce the benefit of RSVP".

**Die 350er-Grenze ist schwächer belegt, als die Hauptseite sie führte.** Sie stammt aus einer
einzigen Arbeit (Di Nocera u. a. 2018), die das Rechercheheft selbst nur im Abstract kennt; der
Volltext liegt hinter einer Bezahlschranke, und der Hochschulserver mit einer Fassung weist
automatische Abrufe ab (geprüft 29.11.2026). Der Titel spricht ausdrücklich vom *schlussfolgernden*
Verständnis, während Benedetto u. a. 2015 beim *wörtlichen* Verständnis schon bei 250 WPM einen
Unterschied fanden. Geändert wurde deshalb auf beiden Hauptseiten:

- Zahlenleiste: „Das Verständnis bleibt erhalten" → „Bis hierher fand **eine** Studie keinen
  bedeutsamen Verständnisverlust"; englisch entsprechend.
- FAQ „Lese ich damit dreimal so schnell?": aus „Studien zeigen" wurde „Eine Studie fand … eine
  andere fand beim wörtlichen Verständnis schon bei 250 einen Unterschied", mit Link.

Die Zonentexte des Probier-Widgets bleiben unverändert – sie geben die Beschriftung in der App
wieder, nicht eine Behauptung der Website.

**Ton und Anrede:** durchgehend „du", wie auf beiden Hauptseiten. Keine Wirkversprechen; der
Abschnitt zu OpenDyslexic sagt ausdrücklich, dass zwei Studien **keine** Verbesserung fanden, und
die App führt die Schrift trotzdem.

**Technische Prüfung (MUSTER.md, Schritt 6).** Playwright, 390 und 1440 px, hell und dunkel, DE und
EN – acht Zustände, alle sauber: `scrollWidth == innerWidth`, genau eine `h1`, 19 Quelleneinträge,
36 Quellenanker mit vorhandenem Sprungziel, Lexend geladen, keine Anfrage außerhalb der eigenen
Domain, keine Konsolenfehler. Bilder in `seiten/_pruefung/wortgenau-forschung-*.png`.

**Bewusst belassen:** die Hero-Titelgröße (`clamp(2.9rem, 10vw, 5rem)`) gilt auch für den langen
Seitentitel – genauso hält es die DeepWave-Forschungsseite; eine eigene kleinere Größe wäre eine
Abweichung von der Linie ohne Not.

**Nicht erwähnt:** der Vokabelblitz und die Paketsprache „Fremdwörter (Deutsch)" (Idee #217). Beides
liegt im Zweig `feature/vokabelblitz` und nicht in der Produktionsversion – `MUSTER.md` verbietet
Funktionen unveröffentlichter Zweige auf den Werbeseiten.
