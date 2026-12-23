# Endlektorat der App-Seiten

Regeln: `Apps/CLAUDE.md`, Abschnitt „Endlektorat der Texte“. Je Seite ein Abschnitt, neuester oben.

## Glasleger – die Seite wird sichtbar (Apple live, Play in Prüfung), 23.12.2026

**Anlass:** Google hat den Produktionszugriff erteilt (23.12., 17:42 Uhr), die
Produktionsfassung 0.1.0 (2) liegt seither in der Prüfung – und im App Store steht die
App schon seit dem 10.12. Die Seite behauptete dagegen in beiden Sprachen, Glasleger sei
„gerade im Test … bei Apple in der Prüfung“. *Ein Satz über einen Zustand verfällt mit
dem Zustand, und niemand merkt es, weil der Satz selbst sich nicht ändert.*

**Geändert, in beiden Sprachen:**
- `<meta name="robots" content="noindex">` entfernt – die App ist in einem Laden zu haben.
- Kasten »Erscheint bald« / »Coming soon« ersetzt durch das **App-Store-Abzeichen** mit der
  echten ID (`id6840641461`) und einen kleineren Kasten »Android folgt« / »Android to follow«.
- Schlusssatz: „erscheint bald bei Google Play und im App Store“ → „steht im App Store …
  Die Fassung für Google Play ist in der Prüfung.“
- `installUrl` im JSON-LD zeigt auf den App Store (vorher bewusst leer).
- `sitemap.xml` der Hauptdomain nennt jetzt die Unterdomain und ihre englische Fassung.

**Prüfpunkt 4 (inhaltlich wahr) war hier der ganze Anlass** – und er gilt weiter: Die
Play-Abzeichen stehen auskommentiert daneben, mit der Bedingung im Kommentar
(*„sobald die Produktionsfassung live ist“*). **Nicht** „ab morgen bei Google Play“: Die
Prüfung dauert, was sie dauert, und ein Datum wäre ein Versprechen, das wir nicht halten.

**Gegengeprüft:** `seiten/glasleger/_pruefen.py` – acht Bilder (de/en × 390/1440 ×
hell/dunkel) plus der halb bearbeitete Zustand, **0 Befunde**; live nachgesehen
(`noindex` weg, beide Fassungen tragen die Apple-ID).

**Nachtrag vom selben Abend – Google hat freigegeben.** Die Store-Seite antwortet mit 200,
also ist der zweite Schritt sofort gefolgt: **Play-Abzeichen eingeschaltet**, Kasten
»Android folgt« / »Android to follow« entfernt, Vorspann des Schlußabschnitts auf
*„steht bei Google Play und im App Store"* bzw. *„is on Google Play and the App Store"*.
Auf der **Startseite** trägt die Glasleger-Karte jetzt beide Abzeichen – die englische
Fassung von Hand, weil `store/make_startseite_en.py` seit längerem mit »Ausgangstext
fehlt« abbricht (fünf Regeln passen nicht mehr; eigener, älterer Befund). Erneut
`_pruefen.py`: **0 Befunde**, und alle vier Seiten live gegengeprüft.

*Zwischen den beiden Fassungen dieses Abschnitts liegen drei Stunden.* Genau dafür stand
das Play-Abzeichen auskommentiert daneben, mit der Bedingung im Kommentar: Der Satz, der
den Zustand nennt, und der Griff, der ihn ändert, lagen an derselben Stelle.

## Glasleger – die Seite entsteht, 08.12.2026

**Anlass:** Die App steht im geschlossenen Play-Test und bei Apple in der Prüfung
(`appstore.py status glasleger`: Version 0.1.0 `WAITING_FOR_REVIEW`, Build 10), hatte
aber als einzige der drei Werkstatt-Apps keine eigene Seite. Die Karte in „Bald in der
Sammlung" braucht ein Ziel.

**Umfang:** `seiten/glasleger/index.html` und `seiten/glasleger/en/index.html`, neu;
dazu `stil.css`, `probier.js` und die Karte auf der Startseite (`index.html`,
`en/index.html`) sowie die Datenschutzseite im `sitemap.xml`.

**Quelle jeder Aussage** – die Seite erfindet nichts, sie zitiert:

| Aussage | Fundstelle |
|---|---|
| Held, „So geht's", Schlusszitat | `strings.xml` `auftakt_wer`/`auftakt_rolle`/`auftakt_regel`/`auftakt_ziel`, Kapitelblatt „Die angefangene Kiste" |
| Stufen, Tipp, eigenes Bild, Bruchbuch, Fenster des Tages, Barrierefreiheit | `store/de-DE/full_description.txt` bzw. `en-US` |
| Unterschriften der acht Bilder | `docs/store/SCREENSHOTS.md` (dort gesetzt und vom Nutzer freigegeben) |
| Android 10, iOS 16 | `app/build.gradle.kts` `minSdk = 29`, `iosApp/project.yml` `iOS: "16.0"` |
| 3,99 € / $3.69 | `Spiele/faltpuzzle/CLAUDE.md` §Monetarisierung (Play rechnet aus der Basis 3,35 €) |
| „Keine Mitteilungen" | `app/src/main/AndroidManifest.xml` – keine Benachrichtigungsberechtigung |
| „Beide Hilfen zusammen abzuschalten verhindert die App" | Befund #811, Sicherung gilt in beide Richtungen |

**Beim Lektorat berichtigt:**
- „Trennen kostet nichts." → „Getrennt werden darf jederzeit." (EN entsprechend).
  **`Partie.trenne` läuft mit `zaehltAlsZug = true`** – Trennen *ist* ein Zug, und der
  Abschlussbildschirm zeigt die Zahl („7 Züge"). Der Satz hätte eine Rechnung versprochen,
  die die Engine nicht macht. Richtig ist, was dahinter gemeint war: es gibt keine Strafe.

**Am gerenderten Bild berichtigt** (drei Dinge, die im Quelltext nicht zu sehen waren):
- Das Passerkreuz oben links lag **auf** dem Kolumnentitel – Innenabstand der Werkbank von
  22 auf 34 px, Titel mit `white-space: nowrap`.
- Die acht Schirmbilder liefen als Streifen rechts aus dem Satzspiegel (8 × 152 px passen
  nicht in 1080 px). Ab 760 px stehen sie jetzt in zwei Reihen zu vier.
- Auf 390 px blieb beim Umbruch ein **Gleichheitszeichen am Zeilenende** stehen und das
  Ergebnis rutschte allein in die nächste Zeile. Die Rechnung steht dort jetzt senkrecht –
  wie der Lichttisch in der App.

**Typografie geprüft** (maschinell, `_pruefen.py` und ein Durchgang über den sichtbaren
Text): deutsche Anführungszeichen „…" (14 Paare), englische "…" (14 Paare), kein ” im
deutschen Text, Apostroph ’ („So geht's"), Gedankenstrich –, geschütztes Leerzeichen vor €,
keine Doppel-Leerzeichen, keine geraden Anführungszeichen.

**Gemessen statt behauptet:** `_pruefen.py` rendert beide Sprachen in 390 und 1440 px,
hell **und** dunkel, dazu den halb bearbeiteten Zustand des Probierfelds – kein Querscroll,
kein Element über den Rand, genau eine `h1`, kein totes Bild. Kontraste nachgerechnet:
schlechtester Fall 4,9 : 1 (Blei auf Blatt im Dunkelmodus), AA verlangt 4,5.

**Bewusst belassen:**
- **`noindex`.** Die App ist nicht öffentlich; die Seite soll vorerst nicht in den Index.
  Beim Erscheinen entfernen – zusammen mit den Abzeichen, die als Kommentar schon dastehen,
  und der Unterdomain im `sitemap.xml`.
- **Kein Store-Abzeichen und kein Store-Link.** Es gibt keinen öffentlichen Eintrag; die
  Apple-ID steht im Kommentar als `id0000000000` und ist vor dem Einschalten einzusetzen.
  Dieselbe Begründung wie bei Wortgenau am 30.11.
- **Das Probierfeld zeigt Farbflächen, nicht das Ornament der App.** Das ist kein
  Schönheitsfehler, sondern die Regel des Auftaktblatts (Entscheidung 81): *Farbfläche für
  die Aussage, Ornament fürs Spielfeld.* Im Ornament zeichnet jede Grundfarbe ihre eigene
  Figur – eine Mischung zeigt beide, und Grün entsteht nur in der Kreuzung. Ein Feld mit der
  Überschrift „Gelb über Blau ergibt Grün" hätte sonst Gelb mit Flecken gezeigt.
- **Ohne JavaScript bleibt der gelöste Zustand stehen** und die Griffe bleiben verborgen:
  dann ist das Feld ein Bild der Regel statt einer Aufgabe. Keine Seite, die ohne Skript
  kaputt ist.

## Wortgenau – die Seite nennt jetzt beide Plattformen, 30.11.2026

**Anlass:** Testleser-Befund W5 / APMS #790. Der Apple-Eintrag führt
`https://wortgenau.wunderkammer-apps.de/` **sowohl als Produkt- als auch als
Support-URL** – ein Prüfer, der sie anklickt, sah eine Seite, die ausdrücklich
sagte: „Nein, Wortgenau gibt es nur für Android." Nutzerentscheidung vom
30.11.2026: vollständig auf beide Plattformen.

**Umfang:** `seiten/wortgenau/index.html` und `seiten/wortgenau/en/index.html`,
je sechs Stellen.

| Stelle | alt | neu |
|---|---|---|
| `<title>` | „RSVP-Reader für Android" | „… für Android und iOS" |
| ld+json | `"operatingSystem":"Android"` | `["Android","iOS"]` |
| Hinweis unter dem Abzeichen | „Für Android ab Version 8." | … plus „Die Fassung für iPhone und iPad ist in Vorbereitung" mit Sprungmarke |
| FAQ „Gibt es Wortgenau fürs iPhone?" | „Nein, nur für Android." | „Noch nicht zum Herunterladen" – mit dem Stand und den zwei Unterschieden (Sprachausgabe des Systems, kein verknüpfter EPUB-Ordner) |
| FAQ Kaufwiederherstellung | „hängt an deinem Google-Konto" | „am Konto beim jeweiligen Laden – Google auf Android, Apple auf iOS" |
| Preis-Kleingedrucktes | „den Google Play beim Kauf anzeigt" | „den der jeweilige Laden beim Kauf anzeigt" |

**Bewusst NICHT geändert – und das ist der Kern des Durchgangs:** Es gibt
**kein App-Store-Abzeichen und keinen App-Store-Link.** Apple hat zu diesem
Zeitpunkt noch keinen Build; Version 1.0 steht auf `PREPARE_FOR_SUBMISSION`
(`appstore.py status wortgenau`, `_ios/apps.json`: „kein Build hochgeladen").
Ein Abzeichen würde also eine Verfügbarkeit behaupten, die es nicht gibt, und
auf einen Link führen, der nicht funktioniert. Prüfpunkt 4 des Endlektorats
(„inhaltlich wahr") geht hier vor dem kürzesten Weg. Die zwei Abzeichenstellen
(Kopf und Schlussabschnitt) tragen deshalb weiter nur Google Play; nachzutragen
ist beides, sobald Apple freigibt.

**Geprüft:** beide Seiten gegen die Ankerliste (keine toten Sprungmarken), das
`ld+json` auf gültiges JSON, genau eine `h1` je Seite, und nach dem Hochladen
der Live-Stand per `curl` in beiden Sprachen. Die Formulierung „ist in
Vorbereitung" ist absichtlich ohne Datum – ein Termin, den Apple setzt, ist
keiner, den wir versprechen können.

## Wortgenau – Unterseiten `forschung/` und `en/research/`, 29.11.2026

Neue Forschungsseite in beiden Sprachen, 19 belegte Quellen, Nachweise maschinell gegen Crossref und
PubMed geprüft. Dabei **vier falsche DOI-Angaben im Rechercheheft des App-Repos** gefunden und
richtiggestellt (Castelhano & Muter 2001, Öquist & Goldstein 2003, Aquilante u. a. 2001, Fine u. a.
1997). Wichtiger noch: Die **350-WPM-Grenze**, die beide Hauptseiten bisher als „Studien zeigen"
führten, stammt aus **einer** Arbeit, die nur im Abstract vorliegt – und eine zweite Studie fand beim
wörtlichen Verständnis schon bei 250 WPM einen Unterschied. Zahlenleiste und FAQ sind deshalb auf
beiden Hauptseiten entschärft und verlinken jetzt die Quellenlage. Acht Playwright-Zustände sauber.
Vollständiges Protokoll: `seiten/wortgenau/_LEKTORAT.md`.

## Mühlenarchiv – der Start wird nachgeholt, 29.11.2026

`noindex` entfernt, JSON-LD und beide Play-Knöpfe eingeschaltet, alle „Erscheint bald"-Sätze
ersetzt. Der Preisabschnitt stimmte in drei Punkten nicht mehr: vier Produkte statt einem,
sechs fehlende Spielweisen im Kauf, zu kleiner Gratis-Umfang. Preise gegen die Play-API geprüft
(2,99 €/$2.79 und drei Theme-Packs zu 0,99 €/$0.89), nicht gegen den alten Entwurf. Dabei elf
fehlende Werbeseiten in die `sitemap.xml` nachgetragen. Protokoll:
`seiten/muehlenarchiv/_LEKTORAT.md`.

## DeepWave – Unterseiten `forschung/` und `en/research/`, 28.11.2026

Neue Forschungsseite in beiden Sprachen, elf belegte Quellen, Nachweise maschinell gegen PubMed
und Crossref geprüft. Anrede im Deutschen an zehn Stellen von „Sie“ auf „du“ korrigiert.
Dabei behoben: die DeepWave-Unterdomain fehlte vollständig in der `sitemap.xml`.
Vollständiges Protokoll: `seiten/deepwave/_LEKTORAT.md`.
**Hochgeladen am 29.11.2026**, live gegengeprüft: beide Seiten HTTP 200, elf Quellenanker, `stil.css` mit der Quellenregel, vier DeepWave-Adressen in der `sitemap.xml` der Hauptdomain.

**Search Console, 29.11.2026.** Sitemap neu eingereicht: Google liest jetzt **24** statt 20 Seiten. Indexierung beantragt für `/forschung/`, `/en/research/` und die DeepWave-Startseite. Dabei gesehen, was größer ist als die Sitemap-Lücke: von 46 bekannten Seiten der ganzen Domain sind **5 indexiert**, 25 stehen auf »Gecrawlt – zurzeit nicht indexiert« – darunter die DeepWave-Startseite (gecrawlt 07.10.) und `wunderkammer-apps.de/deepwave/` (gecrawlt 24.10.). Beide dürfen indexiert werden und sind technisch in Ordnung; Google hält sie schlicht nicht für indexwürdig. Das ist kein Fehler, den ein Tag behebt, sondern eine Frage des Inhalts – und genau deshalb zählt die Forschungsseite. Offen: die beiden DeepWave-Seiten sind **nahezu dieselbe Seite ohne `canonical` zueinander**. Außerdem gefunden: **Mühlenarchiv trägt `noindex`, obwohl die App seit Oktober im Play Store steht** (APMS-Befund #724); `einsatz` und `kerbe` tragen ihn zu Recht.

## Lesepfadfinder – Unterseiten `presse/` und `selbst-entscheiden/` (+ Fußzeile/Schule auf `index.html`), 03.10.2026

**Umfang:** alle sichtbaren Texte beider neuen Seiten (Titel, Meta-Description, OG-Texte und -Alt, Brotkrumen,
Kurz- und Langtext, Fakten-Kasten, Bildunterschriften, Alt-Texte, Download-Angaben, Nutzungshinweis, Links,
Pressekontakt, Ratgebertext, Quellen, Markenhinweis, Abschluss, Fußzeile), JSON-LD, `LIESMICH.txt` im
Pressebilder-ZIP, Meldungen von `kopieren.js`; auf `index.html` der Absatz „Schule“ und die Fußzeile.
Anrede **Sie** wie auf `index.html` (Eltern/Presse); Fußzeilenlink „Bücher, in denen du entscheidest“
nimmt bewusst den App-Leitsatz auf (Vorgabe des Auftrags).

**Faktenabgleich (Prüfpunkt 4)** – alle App-Fakten aus `index.html` (dort am 03.10. gegen 1.0.4 (9), API und
Store belegt, siehe `lesepfadfinder/_LEKTORAT.md`), dazu:

| Aussage | Beleg |
|---|---|
| Seit September 2026 bei Google Play | Produktion 1.0.0 seit ~24.09.2026 (Memory/Release-Notiz); Store-Seite zeigt 1.0.4 (curl 03.10.) |
| 4 Bücher, 8–10 Enden, 1 gratis, 3 × 2,99 € Einmalkauf | `index.html` Regal/Preise (Stand Oktober 2026) |
| Vorlesen „über die Sprachausgabe des Geräts“ | FAQ „Wer liest vor?“ auf `index.html` |
| Begleitmaterial CC BY-SA 4.0, frei kopierbar und veränderbar | Live-PDF gelesen 03.10. („Sie dürfen es kopieren, verändern und weitergeben“), Quelle `eb-player/docs/begleitmaterial/emmi-band-1-lehrkraefte.html` Z. 86–88 |
| Pressekontakt Michael Andres | Impressum `wunderkammer-apps.de/impressum/` (curl 03.10.) |
| „1000 Gefahren“ = Reihe bei Ravensburger | Bibliotheks-/Händlerkataloge (Ravensburger, Fabian Lenk, „Du entscheidest selbst!“) |
| „Choose Your Own Adventure“, erster Band 1979 | „The Cave of Time“, Edward Packard, Bantam, Juli 1979 |
| Forschung | nur die drei Quellen von `index.html` (NRP 2000; Takacs/Swart/Bus 2015; Furenes/Kucirkova/Bus 2021), gleiche vorsichtige Formulierung („können ablenken“) |
| Bilddateien, Größen | `_bauen.py presse`: Icon/Feature = Store-Dateien, Screenshots = Satz 1.0.4 (`f089522`), Angaben in KB dezimal gerundet |

**Geändert beim Lektorat:**
- `index.html`, Schule: „frei kopierbar“ → „unter der freien Lizenz CC BY-SA 4.0: frei kopierbar und veränderbar“
  (Lizenz seit 03.10., Link auf die deutsche Lizenzfassung); Presse- und Themenseite nennen die Lizenz ebenso.
- Langtext auf 197 Wörter gekürzt (Satz „Spiele, Punkte oder Tagesziele …“ gestrichen), Umfangsangabe „knapp 200 Wörter“.
- „Choose Your Own Adventure, die seit 1979 erscheint“ → „deren erster Band 1979 erschien“ (Reihe lief nicht durchgehend).
- Seitentitel der Themenseite auf 63 Zeichen gekürzt; Brotkrume „Entscheidungsbücher“ statt des langen Titels (Umbruch bei 390 px).
- Fallback-Meldung des Kopierknopfs ohne „Strg+C“ (auf dem Handy gibt es keine Strg-Taste).
- Geschützte Zeichen: „CC BY‑SA 4.0“ mit geschütztem Bindestrich/Leerzeichen, „1080 × 2340 px“, „190 KB“, „1,3 MB“, „2,99 €“.

**Typografie** maschinell geprüft: keine geraden Anführungszeichen/Apostrophe im sichtbaren Text, keine
Doppel-Leerzeichen, kein „ - “, keine „...“; deutsche Anführungszeichen „…“, Gedankenstrich –, Auslassungspunkte …
(„Du stehst vor einer Tür …“). „z. B.“ kommt nicht vor.

**Bewusst belassen / weggelassen:**
- Lena Bertenstein nur als Name der Autorin genannt, ohne Angaben zur Person (Pseudonym).
- Screenshots im Pressebereich aus dem Live-Satz 1.0.4, App-Symbol und Titelgrafik aber schon die neuen
  („Fährtenzeichen“, 1.1.0 in Prüfung) – wie auf `index.html`. Nach Freigabe 1.1.0: `SATZ = "1.1.0"`, `_bauen.py` neu.
- Keine Altersangaben zu „1000 Gefahren“ (nicht geprüft); keine Wertung der Reihen; Markenhinweis unter dem Text.
- Ratgeber-Aussagen „Verstehen wird gebraucht“ und „Überschaubare Etappen“ sind Begründungen, keine Studienbefunde,
  und stehen ohne Quellenzuordnung; Studien nur dort genannt, wo die drei Quellen es tragen.
- „Ohne Konto, ohne Datensammlung“ wörtlich wie Store/`index.html`; Offline-Angabe mit der Einschränkung „Nur ein Kauf braucht kurz eine Verbindung“.

## Nenne drei – `seiten/nennedrei/` (DE + EN), 03.10.2026

**Umfang:** alle sichtbaren Texte beider Seiten (Titel, Meta-Description, Open-Graph-Texte und -Alt,
Navigation, Held, Probierrunde samt Beispielantworten, So geht’s, Spielarten, Bildunterschriften und
Alt-Texte, Für wen, Preise, FAQ, Abschluss, Fußzeile), JSON-LD.

**Faktenabgleich (Prüfpunkt 4)** gegen Produktion **1.6.0 (20)** (Track `production`, per API gelesen
03.10.), Live-Store-Text de-DE/en-US und Code (`feature/gestaltung` = 1.6.0):

| Aussage | Beleg |
|---|---|
| 2.002 Aufgaben, 25 Rubriken, 130 gratis | Store-Text de/en; `Freemium.kt` (5 je Rubrik, Party mehr); Screenshot „130 Aufgaben kostenlos · 1.872 weitere“ |
| Vollversion 3,99 € / $3.89, schließt Unterricht ein | Produkt `alle_rubriken` (API); `Kauf.kt` `loeseThemenboxenAuf` (Vollversion → Unterricht) |
| Unterricht 2,99 €, „alle Aufgaben mit Jahrgang + Paket Oberstufe/Informatik“ | Produkt `unterricht` (API); String `unterricht_kauf_text` |
| Themenpaket 0,49 €, 50 Aufgaben; Themenbox 1,49 € / $1.39, vier Themen, nur angeboten, solange günstiger | API; `Kauf.kt` `THEMENBOXEN`; String `guide_buy_body` |
| Englisch-Paket Kl. 5–10 gratis, nur deutsch | `PRODUKT_GRATIS`, `thema-englisch-de.json` → nur auf der DE-Seite |
| Unterricht nur bei deutscher App-Sprache | `values-en/bools.xml` `unterricht_verfuegbar=false` → EN-Seite sagt das so |
| 1.846 Unterrichtsaufgaben nach NRW-Lehrplänen | Store-Text de (live) |
| Party im WLAN gratis, iPhone im Browser, Hotspot, „Einer kauft, alle spielen“ | Store-Text; `guide_lan_body` |
| Fernseher gratis spielbar (Vollversion nur als Hinweis) | `TvLobby.kt` (kein Kaufzwang, nur Knopf „Vollversion ansehen“) |
| „Kauf wiederherstellen“ / „Restore purchase“ | `settings_fullversion_restore` de/en |
| Schul-WLAN trennt Geräte → Hotspot | `lobby_nobody_hint`, `unterricht_wlan_hint` |
| Probierrunde: Aufgaben und Beispiele | wörtlich aus `content/de`, `content/en` (`answers`, erste vier) |

**Geändert beim Lektorat:**
- „Für Android-Handys, Tablets und Android TV“ → „Für Android-Handys und -Tablets sowie Android TV“.
- „Eins eröffnet den Raum“ → „Ein Handy eröffnet den Raum“ (eindeutig, Bezug klar).
- Titel „Nenne drei …“: geschütztes Leerzeichen vor den Auslassungspunkten, damit sie nicht allein umbrechen.
- EN: Navigation „Modes“ → „Ways to play“ (gleich wie die Überschrift).
- EN: Alt-Text des Lobby-Bilds nannte die deutschen Spielernamen; englische Aufnahme zeigt Emma, Jack, Noah, Mia.
- EN: „available in the German version“ → „available when the app is set to German“ (es gibt nur eine App).
- Fußzeile: „Datenschutz“ aufgeteilt in „Datenschutz der App“ und „Impressum und Datenschutz der Website“
  (der Website-Datenschutz steht im Impressum); EN mit „(German)“ gekennzeichnet.

**Typografie geprüft:** deutsche Anführungszeichen „…“, englische “…”, Apostroph ’ (So geht’s, kids’),
Gedankenstrich –, Auslassungspunkte …, geschützte Leerzeichen vor €, keine Doppel-Leerzeichen,
keine geraden Anführungszeichen im sichtbaren Text (maschinell geprüft).

**Bewusst belassen:**
- Anrede du, in Gruppensituationen ihr („Seid ihr euch nicht einig …“) – wie im Store-Text.
- „2 bis 8 Spieler“ (Ziffern wie im Store und in der App).
- Preise mit „Stand Oktober 2026“ – anders als im Store-Text (dort bewusst ohne Preise), weil die Seite
  „Preise ehrlich“ zeigen soll; bei jeder Preisänderung hier nachziehen.
- Die Probierrunde zeigt „Nenne drei …“ statt „Nenne {n} …“ – alle gezeigten Aufgaben haben in den Inhaltsdateien `n = 3`.
- Weggelassen, weil nicht in Produktion: neue Spielarten 1.7/1.8 (Branch `feature/familie`, intern),
  Hexen-Paket (`feature/hexen-paket`), Online-Themen (`feature/themen-online`).
