# Endlektorat DeepWave-Seite – Unterseiten `forschung/` und `en/research/`, 28.11.2026

**Anlass:** Nutzerauftrag vom 28.11.2026 – „die deepwave-unterseite … inhaltlich ausgebaut … und
binaural-studien etc. sammelt und verlinkt, damit die Reichweite erhöht wird.“ Entscheidung des
Nutzers: **eigene Unterseite** statt Abschnitt, **DE und EN**.

**Umfang:** beide neuen Seiten vollständig (Titel, Meta-Description, Open-Graph, JSON-LD `Article`
und `BreadcrumbList`, Brotkrume, Fließtext, Kartenraster, Quellenliste, Abschluss, Fußzeile), dazu
auf beiden Startseiten die neue Navigationszeile und je zwei ergänzte Absätze („Ehrlich gesagt“ /
„To be honest“ und die FAQ-Antwort zur Wirkung), neu `robots.txt`, ergänzt `sitemap.xml`.

**Faktenabgleich (Prüfpunkt 4).** Jede Zahl auf der Seite stammt aus einer benannten Arbeit; die
Nachweise wurden **maschinell** gegen PubMed (NCBI E-utilities, `esummary` und `efetch`) und für
eine Quelle gegen Crossref geprüft – Autoren, Zeitschrift, Band, Heft, Seiten, Jahr und DOI.

| Aussage auf der Seite | Beleg |
|---|---|
| Schwebung entsteht im Gehör, nicht in der Luft | Oster 1973, Sci Am 229(4):94–102 (PMID 4727697) |
| Meta-Analyse: 22 Studien, 35 Effektstärken, g = 0,45; Zeitpunkt wichtig; Maskierung unnötig | Garcia-Argibay u. a. 2019, Psychol Res 83(2):357–372 (PMID 30073406) |
| 14 EEG-Studien: 5 dafür, 8 dagegen, 1 gemischt | Ingendoh u. a. 2023, PLOS ONE 18(5):e0286023 (PMID 37205669) |
| Gedächtnis/Aufmerksamkeit: fast mittlerer Effekt, widersprüchliche Einzelbefunde | Basu & Banerjee 2023, Psychol Res 87(4):951–963 (PMID 35842538) |
| starke Belege **gegen** Beta-Beats bei Daueraufmerksamkeit | Robison u. a. 2022, Psychol Res 86(3):808–822 (PMID 33978805) |
| Schlaf: doppelblind, randomisiert, 43 Abschlüsse, „minimale Effekte“ | Bang u. a. 2019, J Clin Psychopharmacol 39(5):499–503 (PMID 31433343) |
| Theta verändert die absolute Theta-Leistung (EEG, nicht Schlafqualität) | Bavafa u. a. 2023, Basic Clin Neurosci 14(3):331–340 (PMID 38077174) |
| 15 Studien; Angst SMD −1,38 (14 Studien, n = 1047, I² = 91,6 %); Schmerz SMD −0,61 (5 Studien, n = 433) | Xiong u. a. 2025, Complement Ther Med 95:103299 (PMID 41176178, Abstract gelesen) |
| Schmerz: 16 RCT, meist hohes Verzerrungsrisiko, GRADE niedrig bis sehr niedrig, Meta-Analyse unangebracht | Shamsi u. a. 2024, BMC Complement Med Ther 24(1):34 (PMID 38216943, Abstract gelesen) |
| Zahnarzt-Angst vor dem Eingriff | Isik u. a. 2017, Br J Oral Maxillofac Surg 55(6):571–574 (PMID 28325532) |
| Weiterlesen: Angst und Depression | Baseanu u. a. 2024, Appl Sci 14(13):5675 (Crossref, **ohne** Ergebnisaussage auf der Seite) |

**Bewusst nicht behauptet.** Zu **isochronen Tönen** haben wir in PubMed keine vergleichbare
Übersichtsarbeit gefunden; das steht so auf der Seite, statt eine zu erfinden. Die oft zitierte
Angabe, Oster habe Trägertöne unter 1000 Hz als Bedingung genannt, haben wir **weggelassen** –
sie stand nur in Sekundärliteratur. Kein Satz behauptet eine Wirkung von DeepWave; der Hinweis
„kein Medizinprodukt“ steht auf beiden Seiten und schließt ausdrücklich mit ein, dass die
referierten Arbeiten andere Menschen und andere Töne betreffen.

**Anrede (Prüfpunkt 2).** Die deutsche Fassung siezte zunächst – falsch, die DeepWave-Seite duzt.
An **zehn** Stellen auf „du“ umgestellt und maschinell gegengeprüft.

**Typografie (Prüfpunkt 3).** Maschinell geprüft: keine geraden Anführungszeichen und keine geraden
Apostrophe im sichtbaren Text, Gedankenstriche durchgehend –, Spannen mit Halbgeviert (357–372).

**Technik.** Beide Seiten gegen einen lokalen Server im Browser angesehen; Tag-Struktur, alle internen
Verweise und die Sprungmarken `#q1`…`#q11` maschinell geprüft, keine toten Verweise. Die Quellenliste
bekam in `stil.css` eine eigene Marke (`.liste--quellen`), weil die Wellenmarke der App die Nummern
verdeckte, auf die der Text mit „Quelle 8“ verweist; lange DOI-Adressen dürfen umbrechen.

**Reichweite.** Dabei gefunden und behoben: Die **DeepWave-Unterdomain stand überhaupt nicht in der
`sitemap.xml`** – nur die Datenschutzseite auf der Hauptdomain. Jetzt vier Adressen eingetragen
(DE, EN und beide Forschungsseiten); `seiten/deepwave/robots.txt` neu angelegt, nach dem Muster der
übrigen Seiten.

# Endlektorat DeepWave-Seite – `seiten/deepwave/` (DE + EN), 03.10.2026

**Umfang:** alle sichtbaren Texte beider Seiten (Titel, Meta-Description, Open-Graph-Texte und -Alt,
Navigation, Held, Schwebungs-Probe samt Statustexten und ARIA-Beschriftungen, So geht’s, „Ehrlich gesagt“,
Funktionen, Bildunterschriften und Alt-Texte, Für wen, Preise, FAQ, Abschluss, Fußzeile), JSON-LD.

**Faktenabgleich (Prüfpunkt 4)** gegen Produktion **1.5.0 (12)** (Track `production` per API 03.10.,
Play-Webseite „Aktualisiert am 26.09.2026“), Live-Store-Text de-DE/en-US (API) und Code Tag `v1.5.0`:

| Aussage | Beleg |
|---|---|
| Über 30 Presets, 9 Kategorien | `Preset.kt`: 35 freie Presets in 9 freien Kategorien |
| Atemführung mit vier Mustern Box, 4-7-8, beruhigend, energetisch | `BreathingGuide.kt` `BreathingPattern` |
| Solfeggio 396–963 Hz | `Preset.kt` `carrierOverride` 396…963 |
| Rosa/braunes Rauschen als Hintergrund einer Phase (gratis) | `BackgroundNoise { NONE, PINK, BROWN }` in `Phase` |
| 3 eigene Presets gratis, Premium unbegrenzt | `Access.FREE_CUSTOM_PRESETS = 3` |
| Mixer 8 Klänge, in Echtzeit erzeugt | `AmbientSound.kt` (8 Einträge), `AmbientEngine.kt` „no audio assets“ |
| Premium 3,99 € / $3.79, Klangwecker und Rhythmus-Spur je 1,99 € / $1.89, Komplettpaket 5,99 € / $5.49 | `monetization.onetimeproducts` (API, DE/US) |
| Komplettpaket nur, solange kein Teil besessen wird | `Access.offerBundle = … owned.none { … }` |
| Frühere Käufer behalten Premium | `Access.FREEMIUM_VERSION_CODE`, Store-Text |
| „Kauf wiederherstellen“ / „Restore purchase“ | Strings `wake_restore`, `rhythm_restore` |
| Android 8 | `minSdk = 26` |
| Sprachen DE/EN | `locales_config.xml` |
| Offline, Internet nur für Käufe | Datenschutzerklärung 1.5 (live), Manifest |
| GPL-3.0, Quellcode auf GitHub | Store-Text; https://github.com/mandres747/DeepWave (200) |

**Geändert beim Lektorat:**
- FAQ Internet: „die Klänge des Mixers stecken in der App“ war falsch (sie werden synthetisiert) → „entstehen in Echtzeit auf deinem Gerät“.
- Datenschutz-Links: DE-Seite → `deepwave/datenschutz.html` (deutsche Fassung), EN-Seite → `deepwave/` (englische Fassung, daher ohne „(German)“).
- Wirkung: keine Aussage „besserer Schlaf“/„tiefere Konzentration“ (so steht es noch im Live-Store-Text) und nicht
  „Dein Gehirn folgt dem Rhythmus“ (Onboarding-Text) – stattdessen Anlässe (Einschlafen, Arbeiten, Entspannen)
  und der Abschnitt „Ehrlich gesagt“: Wirkung wissenschaftlich nicht geklärt, kein Medizinprodukt.

**Typografie geprüft** (maschinell + Durchsicht): „…“ bzw. “…”, Apostroph ’, Gedankenstrich –, geschützte
Leerzeichen vor €, keine geraden Anführungszeichen im sichtbaren Text, keine Doppel-Leerzeichen.

**Bewusst belassen / weggelassen:**
- Anglizismen wie in der App: Preset, Session, Sleep-Timer, Ambient-Mixer (ein Ding, ein Wort – wie Store und App).
- Nicht beworben: einzelne Preset-Namen mit fragwürdigen Versprechen (Luzides Träumen, OBE Monroe-Methode),
  „Brain-Entrainment“, F-Droid (Aufnahme noch offen), Tablets (keine Tablet-Screenshots, nicht geprüft).
- Probe auf der Seite: 200 Hz links, 200 Hz + 2–12 Hz rechts, Lautstärke 0,12, Ein-/Ausblenden, Stopp nach 60 s;
  Text sagt nur, was man hört, keine Wirkung.
- Preise „Stand Oktober 2026“ – bei Preisänderung nachziehen.

---

## Nachtrag 17.11.2026 – zwei Läden statt einem

**Anlass:** iOS 1.5.2 ist seit dem 17.11.2026 im App Store (DE und US, Apple-ID 6821700218, belegt
durch den öffentlichen iTunes-Lookup; die App-Store-Connect-API lieferte an diesem Tag durchgehend
HTTP 500). Die Seite behauptete bis dahin an zwei Stellen ausdrücklich das Gegenteil.

**Geändert (DE und EN, je acht Stellen):**

| Stelle | vorher | jetzt | Beleg |
|---|---|---|---|
| FAQ „Gibt es DeepWave fürs iPhone?“ | „Nein, DeepWave gibt es nur für Android.“ | Ja, seit dem 17.11.2026, iPhone und iPad ab iOS 16, gleicher Preis, gleicher Umfang; Käufe gelten je Laden | iTunes-Lookup: `minimumOsVersion` 16.0, Preis 3,99 € (= Android-Preis) |
| Titel | „… für Android“ | „… für Android und iOS“ | dito |
| JSON-LD `operatingSystem` | `Android` | `Android, iOS` | Muster `seiten/malfeld/index.html` |
| Hinweis unter den Abzeichen | nur Android 8 | Android 8 **sowie** iPhone und iPad ab iOS 16 | `minimumOsVersion` |
| Abzeichen (Held und Schluss) | nur Google Play | Google Play **und** App Store, in `<div class="badges">` | offizielle Apple-Abzeichen aus `assets/bilder/`, unverändert |
| Preisfußnote | „den Google Play beim Kauf anzeigt“ | „den Google Play **oder der App Store** beim Kauf anzeigt“ | – |
| FAQ Internet | „Nur Käufe laufen über Google Play.“ | „… über Google Play **oder den App Store**.“ | – |
| Fußzeile | nur Google-Marken | dazu Apple, iPhone, iPad, App Store als Marken von Apple Inc. | Wortlaut wie `seiten/malfeld/index.html` |

**Geprüft:** beide Seiten lokal im Browser angesehen (Abzeichen stehen nebeneinander, gleiche Höhe,
Hinweistext stimmt), Apple-Link gegen den Laden gegengeprüft (`itunes.apple.com/lookup?id=6821700218`
→ „DeepWave: Binaural Beats“, Michael Andres, 1.5.2).

**Bewusst nicht geändert:** Die US-Preise bleiben mit „Stand Oktober 2026“ stehen – der App-Store-Preis
ist in den USA nicht gegengeprüft, die ASC-API antwortete nicht. Wer das nachholt, prüft `app-preis`
und zieht die Zeile nach.

**Nicht veröffentlicht.** Hochladen bleibt beim Nutzer: `seiten/hochladen.sh deepwave`.
