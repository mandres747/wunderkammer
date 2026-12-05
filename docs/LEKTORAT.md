# Endlektorat – Wunderkammer (Play-Entwicklerseite)

## 2026-09-26 – Kopfbild „Sammlerbogen“

**Umfang:** alle Texte im Kopfbild `store/developer_header_4096x2304.png` (erzeugt von
`store/make_developer_page.py`), Werbetext der Entwicklerseite (en-US) geprüft, nicht geändert.

| Text | Befund |
|---|---|
| „Wunderkammer“ | ok |
| „Kleine Apps, sorgfältig gemacht.“ | ok |
| „Lesen · Lernen · Spielen · Entspannen“ | ok, Mittelpunkte mit Leerzeichen, deckt die sechs Kategorien-Etiketten ab |
| „offline · ohne Werbung · ohne Tracker“ | inhaltlich geprüft: keine App zeigt Werbung oder bindet Tracker ein; „offline“ = ohne Internet nutzbar (WLAN-Party von Nenne drei läuft nur im lokalen Netz). Gedankenstriche des Entwurfs durch Mittelpunkte ersetzt, wie in der Zeile darüber |
| Kartenetiketten: Wortgenau/Lesen, Malfeld/Lernen, Lesepfadfinder/Lesen, Mancala Ukoo/Spielen, Nenne drei/Spielen, DeepWave/Entspannen | Namen wie im Store; „Nenne drei …“ ohne Auslassungspunkte, weil die Karte nur den Namen trägt |
| Werbetext en-US „Small apps, carefully made: reading, learning, games, relaxation – offline, no ads, no trackers.“ | ok, stimmt mit dem Bild überein |

**Bewusst belassen:** Das Kopfbild ist nur deutsch (Play zeigt ein Bild für alle Sprachen), der
Werbetext ist englisch als Standard. Entwicklersymbol ohne Text.

## 2026-10-03 – Startseite wunderkammer-apps.de (DE + EN)

**Umfang:** `index.html`, `en/index.html` (erzeugt von `store/make_startseite_en.py`), Alt-Texte,
Meta-/OG-Texte, OG-Bilder `assets/bilder/og-de.png`/`og-en.png`.

**Fakten geprüft:** Store-Status per Play-Seite (200 = öffentlich: Nenne drei, DeepWave, Lesepfadfinder,
Mancala Ukoo; 404 = noch im Test: die übrigen sieben). „Ohne Werbung/Konto/Abo“, „gratis ausprobieren“,
„keine Tracker“ und Einzelangaben (2.002 Aufgaben, > 30 Presets, ein Buch gratis, Kalah + Oware gratis,
WLAN-Party) gegen die Texte der lektorierten App-Seiten in `seiten/<sub>/` abgeglichen.
„Ohne Internet“: auf allen App-Seiten so belegt (Käufe brauchen kurz Verbindung – so formuliert).

**Typografie:** deutsche Anführungen nicht nötig; Gedankenstriche –, Mittelpunkte mit Leerzeichen,
„2.002“ mit Tausenderpunkt, Anrede durchgehend „du“ (Mancala-Seite siezt – bewusst belassen, eigene Seite).

**Englisch:** Namen wie im Store (Guild of Six, The Ninth Notch; Nenne drei, Kopfkarte, Wortgenau,
Mühlenarchiv bleiben deutsch). Rein deutsche Apps sind mit „German“ gekennzeichnet (Lesepfadfinder,
Malfeld, Einsatz), ebenso Datenschutz und Impressum. Nenne drei ohne Screenshot, weil es nur deutsche
Telefonbilder gibt.

**Bewusst belassen:** Markenhinweis im Wortlaut von Google („Google Play-Logo“).

## 2026-12-05 – Wortgenau-Werbeseite, beide Plattformen (DE + EN)

**Anlass:** Nachfrage, ob die Wunderkammer für iOS 1.1.1 nachzuziehen war. War sie
nicht – die Seiten tragen nirgends eine Versionsnummer, die Apple-Abzeichen stehen
seit dem 03.12. (`22cb772`), und die zwei Änderungen von 1.1.1 (Gutenberg-Marken,
Rückfrage vor dem Entfernen) berühren keine Aussage der Seite. Beim Nachsehen fiel
aber auf, was der Umbau auf zwei Plattformen am 03.12. liegen gelassen hatte.

**Umfang:** `seiten/wortgenau/index.html`, `seiten/wortgenau/en/index.html`.

**Der Kern:** Seit dem 03.12. gilt die Seite für Android *und* iOS (`<title>`,
`operatingSystem: [Android, iOS]`, Abzeichen beider Läden) – die Funktionslisten
waren aber noch die der Android-Seite. Prüfpunkt 4 des Endlektorats (»jede
Behauptung stimmt mit dem Code überein«) war damit für iPhone-Leser verletzt.
Maßstab war nicht die Vermutung, sondern der **ausgelieferte Apple-Store-Text**
(`wortgenau/store/appstore/de-DE/description.txt`), der genau diese drei Punkte
bewusst wegließ, und der Code dahinter.

| Befund | Beleg | Berichtigt zu |
|---|---|---|
| »Artikel aus jeder App teilen oder eine URL einfügen« (gratis) | iOS nimmt nichts per Teilen an: `ACTION_SEND` nur in `app/src/main/java/com/wortgenau/app/MainActivity.kt`, in `shared/src/iosMain/…/Systemdialoge.ios.kt` steht nur `UIActivityViewController`, also Teilen **nach draußen**. Apple-Text: »Eine URL einfügen« | »Eine URL einfügen – auf Android außerdem Artikel aus jeder App teilen« |
| »Steuerung über die Lautstärketasten« (barrierefrei) | `KEYCODE_VOLUME` nur in `MainActivity.kt`; im Apple-Text nicht aufgeführt | »… (Android)« |
| »TalkBack«, zweimal je Sprache | auf iOS heißt der Bildschirmleser VoiceOver; die Store-Texte unterscheiden das seit 1.1.0 (`store/appstore/…` VoiceOver, `store/play/…` TalkBack), die Seite nicht | »TalkBack und VoiceOver« bzw. »der Bildschirmleser mit eigenen Aktionen« |
| FAQ: »mit zwei Unterschieden« – und der Hinweis unter den Abzeichen verlinkt sie als die ganze Auskunft | es sind vier: Vorlesen, EPUB-Ordner, Teilen-Aufnahme, Lautstärketasten | »vier Unterschieden«, alle vier benannt; Hinweiszeile mitgezählt |
| Vokabelblitz fehlte **ganz** (null Treffer für »Vokabel«) | beide Store-Texte bewerben ihn seit 1.1.0; `Freemium.FREE_PACK_WORDS = 50` | je eine Zeile in Gratis und Vollversion, Wortlaut aus dem ausgelieferten Play-Text |

Mitgezogen, weil derselbe Fehler: die Zielgruppenkarte »Artikel-Leser« (beschrieb
den Weg per Teilen als den einen Weg), »Bücherwürmer« und »Wer anders besser
liest« (EPUB-Ordner, TalkBack, Lautstärketasten), die Preiskarte »Gratis«
(»Teilen«) und die FAQ »Welche Dateien kann ich öffnen?« (»geteilten Text«).
Je 13 Ersetzungen in DE und EN, jede mit genau einem Treffer, CRLF erhalten,
HTML gegengeprüft (keine offenen Elemente).

**Bewusst belassen:** Die Angabe »Vorgelesen wird mit der Sprachausgabe des
Systems« bleibt als Unterschied stehen, obwohl Android ebenfalls die
System-Sprachausgabe nutzt – sie stand vor diesem Durchgang schon da und ist keine
falsche Zusage. Das `installUrl` im JSON-LD nennt weiterhin nur Play; falsch ist
das nicht, nur unvollständig, und schema.org sieht dort ein Feld vor.
