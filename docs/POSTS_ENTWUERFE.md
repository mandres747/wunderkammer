# Wunderkammer – Post-Entwürfe (Bluesky)

Stand 23.12.2026, abends. **Alle Entwürfe dieser Mappe sind gepostet** – zuletzt
Glasleger (A) und DeepWave 1.7.2 (B) am Abend des 23.12.

**Posten gehört seit dem 10.12.2026 mir** (`MONETARISIERUNG.md` §4.10/§11.4) – bis dahin
stand an dieser Stelle das Gegenteil, und das war schon falsch, als es hier stand: Am
10.12. wurde Entwurf A gesendet. Der Riegel ist nicht der Klick, sondern **der
freigegebene Entwurf**: Gepostet wird genau der Wortlaut, der hier steht, und die
gemessene Zeichenzahl ist die Gegenprobe dafür. **Anschreiben versenden bleibt bei dir**
(§4.9) – ein Post erreicht, wer ihn sucht, eine Mail eine benannte Person.

Jeder Entwurf gehört zu einem Anlass aus `anlaesse.json`; ist er gepostet, trägt die
Sitzung dort `erledigt` nach, und der Sitzungsstart hört auf zu erinnern.

Bluesky zählt **300 Zeichen** (der Link zählt mit). Die Zeichenzahl unter jedem Entwurf
ist gemessen, nicht geschätzt.

Ton nach `MARKETING.md` §3: ruhig, ehrlich, keine Übertreibung, keine künstliche Kadenz.

---

## Vorab: wie groß die Hebelwirkung hier wirklich ist

Gemessen am 10.12.2026 mit `_tools/werbecheck.py --nur bluesky`:

> **@wunderkammer-apps.de: 0 Follower, folgt 1 Konto, 2 Posts.**

Nachgemessen am 12.12.2026 (`bluesky_post.py pruefen`): **0 Follower, 5 Beiträge.** Die
drei Posts dieser Mappe sind draußen, an der Reichweite hat das nichts geändert – was zu
erwarten war und wofür sie auch nicht gedacht waren.

Das gehört vor jeden Entwurf, weil es die Erwartung setzt: Ein Post in ein Konto ohne
Follower wird von niemandem gesehen, der nicht zufällig die Seite aufruft. Die vier
offenen Bluesky-Anlässe (ältester seit 52 Tagen) sind deshalb **keine verpassten
Reichweiten** – sie sind eine leere Chronik. Zwei ehrliche Folgerungen, beide
vertretbar:

1. **Chronik führen.** Posten, damit das Konto bei einem späteren Besuch nicht wie
   verlassen aussieht. Drei Posts in dieser Mappe reichen dafür; danach pro echtem
   Anlass einer. Kosten: ein paar Minuten.
2. **Kanal schließen.** `anlaesse.json` die vier Bluesky-Anlässe mit
   `entfaellt: Kanal ohne Reichweite` versehen und Pinterest als einzigen sozialen
   Kanal führen. Dann erinnert nichts mehr daran.

Was **nicht** vertretbar ist, ist das Dritte: Anlässe sammeln und liegenlassen.

**Gewählt wurde 1, und es ist erledigt** (12.12.2026): A am 10.12., B und C am 12.12.
Damit sind **null** Bluesky-Anlässe offen – vorher vier, der älteste seit 54 Tagen. Die
Chronik ist geführt; ab hier gilt »pro echtem Anlass einer«, nicht mehr.

**Zweiter gemessener Punkt:** Keine einzige der 13 Play-Apps hat genug Bewertungen für
ein öffentlich sichtbares Sterne-Badge (`play_scan.py`, 10.12.2026). Ein Post kann
diese Lücke nicht schließen; eine Bitte um Bewertung in der App oder ein echter
Fundort der Zielgruppe schon.

---

## Entwurf A – Wortgenau in beiden Läden

> **GEPOSTET am 10.12.2026**, 281 Zeichen, Verweis-Facet gesetzt, ohne Bild.
> https://bsky.app/profile/wunderkammer-apps.de/post/3n4dmjfv7cz2x
> Öffentlich gegengeprüft über `public.api.bsky.app`.

Anlass `wortgenau-start-bluesky`. **Der frischeste und beste Anlass** – und der
einzige, bei dem die Neuigkeit noch eine ist.

Gemessener Stand (`play_scan.py` 10.12.2026): Play **1.1.1** (Build 24),
App Store **1.1.1** (Build 26), beide `READY_FOR_DISTRIBUTION`. **Achtung:** Der
Anlasstext in `anlaesse.json` nennt noch 1.1.0 (23) bzw. (25) vom 02.12. – seither
ist in beiden Läden eine Fassung nachgerückt. Der Entwurf nennt deshalb gar keine
Versionsnummer, die ohnehin niemanden interessiert.

> Wortgenau ist jetzt in beiden Läden: Text Wort für Wort an einem festen Fokuspunkt,
> der rote Buchstabe markiert den Erkennungspunkt. Kein Tempoversprechen – der Regler
> zeigt mit Farbe, wo das Verstehen kippt. Ohne Abo, ohne Werbung, offline.
> https://wortgenau.wunderkammer-apps.de/

*281 Zeichen.* Der zweite Satz ist bewusst der Werbeunüblichste: Er stammt wörtlich aus
dem Abschnitt „EHRLICH STATT WUNDERVERSPRECHEN“ des Store-Texts und ist das einzige
Unterscheidungsmerkmal gegenüber den Dutzenden „3× schneller lesen“-Apps. Genau das
sollte der Post tragen.

**Alternative, falls dir das zu technisch ist:**

> Wortgenau ist jetzt in beiden Läden: Text Wort für Wort an einem festen Fokuspunkt,
> der rote Buchstabe markiert den Erkennungspunkt. Statt »3× schneller« zeigt der
> Tempo-Regler mit Farbe, wo das Verstehen kippt. Ohne Abo, offline.
> https://wortgenau.wunderkammer-apps.de/

*270 Zeichen.*

---

## Entwurf B – Startpost Mondraute

> **GEPOSTET am 12.12.2026**, 258 Zeichen, Verweis-Facet gesetzt, mit Bild
> `tagesblatt.webp` (51 914 Byte) und Alternativtext.
> https://bsky.app/profile/wunderkammer-apps.de/post/3n4igwbevxq24
> Öffentlich gegengeprüft über `public.api.bsky.app`.

Anlass `mondraute-start-bluesky`. Mondraute steht seit dem **2. November 2026** bei
Google Play (`de.mondraute.app`, Android, DE/AT/CH/LU; Produktions-Track 6 (1.0) am
10.12. bestätigt).

**iOS kommt im Post nicht vor, und das bleibt so.** Die App wurde von Apple unter
Guideline 4.3(b) abgelehnt, und am 17.11.2026 wurde entschieden, dass iOS ruht
(APMS-Entscheidung #6, `_ios/apps.json` steht auf `ausgenommen`). Kein Entwurf darf
ein iPhone erwähnen oder andeuten.

> Mondraute ist da: ein ruhiger Almanach für jeden Tag – Mondphase, was im Garten dran
> ist, ein Kraut aus alten Hausbüchern, ehrlich erzählt mit Quelle. Kein Abo, keine
> Werbung, offline. Für Android:
> https://mondraute.com/?utm_source=bluesky&utm_campaign=start

*258 Zeichen.* Keine Zahl, keine Wirkung – `almanach/CLAUDE.md` verbietet
Heilversprechen, und „mit Quelle“ ist die ehrliche Fassung dessen, was die App leistet.

Der Link trägt `utm_source=bluesky`, und **nur bei Mondraute bringt das auch etwas**:
Die Werbeseite reicht den Parameter an das Play-Abzeichen weiter (Allowlist in
`almanach/website/index.html` Zeile 256, `bluesky` steht darin). Bei allen anderen Apps
fehlt diese Weitergabe – siehe „Offener Punkt“ unten.

**Bild:** `almanach/website/bilder/tagesblatt.webp`. **Berichtigt am 12.12.2026:** Der
Anhang ist *keine* Handarbeit. Was am 07.10. nicht ging, war das native Dateifenster der
**Browsersteuerung** (`MARKETING.md` §4) – `bluesky_post.py` hängt das Bild dagegen über
die API an (`--bild`/`--alt`), samt Alternativtext, und genau so ging dieser Post heraus.
Die Einschränkung galt dem Werkzeug, nicht der Aufgabe. Ein eigenes Querformat
(1200 × 630) baue ich auf Zuruf in Canva.

**Alternativtext fürs Bild** (Bluesky verlangt ihn nicht, `MONETARISIERUNG.md` §1.6
schon): „Das Tagesblatt der App: Mondscheibe mit Phase, darunter die Gartenübersicht
und vier Bildtafeln aus alten Kräuterbüchern.“

---

## Entwurf C – ein Nachtrag für alles Übrige

> **GEPOSTET am 12.12.2026**, 288 Zeichen, Verweis-Facet gesetzt, ohne Bild.
> https://bsky.app/profile/wunderkammer-apps.de/post/3n4igwfudsq24
> Öffentlich gegengeprüft über `public.api.bsky.app`. Damit sind beide
> Nachtrags-Anlässe erledigt, wie unten angekündigt.

Deckt **beide** Nachtrags-Anlässe ab: `store-starts-nachholen-bluesky` (seit 52 Tagen)
und `appstore-nachzuegler-bluesky` (seit 10 Tagen). Sie überschneiden sich fast
vollständig; zwei Posts daraus zu machen wäre die künstliche Kadenz, die §3 nicht will.
Wird dieser Post gesendet, sind **beide** Anlässe erledigt.

Gemessener Stand am 10.12.2026 (`play_scan.py`), damit kein Satz falsch wird:

| App | Play | App Store |
|---|---|---|
| Zunft der Sechs | 1.2 (seit 27.10.) | 1.2 (seit 30.11.) |
| Kopfkarte | 0.3.0 | 0.3.0 (seit 03./04.12.) |
| Mühlenarchiv | 0.4.1 (freigegeben 29.11.) | 0.4.1 **in Prüfung** – nicht erwähnen |
| DeepWave | 1.5.5 | 1.5.2 |
| Malfeld | 0.9.2 | 1.1 |
| Mancala Ukoo | 0.5.3 | 1.0.1 |
| Nenne drei | 1.8.1 | 1.8.2 |

> Nachgetragen, was hier liegengeblieben ist: Zunft der Sechs und Kopfkarte gibt es
> inzwischen auch fürs iPhone, Mühlenarchiv ist bei Google Play erschienen, dazu neue
> Fassungen von DeepWave, Malfeld und Mancala Ukoo. Alles ohne Abo, ohne Werbung, ohne
> Tracker. https://wunderkammer-apps.de

*288 Zeichen.*

**Der Riegel vom 17.11. ist weg.** Die alte Fassung dieser Mappe warnte, Zunft der
Sechs 1.1 auf iOS nicht zu bewerben (Werkstatt-Sackgasse). Mit **1.2 seit dem
30.11.2026** ist die Sackgasse geschlossen und der `nicht_bewerben`-Vermerk gelöscht
(PROJEKTE.md, Stand 05.12.). Der Entwurf darf iOS also nennen.

**Was im Post nichts zu suchen hat:**

- **Glasleger** – kein Produktionsrelease, nur interner und geschlossener Test
  (`play_scan.py` 10.12.: „kein Produktionsrelease“). iOS liegt bei Apple in Prüfung.
  Wer eine App ankündigt, die niemand laden kann, verbrennt den einzigen Besuch.
- **Mühlenarchiv auf iOS** – liegt seit dem 07.12. in der Prüfung, nichts ist
  freigegeben. Nur die Play-Fassung darf genannt werden.
- **Die neunte Kerbe, Blindgitter, Haselfurt, Tischkante** – kein Produktionsrelease.

---

## Entwurf D – DeepWave 1.7.0, die Flüsterspur

> **GEPOSTET am 21.12.2026**, 274 Zeichen, Verweis-Facet gesetzt, ohne Bild.
> https://bsky.app/profile/wunderkammer-apps.de/post/3n5553uekav2n
> Öffentlich gegengeprüft über `bluesky_post.py letzte`.
>
> Die Bedingung hat getragen: Am Abend des 20.12. stand die Produktion in Play schon auf
> 21 (1.7.0), die **öffentliche Store-Seite aber noch auf 1.5.5**. Hätte der Post an der
> API gehangen statt an der Seite, hätte er einen halben Tag lang auf eine Fassung
> gezeigt, die niemand bekam (derselbe Fund wie Mühlenarchiv am 26.10.). Gesendet wurde
> erst, als `curl` auf der Seite »Flüsterspur« viermal fand.

Anlass `deepwave-170-fluesterspur`. Die Flüsterspur ist die erste sichtbare Neuerung
seit 1.5.5 – und der einzige der vier Bausteine der 1.7.0, der beworben werden darf:
Die Einschlaferkennung ist nach Entscheidung #48 ausdrücklich **nicht** zu bewerben,
und über die Atemkopplung sagt niemand etwas, solange die blinde Messung nicht
stattgefunden hat.

> DeepWave hat eine Flüsterspur bekommen: eigene Sätze, leise in den Klang gemischt. Hörbar, nicht unterschwellig – wer sie nicht hört, hat nichts davon. Gesprochen von der Stimme deines Geräts, und nur von einer, die ohne Netz auskommt.
> https://deepwave.wunderkammer-apps.de/

*274 Zeichen* (gemessen, Bluesky zählt 300; der Link zählt mit).

Der Satz, auf den es ankommt, ist **„hörbar, nicht unterschwellig“**. Das ganze Genre der
Affirmations-Apps verkauft das Gegenteil – unhörbare Botschaften, die angeblich im
Schlaf wirken. DeepWave kann das nicht und will es nicht, und das ist hier das einzige
echte Unterscheidungsmerkmal. Es passt zum Ton des Store-Texts, der schon heute keine
Wirkung verspricht.

**Alternative, mit dem Datenschutz-Argument statt des Genre-Arguments:**

> Neu in DeepWave: die Flüsterspur. Eigene Sätze, leise in den Klangteppich gemischt – hörbar, nicht unterschwellig. Gesprochen wird mit der Stimme deines Geräts, und nur mit einer, die ohne Netz auskommt: Dein Satz verlässt das Handy nicht.
> https://deepwave.wunderkammer-apps.de/

*278 Zeichen.* „Dein Satz verlässt das Handy nicht“ ist am Code belegt
(`AndroidSprachsynthese.kt:87` schließt jede Stimme aus, die Netz braucht – Befund
#981); ohne diesen Beleg dürfte der Satz nicht dastehen.

---

## Pinterest

Hier liegt die eigentliche Arbeit dieser Woche, nicht bei Bluesky. Zwei Anlässe, beide
mit Frist, Einzelheiten in `almanach/docs/PINTEREST_MAPPE.md`:

- **Pin 3 (Tageskarte)** – `pin3-tageskarte-terminieren`. Die Frist (02.12.) ist seit
  acht Tagen verstrichen und der gewünschte Termin (08.12.) ebenfalls vorbei.
  Pinterest-Entwürfe verfallen nach 30 Tagen, der Entwurf lag seit dem 02.11. – er ist
  **sehr wahrscheinlich weg**. Bild und Texte liegen aber vollständig vor
  (`rauhnaechte_tageskarte.png`), also: neu anlegen statt suchen.
- **Pins 8–11 (Rauhnächte)** – `pinterest-nachschub-rauhnaechte`, Frist **20.12.**,
  noch 10 Tage. Alle vier PNG liegen gebaut in
  `almanach/website/bilder/werbemittel/pinterest/`.

**Vorschlag für einen einzigen Durchgang im Pin-Builder** (alle fünf liegen im
30-Tage-Fenster, also heute einstellbar):

| Pin | Datei | Pinnwand | Termin |
|---|---|---|---|
| 8 Zwölf Karten | `rauhnaechte_zwoelf_karten.png` | Rauhnächte | 12.12., 12:00 |
| 3 Tageskarte | `rauhnaechte_tageskarte.png` | Rauhnächte | 15.12., 12:00 |
| 9 Zwischen den Jahren | `rauhnaechte_zwischen_den_jahren.png` | Rauhnächte | 19.12., 12:00 |
| 10 Räuchern | `kraeuter_sammeln_raeuchern.png` | Kräuter sammeln | 23.12., 12:00 |
| 11 Stein des Tages | `mondkalender_garten_stein.png` | Mondkalender & Garten | 27.12., 12:00 |

Gegenüber dem Plan vom 17.11. sind die Termine um ein bis vier Tage verschoben: Pin 3
rückt ein, die Reihe bleibt gleichmäßig, und der letzte liegt weiter in den Rauhnächten.
Titel, Beschreibung, Link und Alternativtext stehen für alle fünf fertig in der
Pinterest-Mappe – nichts davon muss neu geschrieben werden.

---

## Offener Punkt: elf Werbeseiten reichen die Quelle nicht weiter

Nur `almanach/website/index.html` (und die englische Fassung) hängt `utm_source` an den
Play-Link weiter. Bei Wortgenau, Zunft, Kopfkarte und den übrigen acht Seiten endet der
Parameter auf der Werbeseite – ein Post für sie ist deshalb **nicht messbar**, die Play
Console sieht nur „direkt“.

Das ist eine Änderung an elf Seiten, die live stehen, also keine, die ich nebenbei
mache. Der Mechanismus ist fertig und bewährt (Allowlist plus Weitergabe, 15 Zeilen
JavaScript) und ließe sich übertragen. Sag Bescheid, dann baue ich es – sinnvollerweise
**bevor** Entwurf A gepostet wird, sonst ist auch dieser Post nicht messbar.

---

## Glasleger – der Start (Anlass `glasleger-start-bluesky`)

**Stand 23.12.2026:** Im App Store seit dem 10.12. (`id6840641461`), bei Google Play ist
die Produktionsfassung 0.1.0 (2) seit heute, 20:30 Uhr, in der Prüfung – Produktionszugriff
erteilt um 17:42 Uhr. Die Werbeseite ist seit heute sichtbar (kein `noindex` mehr).

**Zwei Entwürfe, und welcher gilt, entscheidet der Laden, nicht der Kalender.**

### Entwurf A – wenn die Play-Fassung live ist (der Normalfall) · **gepostet 23.12.2026**

> Draußen: <https://bsky.app/profile/wunderkammer-apps.de/post/3n5edmggher2e> – 286 von
> 300 Zeichen, ein anklickbarer Verweis, öffentlich über `public.api.bsky.app`
> gegengeprüft. Google hat am selben Abend freigegeben, der Fall für Entwurf B ist
> damit nie eingetreten.


> Glasleger ist da: ein Puzzle aus Lasurglas. Jede Scheibe bringt ihre Farbe schon mit,
> zwei übereinander mischen sie – Gelb über Blau gibt Grün. Sieben Stufen, eigene Fotos
> als Glas, keine Werbung, kein Abo. Jetzt bei Google Play und im App Store.
> https://glasleger.wunderkammer-apps.de/

**286 Zeichen** (gemessen, Link eingerechnet).

### Entwurf B – falls Googles Prüfung länger als eine Woche dauert · **nicht gebraucht**

> Glasleger ist im App Store: ein Puzzle aus Lasurglas. Jede Scheibe bringt ihre Farbe
> schon mit, zwei übereinander mischen sie – Gelb über Blau gibt Grün. Sieben Stufen,
> eigene Fotos als Glas, keine Werbung, kein Abo. Die Android-Fassung folgt.
> https://glasleger.wunderkammer-apps.de/

**283 Zeichen** (gemessen).

**Warum zwei:** Ein Startpost, der beide Läden nennt, ist nur dann wahr, wenn beide
offen sind. Apple steht seit dreizehn Tagen offen, ohne dass es irgendwo gesagt wurde –
*und genau dieselbe Lücke hat die Werbeseite dreizehn Tage lang behauptet, es sei alles
noch im Test.* B ist der Satz, der heute schon stimmt; A der, der in ein paar Tagen
stimmt und mehr sagt. Vorschlag: bis zum **30.12.** auf A warten, danach B posten.

**Bild:** keines. Die drei Posts vom 12.12. hatten eines; hier trägt der Link eine
eigene Vorschaukarte (`og-de.png`, das Maßwerkfenster mit dem Satz *„Gelb über Blau
ergibt Grün"*) – ein zweites Bild daneben wäre dasselbe Motiv doppelt.

---

## DeepWave 1.7.2 für iPhone (Anlass `deepwave-ios-172`) · **Entwurf B gepostet 23.12.2026**

**Die Bedingung des Anlasses ist erfüllt** – sie lautete »posten, wenn Apple freigegeben hat
*und* die Store-Seite die neue Fassung zeigt«. Gemessen am 23.12.2026: `appstore.py status`
meldet 1.7.2 als `READY_FOR_DISTRIBUTION` (am 21.12. stand dort noch
`WAITING_FOR_REVIEW`), und der öffentliche Eintrag nennt **Version 1.7.2, veröffentlicht am
22.12.2026**. Bis heute stand im Register deshalb `faellig: null`, und der Sitzungsstart
meldete den Eintrag seit Tagen als ungültig – *eine Bedingung, die niemand nachmißt, ist
kein Termin, sondern ein Zettel*.

Es ist der größere Sprung von beiden Läden: 1.5.2 → 1.7.2, also zwei Versionen auf einmal.

### Entwurf A – was neu ist, in der Reihenfolge der Versionshinweise

> DeepWave für iPhone springt von 1.5.2 auf 1.7.2: Flüsterspur (eigene Sätze leise im
> Klang, hörbar statt unterschwellig), Kurse, Klangschalen – und VoiceOver. Vieles davon
> erreicht iOS zum ersten Mal.
> https://deepwave.wunderkammer-apps.de/

**238 Zeichen** (gemessen, Link eingerechnet).

### Entwurf B – eine Sache statt einer Liste

> Neu für iPhone: DeepWave 1.7.2. Die Flüsterspur mischt deine eigenen Sätze leise in den
> Klang – hörbar, nicht unterschwellig, gesprochen ohne Netz. Dazu Kurse, Klangschalen und
> VoiceOver.
> https://deepwave.wunderkammer-apps.de/

**226 Zeichen** (gemessen). **Gewählt und draußen:**
<https://bsky.app/profile/wunderkammer-apps.de/post/3n5efpp6fxo2t> – öffentlich über
`public.api.bsky.app` gegengeprüft. Empfehlung war **B** – die Flüsterspur ist das Neue, und eine
Aufzählung von vier Dingen hat keinen Haken, an dem jemand hängenbleibt.

**Keine Versionsnummer im ersten Satz von B**, weil sie niemandem etwas sagt, der die App
nicht hat; sie steht trotzdem drin, weil sie denen etwas sagt, die sie haben.

