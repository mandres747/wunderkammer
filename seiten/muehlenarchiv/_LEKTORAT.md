# Nachtrag 1 – der Start wird nachgeholt, 29.11.2026

**Anlass:** APMS-Befund #724. Die Seite stand seit dem 03.10.2026 auf dem Vorab-Stand, obwohl
Mühlenarchiv 0.4.0 **seit dem 22.10.2026 in der Produktion** ist. Gefunden nicht auf der Seite,
sondern in der Google Search Console: beide Fassungen standen unter »Durch noindex-Tag
ausgeschlossen«, zuletzt gecrawlt am 07./08.10.2026. Sieben Wochen lang konnte die Werbeseite
einer verkauften App in keinem Suchergebnis erscheinen.

**Belege, auf denen jede geänderte Zahl steht** (nichts aus dem alten Entwurf übernommen):

| Was | Woher |
|---|---|
| App ist öffentlich | Play-Store-Seite `de.muehlenarchiv.app` HTTP 200, `og:title` »Mühlenarchiv: Mühle-Brettspiel – Apps bei Google Play«; APMS: »Play live 0.4.0« |
| Archiv-Kauf 2,99 € / $2.79 | Play-API `monetization.onetimeproducts`, `archiv_freischalten`, Zustand ACTIVE, DE und US AVAILABLE |
| Drei Theme-Packs je 0,99 € / $0.89 | dieselbe Abfrage: `theme_messing_bakelit`, `theme_ebenholz_perlmutt`, `theme_kreide_schiefer`, alle ACTIVE |
| Gratis-Umfang und die sechs Spielweisen im Kauf | `Spiele/muehlen/docs/STORE.md` (Stand 22.10., Rest-Welle) |
| Sieben Spielarten | `core/engine/.../Varianten.kt`, `ALLE` = NEUNER, SECHSER, ZWOELFER, MORABARABA, LASKER, DREIER, ACHI |

**Was sich geändert hat, in beiden Sprachen:**

- **`noindex` entfernt**, JSON-LD und beide Google-Play-Knöpfe eingeschaltet – die drei Dinge,
  die der Kommentar über dem Tag selbst als Startbedingung nannte.
- **„Erscheint bald" ist überall weg:** Beschreibung, Held, Schlussabschnitt und die Frage
  „Wann erscheint Mühlenarchiv?" (sie ist beantwortet und steht nicht mehr da).
- **Der Preisabschnitt stimmte in drei Punkten nicht mehr.** Er versprach „ein einziger,
  einmaliger Kauf" – es sind vier Produkte. Er verschwieg die **sechs Spielweisen**, die der
  Kauf öffnet (Vorgabe, Nebelmühle, Angekündigter Zug, Simultanmühle, Regelwerkstatt, Zwei
  Bretter ein Kopf). Und er nannte den Gratis-Umfang zu klein: **Wetten, Zeitbank und
  Kippbrett** sind seit der Rest-Welle gratis.
- **Die Theme-Packs standen nirgends auf der Seite.** Jetzt als eigener Absatz unter den beiden
  Karten – mit dem Satz, der am meisten zählt: sie ändern nur die Optik, nicht das Spiel. Dazu
  eine neue Frage im FAQ („Muss ich die Theme-Packs kaufen?"), die dasselbe noch einmal sagt.
  Bewusst **keine dritte Preiskarte**: das Raster ist zweispaltig, eine dritte Karte stünde als
  Waise in der zweiten Reihe – und die Packs sind Beiwerk, keine dritte Kaufentscheidung.
- **Kleingedrucktes:** „Geplanter Preis … Stand Oktober 2026. Die App ist noch nicht
  erschienen" → „Preis … Stand November 2026". Der Satz, dass der Preis bei Google Play
  verbindlich ist, bleibt.

**Bewusst belassen:** der JSON-LD-Preis `0` – die App selbst ist gratis, gekauft wird erst in
ihr. Die CSS-Regel `.bald` bleibt im Stilblatt, obwohl sie jetzt ungenutzt ist; sie ist das
Muster für die nächste Vorab-Seite.

**Danach geprüft:** HTML-Baum beider Seiten fehlerfrei geschachtelt, JSON-LD maschinell
geparst, kein Kommentarrest (`-->`) übrig, beide Seiten am lokalen Server in Chrome angesehen
(Held, Preisabschnitt, FAQ, Schluss). Und **die Sitemap**: von elf Werbeseiten standen nur drei
Unterdomänen darin, die Datenschutzseiten dagegen alle – die Sitemap führte also die Pflichttexte
und verschwieg die Verkaufsseiten. Elf Adressen nachgetragen (`kopfkarte`, `malfeld`, `mancala`,
`muehlenarchiv`, `wortgenau`, `zunft`, je DE und EN, soweit vorhanden und live). `einsatz` und
`kerbe` bleiben draußen: ihr `noindex` ist richtig, beide Apps sind nicht in Produktion.


# Endlektorat – Mühlenarchiv, `seiten/muehlenarchiv/` (DE + EN), 03.10.2026

**Status der App:** nicht in Produktion (API 03.10.: `production` leer, `alpha` 0.3.0 (4), `internal` 0.2.0 (3);
öffentliche Store-Seite 404). Die Seite trägt deshalb `noindex`, „Erscheint bald bei Google Play“ statt Badge
(Badge-HTML und JSON-LD als Kommentar), und sagt ausdrücklich, dass sie die Testversion beschreibt.

**Umfang:** alle sichtbaren Texte beider Seiten (Titel, Meta-Description, Open-Graph-Texte und -Alt, Navigation,
Held mit Bald-Hinweis, Probefund samt Meldungen und Bildschirmleser-Beschriftungen, So geht’s, Spielarten,
Bildunterschriften und Alt-Texte, Für wen, Preise, FAQ, Abschluss, Fußzeile).

**Faktenabgleich** gegen den eingereichten Store-Eintrag de-DE/en-US (API), Code `master` = 0.3.0 (4) und Kaufprodukt:

| Aussage | Beleg |
|---|---|
| Sieben Spielarten mit Herkunft | `core/engine/.../Varianten.kt` (`Herkunft.region`), Store-Text |
| Springen strittig, per Schalter | Store-Text; `ArchivModell.neuner()` (`neunerSpringen`) |
| Über 130 Funde in sieben Kästen, je genau eine Lösung | Store-Text; Screenshot „0 von 136 Funden“ |
| Gegnerfiguren Hedwig/Anton/Marlene, Unbesiegbarer nur Dreier/Achi | Store-Text; Audit-Commit `12ffde2` |
| Verkehrte Welt, Geheime Linie, Mühlenmaschine, Wirtshausabende (10), Rundreise (7) | Store-Text de/en, Screenshots |
| Gratis-Umfang (Neuner inkl. Spielweisen, zwei Kästen, erster Abend/Besuch …) | `ArchivModell.istFrei/kastenFrei/abendFrei/besuchFrei`; Store „Gratis und fair“ |
| Kauf „Das ganze Archiv“ 2,99 € / $2.79 | Produkt `archiv_freischalten` (monetization-API, ACTIVE) – als **geplant** gekennzeichnet, weil die Testversion `ALLES_FREI = true` hat |
| Klasse: Beamer, Abstimmung im Browser, selbes WLAN, ohne Namen | Store-Text; Datenschutzseite §5 |
| Kauf wiederherstellen | String `kauf_wiederherstellen` |
| Sprachen DE/EN, Android 8 | `res/values`, `values-de`; `minSdk = 26` |
| Probefund | eigene Stellung der Seite (kein App-Fund), Lösung b6 wird aus den 16 Linien berechnet; einzig mögliche Mühle (im Test geprüft) |

**Geändert beim Lektorat:**
- FAQ „Testversion ausprobieren – schreib uns“ gestrichen (kein zugesagtes Angebot) → „Eine Regel stimmt nicht mit
  meiner Quelle überein“.
- Probefund-Titel „Kreide auf dem Schulhof“ → „Eine Mühle fehlt“ (keine Verwechslung mit echten Funden der App wie
  „Kreide an der Tafel“; Kennzeichnung „Probefund“).
- „Für Android-Handys“ → „Für Android ab Version 8“ (keine Tablet-Bilder im Store, nichts Ungeprüftes behaupten).
- Fakten-Leiste: Trennpunkt am Zeilenende statt am Zeilenanfang (390 px).

**Typografie geprüft:** „…“ und “…”, Apostroph ’ (So geht’s, Z.’s, men’s), Gedankenstrich –, geschütztes
Leerzeichen vor €, keine geraden Anführungszeichen, keine Doppel-Leerzeichen (maschinell).

**Bewusst belassen / beim Start nachziehen:**
- Anrede du wie im Store-Text.
- Beim Produktionsstart: `noindex` entfernen, Badge und JSON-LD einschalten, „geplant“/„Testversion“ streichen, Gratis-
  Umfang und Preis gegen den Produktions-Build (`ALLES_FREI = false`) und Play prüfen; Seite in `MUSTER.md` eintragen.
- Klang/Musik und Gegnerbuch (0.3.0) nicht beworben – Nebensache, Store nennt sie nur in den Versionshinweisen.
