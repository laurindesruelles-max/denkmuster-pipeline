# Lessons (Denkmuster)

> **Seit 20.11.2026 zuerst lesen:** `HANDWERK.md` (Regeln für alle Kanäle) und `EFFEKTE.md` (Handschrift und erlaubte Effekte dieses Kanals, von Laurin abgenommen). Bei Widerspruch gelten diese beiden Dateien.


- 17.11.2026 Pilot 001 „Menschen, die gern allein sind“: Whiteboard-Stil gewählt (statt 2D-Flat/Comic). Strichmännchen im Thumbnail abgelehnt („muss mehr Klicks, professioneller“) → illustriertes Higgsfield-Motiv + große Inter-Black-Schrift (Variante „GERN ALLEIN? Dein Gehirn tickt anders.“).
- Marker-/Zeichen-Sounds komplett raus (Laurin: „ganz ganz schlimm“, auch SFX-Kit-Alternativen abgelehnt).
- Freie CC0-Musik (Komiku/HoliznaCC0/xik …) abgelehnt; eigene cinematic Tracks (Higgsfield ElevenLabs Music) angenommen.
- Kapitelkarten ~2 s stehen lassen.
- Faktencheck-Agent fand 2 echte Fehler: „die meisten“ statt „viele“ (Wilson 2014: nur 18 von 42 drückten) und eine Schlussaussage, die einem eigenen Kapitel widersprach. → Überall vorsichtig formulieren („im Schnitt“, „vieles spricht dafür“), Zusammenhang ≠ Ursache, Ausreißer kennzeichnen.
- Korrekturen ohne komplettes Neueinsprechen: nur betroffene Kapitel neu erzeugen; im Hook einzelne Sätze einsetzen (siehe videos/001/intro.py V()).
- Caveat hat keine Pfeile (↑↓→) → Wörter verwenden.
- Higgsfield text2speech: max. ~4 parallel, sonst 429.
- mcp.vidiq.com ist aus der Sandbox gesperrt → Uploads über Higgsfield-cloudfront-URL an vidIQ geben.
- sfxmint.com drosselt Downloads (429) → zuerst Hugging-Face-Sample bzw. SFX Kit (GitHub).
- 18.11.2026 Kamera-Bug in kit.py behoben: Kapitelkarten wurden im Konstruktor angelegt, dadurch startete jede Fahrt an der zuletzt *programmierten* Position (Hook-Anfang zeigte leeres Board, Sprünge vor Kapitelkarten). Jetzt sammelt `go()` Fahrten und `build_cam()` baut die Keyframes chronologisch. Neu: `engine/preview.py videos/NNN [Kapitel]` = Kontaktabzug ohne Rendern (Layout prüfen vor dem 16-Min-Render).
- Faktencheck VOR dem Einsprechen laufen lassen (Skript als skript.md) spart Credits und Neu-Renders; danach am fertigen Video nur noch Kurzcheck.
- Kosten: Helena kostet ~4–5 Credits pro Kapitel (10 Kapitel ≈ 45). Für ~30 Credits: weniger, längere Kapitel-Dateien (z. B. 2 Kapitel pro Datei) prüfen.
- vidIQ-Guthaben kann 0 sein (Reset 7.12.) → Titel-Scoring überspringen, Upload/Entwurf/Veröffentlichen kosten 0 Credits.

## Video-Log
| Nr. | Datum | Titel | Länge | Credits (Higgsfield) | Status |
|---|---|---|---|---|---|
| 001 | 17.11.2026 | Menschen, die gern allein sind, haben diese seltene Eigenschaft | >8 Min. | – | öffentlich |
| 002 | 18.11.2026 | Warum das Warten auf GTA 6 schöner sein kann als das Spiel (https://www.youtube.com/watch?v=v4u2cwV5TzM) | 11:58 | ~50 | öffentlich |
| 003 | 21.11.2026 | Warum Menschen, die nie um Hilfe bitten, sich so oft irren (https://www.youtube.com/watch?v=aBJTAT7Wwac) | 10:30 | ~37 | geplant: öffentlich 22.11.2026, 17:00 |
| 004 | 24.11.2026 | Der Halo-Effekt: Warum wir schönen Menschen mehr zutrauen (https://www.youtube.com/watch?v=87ZQLKN6svo) | 11:43 | ~39 | öffentlich seit 25.11.2026 (Laurins Ja) |
| 005 | 27.11.2026 | Aufschieben ist keine Faulheit: Was wirklich in deinem Kopf passiert (https://www.youtube.com/watch?v=MCDKRh0UzFA) | 12:51 | ~38 | eingeplant: öffentlich So 29.11.2026, 17:00 |
| 006 | 30.11.2026 | Warum dir ein Lied erst beim dritten Hören gefällt (https://www.youtube.com/watch?v=wZeIjl4yyjw) | 13:16 | ~30 | eingeplant: öffentlich Mi 02.12.2026, 17:00 |
| 007 | 07.12.2026 | Immer zu früh da? Das steckt wirklich dahinter (https://www.youtube.com/watch?v=zy08vIIqUtY) | 13:12 | ~37 | eingeplant: öffentlich Mi 09.12.2026, 17:00 |
| 008 | 11.12.2026 | War ich komisch? Warum andere dich mehr mögen, als du denkst (https://www.youtube.com/watch?v=ivieoVYnCQY) | 11:59 | ~35 | eingeplant: öffentlich So 13.12.2026, 17:00 |
| 009 | 14.12.2026 | Ständig Sorry? Warum manche sich für alles entschuldigen (https://www.youtube.com/watch?v=PtB-jRP_i4k) | 13:14 | ~34 | eingeplant: öffentlich Mi 16.12.2026, 17:00 |
| 010 | 18.12.2026 | Smalltalk nervt? Warum wir uns nicht tiefer trauen (https://www.youtube.com/watch?v=0ifwoVVKGKY) | 13:04 | ~37 (Kontostand) | eingeplant: öffentlich So 20.12.2026, 17:00 |

## Ton & Musik mit audiokit (Laurin 18.11.2026)
Problem: Soundeffekte oft unpassend/billig, Musik zu gleichförmig – Laurin schaut die eigenen Videos nicht zu Ende. vidIQ-Auswertung 18.11.: größter Absprung in den ersten ~30 s; Musik läuft 1,5–3 Min. gleich durch, kein Spannungsaufbau vor Enthüllungen; Passagen von 25–60 s ohne neuen Reiz.
- `setup.sh` lädt audiokit (Repo sound-mediathek) nach /home/claude/audiokit. Die Engine nutzt es automatisch und schreibt `ton_bericht.txt` – Bericht in qa.md übernehmen.
- Sounds werden vor dem Mischen aufgeräumt: gleiche Lautheit, Einblendungs-Sounds nicht im Dauerfeuer, max. 2 Sounds gleichzeitig, keine Endlos-Schleifen, defekte Dateien fliegen raus. Geräusche zu sichtbarer Bewegung bleiben.
- Musik nach Spannungskurve: Wechsel der Stelle/des Tracks spätestens alle ~60–80 s, Anschwellen vor Enthüllungen/Zahlen, Bogen pro Kapitel, Pegel automatisch unter der Stimme. Weiterhin nur die eigene Musik-Bibliothek, keine neuen Tracks.
- Im Skript Enthüllungen klar formulieren (Zahl, „aber“, „doch“, Frage → Antwort): daraus baut die Spannungskurve.
- Bericht meldet Lücken > 22 s ohne neuen Reiz → dort Bild/Effekt/Schnitt ergänzen, bevor gerendert wird.

## Hook-Regeln (Laurin 19.11.2026 – gilt ab dem nächsten Video)
Grundlage: Auswertung erfolgreicher Ausreißer-Videos in allen 5 Nischen (vidIQ), Hook-Studie mit über 4.000 Hooks aus Videos mit über 1 Mio. Aufrufen, Aprilynne Alters Intro-Formel. Es gibt keinen einzelnen besten Hook-Typ – aber alle erfolgreichen Hooks haben diesen Aufbau:
1. **Thema in 0–5 s gesagt UND gezeigt** – genau das, was Titel und Thumbnail versprechen; das Thumbnail-Motiv ist im ersten Bild zu sehen. Kein Datum, kein Logo, keine Vorrede als erster Satz.
2. **Offene Frage / Rätsel spätestens bei 10–15 s.** Die Antwort kommt frühestens im letzten Drittel.
3. **Konkretes Versprechen vor Hook-Ende** (was man am Ende weiß, wie viele Punkte, wer dahintersteckt).
4. **Bestes Material zuerst:** die stärkste Animation / das stärkste Bild gehört in den Hook.
5. **Kurz:** Hook-Länge siehe Kanal-Regel unten. Kontext erst danach, nicht vorne stapeln.
6. **Rehook:** Jedes Kapitel endet mit einer neuen offenen Frage.

**Prüfung vor dem Rendern** (in qa.md eintragen): Sekunde, ab der das Thema klar ist (≤ 5), Sekunde der offenen Frage (≤ 15), Versprechen ja/nein, Hook-Länge (Wörter ÷ 2,4 = Sekunden).
**Nach 48 h:** Retention bei 30 s per vidIQ (audience_retention) ins Video-Log. Ziel ≥ 70 %. Unter 50 % → beim nächsten Video den Alternativ-Typ unten nehmen.
**Denkmuster-Hook:** **Du-Alltagsszene im Präsens**, die der Zuschauer selbst kennt („Freitag, 18 Uhr. Dein Handy vibriert …“) → die Selbstzweifel-Frage („Stimmt etwas nicht mit mir?“) → Versprechen („Ich zeige dir sieben Gründe. Zähl mit, wie viele auf dich zutreffen.“). „du/dein“ ab dem ersten Satz. Die Studie kommt erst NACH dem Hook als Beleg. **Länge 30–40 s** (vorher 60–75 s – zu lang, Hook von 002 begann mit einem Datum, „dein Kopf“ erst nach ~50 s). Alternative: Du-Frage mit Gegen-Erwartung („Weißt du, was an … so seltsam ist? Sie sind ganz anders, als man denkt.“).

## Sound-Bibliothek aus Laurins Sammlung (19.11.2026)
- setup.sh lädt `bibliothek/denkmuster/` (NUR die Effekte dieses Kanals) + `bibliothek/gemeinsam/` (Foley, Atmos, Waffen) nach /home/claude/sfx-bibliothek/bibliothek. Liste: `bibliothek/denkmuster/LISTE.md` im Repo sound-mediathek.
- **Reihenfolge bei der Sound-Wahl:** 1. eigene assets/sfx (abgenommen) → 2. Bibliothek (`import bibliothek as BIB; BIB.pick("denkmuster", "whoosh", seed=<video-ordner>)`, `BIB.suche("auto")`) → 3. Hugging Face/SFXMint nur, wenn nichts passt.
- `seed` = Video-Ordner: so wechseln die Sounds von Video zu Video, ohne dass es zufällig klingt. Alle Bibliotheks-Sounds sind geprüft (audit.py), Memes/geschützte/kommerzielle Sounds sind aussortiert.
- Nie Effekte aus fremden Kanal-Ordnern nehmen; `reserve/` nur nach Rückfrage bei Laurin.

## Video 003 (21.11.2026)
- Laurin 21.11.2026: Bei Widerspruch zwischen geplantem Task („direkt öffentlich“) und HANDWERK.md („nur nach Laurins Ja“) → erst Entwurf, Laurin gibt frei.
- Neu: `engine/bausteine.py` mit den ANIMATION.md-Bausteinen (Karteikarte, Zahl in Handschrift, Mythos durchstreichen, Schlüsselwort, laufende Figur, Gedankenschleife, Gewicht, Netz, Zwei Wege, Tagesuhr, 100 Figuren, Kette, Skala, Ortsmarke).
- Bild-Drehbuch direkt aus scenes.py erzeugen: jede Einstellung mit `S(k, "Stichwort", Animation, zeigt, …)` setzen, `python3 scenes.py --drehbuch` schreibt bilddrehbuch.json (spart doppelte Arbeit, Zeiten stimmen exakt).
- Achtung `from kit import *` überschreibt eine eigene Variable `HERE` → im Videoordner `v.dir` nehmen.
- bilddrehbuch.py: „am/pm“-Regex meldete jedes deutsche „am“ als Uhrzeit → nur noch mit Ziffer davor (in den anderen Kanal-Repos genauso korrigieren).
- Farbregel streng: Blau/Orange nur an der Hauptfigur → Labels INK, Betonung RED (icons-Defaults wie check/bell/bulb/coin/building überschreiben).
- kit.py-Endmix landete bei True Peak +0,1 dBTP → danach zweistufig loudnorm I=−14/TP=−2 (Ergebnis −14,5 LUFS, −2,4 dBTP).
- Goldsmith-Sounds (paper_slide, sub_drop, slap) aus EFFEKTE.md durften aus der Sandbox nicht kopiert werden (Zugriff verweigert) → stattdessen eigene Sounds (stift_klick beim Durchstreichen, pop beim Einkreisen). Laurin: bitte diese drei Sounds in assets/sfx übernehmen, wenn sie für Denkmuster gelten sollen.
- Kosten: 10 Kapitel Helena = 27,6 Credits, Thumbnail 1,5 → ~29 Credits.
- Thumbnail 003 (Laurin 21.11.2026): „ALLES ALLEIN?“ abgelehnt („check ich nicht“, „als Zuschauer würde ich nicht verstehen, worum es geht“). Gewählt: Kistenberg + helfende Hand, Text „NIE UM HILFE BITTEN? / Das Nein kommt / seltener als gedacht.“ → Regel: Zeile 1 nennt das Thema wörtlich (wie im Titel), keine Rätsel-Kurzformel.

- **2D-Motion-Graphics (23.11.2026):** Laurin will das Handwerk der ANOM-Stilprobe (viel 2D-Animation, Bildwechsel alle 2–4 s) in jedem Kanal – als Erweiterung im eigenen Stil, nichts überschreiben; Unterschied nicht nur in Farben, sondern auch in Symbolen und Formen. Bisheriges (echte Fakten mit Quelle, Effekt-Katalog, Sounds) bleibt.

## Video 004 (24.11.2026)
- Thema aus dem Ideen-Speicher (Denkfehler-Format): Halo-Effekt. Titel-Score: „Der Halo-Effekt: …“ 81 > „Warum schöne Menschen klüger wirken …“ 70.
- Dyn-Funktionen (b.dyn) in scenes.py immer mit `X=X, Y=Y` als Default binden – sonst zeichnet die Funktion beim Rendern an den Koordinaten des letzten Kapitels (Waage und Boot fehlten im ersten Kontaktabzug).
- `hundert()` zeichnet immer 100 Figuren → für andere Anzahlen eigene `figuren(t, x, y, n)` (in 004/scenes.py).
- earshot-Kritik am kit.py-Mix: 3 major – (1) Stille unter Kapitelkarten bis 3,2 s, (2) kein Moment ragt heraus (lautester 3-s-Abschnitt nur +2,3 LU), (3) 0,4 s Leerlauf am Ende. Lösung ohne Neu-Rendern: leises Musikbett (−30 LUFS, Fade) unter jeder Kapitelkarte, eine Wendung (+3 LU, tiefer Treffer), Ende auf Ton-Ende trimmen, milde EQ → 0 major. Vorschlag: in kit.py einbauen (Musikbett unter Karte statt Stille, ein „großer Moment“ pro Video).
- Gemini-Casting: Goldsmith sub_drop+slap und paper PREMIUM für Denkmuster; pop als Zahl-/Abhak-Sound CHEAP. Gemini erfindet bei 16 kbps „Marker-Quietschen“ – immer gegen die Effektliste prüfen.
- Faktencheck-Kurzcheck nach dem Rendern fand noch einen Widerspruch Hook ↔ Kapitel („Ehrlichkeit“ im Hook, „kaum“ in K2) → Hook-Aufzählungen gegen alle Kapitel abgleichen, bevor eingesprochen wird.
- Kosten: 13 × Helena (10 + 3 Neueinsprachen) + 2 Thumbnail-Motive ≈ 39 Credits.
- **Abgeschnittene Buchstaben (Laurin 24.11.2026):** Die Schreib-Maske für Text in wb.py begann bei x0 statt x0 + x_bearing → letzter Buchstabe / letzte Ziffer rechts um 15–20 px abgeschnitten (betraf auch 001–003). Behoben in engine/wb.py + preview.py; 004 neu gerendert.
- **Motion-Graphics vergessen (Laurin 24.11.2026):** 004 wurde zuerst ohne die 2D-Motion-Graphics vom 23.11. gebaut – Skill und geplanter Task waren älter, README nannte sie nur „Erweiterung“. Jetzt Pflicht (README Schritt 6b, ≥ 8 Clips), Vorlage `motion(...)` in videos/004-halo-effekt/scenes.py (Vollbild-Overlay mit 0,25-s-Blende über b.overlay). Flip braucht front/back als Objekte {icon, title, sub}. Build ca. 1 Min. pro Clip.

## Video 005 (27.11.2026)
- Thema aus dem Ideen-Speicher (Aufschieben). Titel-Score: „Aufschieben ist keine Faulheit: …“ 83 > „Warum du alles aufschiebst …“ 78 > „Die Psychologie von Menschen, die alles aufschieben“ 77.
- **Zurückgezogene Studien prüfen:** Der Faktencheck fand, dass Ariely & Wertenbroch 2002 (Fristen/Korrekturlesen) am 02.09.2026 zurückgezogen wurde. Nicht mehr als Beleg nutzen. Daraus wurde eine Wendung („Der Fristen-Mythos“). Bei bekannten Klassikern immer Retraction Watch prüfen; bei Rückzügen nur belegte Fakten, keine Fälschungs-Unterstellung.
- **TTS kann Wörter verschlucken:** Helena ließ in K7 das Satzende „fertig“ weg (ASR auf der Einzeldatei, Pegel zeigte 1,5 s Stille). Deshalb ASR-Abgleich je Kapitel-Datei direkt nach dem Einsprechen, nicht erst am fertigen Video.
- Motion-Clips: Karten im `stack` immer mit echten Autoren/Jahren, keine Platzhalter wie „Studie 2008“; Balkenwerte nur echte Zahlen (z. B. r-Werte), nicht „schematisch“.
- Ein Render (13 Min. Video, 13 Motion-Clips) dauert ~20 Min. + ~1–1,5 Min. je neuem Clip → Faktencheck-Endkontrolle möglichst vor dem ersten Render abschließen.
- earshot: HF-Download über xet scheiterte → `HF_HUB_DISABLE_XET=1` setzen.

## Video 006 (30.11.2026)
- Thema aus dem Ideen-Speicher (Denkfehler/Alltag): Mere-Exposure. Titel-Score: „Warum dir ein Lied erst beim dritten Hören gefällt“ 79 > „Vertraut = gut? …“ 77 > „Warum wir mögen, was wir kennen: Der Mere-Exposure-Effekt“ 76. Thumbnail-Zeile 1 nennt das Titel-Thema („ERST BEIM 3. HÖREN?“).
- Faktencheck fand: Zajonc-1968-Wortliste enthält mit „lokanta“ ein echtes türkisches Wort → nie „alles Fantasiewörter“; Beispielwörter nur aus dem Volltext (Afworbu, Zabulon …). Montoya 2017 (nicht „Montoy“): umgekehrtes U vor allem bei Bildern.
- Motion `grid`: `hot` heißt „jede n-te Figur rot“ – für Anteile wie 21 von 33 neu `hotN` (die ersten n rot), in engine/motion/src/comps.tsx.
- Motion `flow` mit `branch.after` = letzter Knoten legt den Abzweig aus dem Bild → `after` höchstens vorletzter Knoten.
- Endmaster: alimiter nur bei 48 kHz ließ nach AAC True Peak +0,8 dBTP durch → Limiter bei 192 kHz, soxr-Resampling auf 48 kHz, zweiter Limiter, AAC 256k → −3,2 dBTP.
- earshot critique und Parakeet-ASR nicht gleichzeitig starten (earshot wurde bei 8 GB RAM gekillt).
- ASR am fertigen Video meldet an Chunk-Grenzen fehlende Wörter → verdächtige Stellen einzeln (8-s-Ausschnitt mit 1 s Stille) nachprüfen, bevor neu eingesprochen wird.
- Higgsfield-Kontostand sank während des Laufs um 66 Credits; erwartet für 10 × Helena + 2 Motive ≈ 30 – vermutlich liefen andere Kanäle parallel (transactions-Tool lieferte einen Schemafehler).

## Video 007 (07.12.2026)
- Thema aus dem Ideen-Speicher („Menschen, die …“-Format): immer zu früh. Titel-Score: „Immer zu früh da? Das steckt wirklich dahinter“ 78 > „Die Psychologie von Menschen, die immer zu früh kommen“ 77 > „Warum manche Menschen immer zu früh kommen“ 75.
- **Remotion-Kachelfehler:** Fast alle Motion-Clips enthielten gekachelte 3×3-Bilder (Chromium-GPU, concurrency 2). `ffmpeg -ss` und cv2 zeigten es gleich, also im Clip selbst. Fix in `engine/motion/render.mjs`: `chromiumOptions: {gl: "swangle"}`, concurrency 1 (Build ~1,2 Min. pro Clip). **Clips immer Bild für Bild ansehen** (Kontaktabzug mit 5 Zeitpunkten je Clip) – ältere Videos könnten betroffen sein.
- Helena verschluckt „du“ in „fragst du dich“ (zweimal) → Formulierung meiden („stellst du dir die Frage“, „beschäftigt dich“). Auch „Frühkommer“ und „die perfekte Fahrt“ kamen undeutlich.
- Faktencheck: Begriff „Planungsfehlschluss“ stammt von Kahneman & Tversky 1979, nicht von Buehler 1994; bei Klassikern immer nach dem Urheber eines Begriffs fragen.
- earshot: erster Endmix 1 major (Höhepunkt nur +2,7 LU), weil der Limiter den master.py-Swell plattdrückte → Swell erst im Endmaster vor dem Limiter setzen (+~5 dB, 3,5 s) → +4,7 LU, 0 major.
- Gemini 3-flash-preview/3.8/3.5 gaben 503 (überlastet) → `gemini-3.6-flash` lief. Gemini-Urteile widersprechen sich (Pops zu laut / gar keine SFX) – nur Fundstellen nutzen.
- „Ortsmarke“ steht in keiner Katalog-Tabelle → im Bild-Drehbuch als „Live-Strich“ führen (oder in ANIMATION.md aufnehmen lassen).

## Video 008 (11.12.2026)
- „Als Nächstes“ war leer; Planungsfehlschluss / „immer zu spät“ lagen zu nah an 007 → eigenes Thema (Denkfehler-Format): Liking Gap. Titel-Score: „War ich komisch? Warum andere dich mehr mögen, als du denkst“ 82 > „Warum du nach Gesprächen denkst, du warst komisch“ 79 > „Die Sympathie-Lücke: …“ 73.
- Faktencheck fand 4 MUSS, alle zur *Beschreibung* von Studien (welche Größe gemessen wurde, wann ein Anreiz galt, wer die Probanden ansprach, Logik zwischen zwei Sätzen) – die Zahlen selbst stimmten. → Beim Skript jede Studienbeschreibung gegen den Methodenteil prüfen, nicht nur die Ergebnisse.
- Jahreszahlen als **Erscheinungsjahr** sprechen („Eine Studie aus dem Jahr …“), sonst wirkt die Reihenfolge falsch (Yale-Wohnheim 2016 lief vor der Veröffentlichung 2018).
- `heart()` aus icons.py ist bei s=1 winzig → in scenes.py einmal mit Faktor 2,5 umwickeln.
- Zwei Marker auf derselben Skala überlappen → Beschriftungen in zwei Höhen (skala7 in 008/scenes.py).
- Endmaster mit mildem De-Esser + Höhen −5 dB ab 8 kHz brachte earshot von „close“ 19/23 auf **launch-grade** 21/23 (Gemini hatte Zischlaute bemängelt). Vorlage: 008/endmaster.sh.
- Gemini erfand wieder ein „Scribble-Geräusch“ (es gibt keine Marker-Sounds) – nur Fundstellen nutzen, die zu echten Effekten passen.
- Bildtext-Fallen: „64 % daneben“ ohne Bezugsgröße ist missverständlich → Bezugsgröße immer dazuschreiben.

## Video 009 (14.12.2026)
- „Als Nächstes“ war leer → aus dem Ideen-Speicher („Menschen, die …“-Format): Menschen, die sich ständig entschuldigen. Titel-Score: „Ständig Sorry? Warum manche sich für alles entschuldigen“ 84 > „Die Psychologie von Menschen, die …“ 77 > „Warum entschuldigst du dich ständig? …“ 76.
- Faktencheck vor dem Einsprechen: 0 MUSS, aber 13 SOLLTE – wieder fast alles *Studienbeschreibung* (wer befragt wurde und wo, was genau verglichen wurde, was gemessen wurde vs. was wir hineinlesen: „Mitgefühl“ war nicht gemessen, „Anerkennung“ = Narzissmus). Bei Gesetzen genau sagen, was sie regeln (Apology Act: kein Schuldbeweis, keine Klage-Sperre).
- Helena: „Merk dir das“ kam als „merkt ihr“, „Fehler eines“ als „Feh eines“ → Einzel-ASR hat es gefunden, Satz umformuliert, K3 neu (3 Credits).
- Neue Atmo nur in master.py einmischen (nicht in scenes.py backen): so kann das Gemini-Casting parallel zum 25-Min-Render laufen und ein CHEAP-Urteil kostet keinen Neu-Render. Casting: Goldsmith amb_rain „OK bis CHEAP“ (zu punktuell), sound-bibliothek ambience_rain_03_c3e1 „PREMIUM“. Freesound-Treffer wurde von sk.py wegen Rauschen aussortiert.
- Gemini-Vorschau kritisierte den sub_drop-Treffer bei der eingekreisten Zahl als „zu cineastisch“ und schlug ein Marker-Geräusch vor – beides gegen EFFEKTE.md/Laurin, also nicht übernommen. Laurin: bei Gelegenheit selbst entscheiden, ob der Zahl-Treffer leiser soll.
- Bild-Drehbuch-Prüfung meldet Motion-Clips > 6 s als „kein neues Ereignis“ → Zwischen-Ereignisse im Clip (nächste Nachricht im Handy, zweiter Balken, Zettel dreht sich) als eigene S()-Einträge führen.
- `sk.py check` wurde bei 8 GB RAM nach dem Sheet gekillt (OOM) – earshot critique separat laufen lassen und nur das Sheet aus sk.py nehmen.
- Gemini 503: mit 60-s-Pausen dreimal neu versuchen (engine/gemini_hoeren.py: generateContent, MP3 48 kbps inline), dann lief gemini-3-flash-preview.
- Kosten: 11 × Helena + 2 Thumbnail-Motive ≈ 34 Credits erwartet; der Kontostand sank im Lauf um 73,5 (vermutlich laufen andere Kanäle parallel).

## Video 010 (18.12.2026)
- „Als Nächstes“ war leer → aus dem Ideen-Speicher (Format aktuelle Studien): Smalltalk vs. tiefe Gespräche (Kardas, Kumar & Epley 2022). Titel-Score: „Smalltalk nervt? Warum wir uns nicht tiefer trauen“ 81 = „Der Denkfehler, der uns beim Smalltalk festhält“ 81 > „Warum wir Smalltalk machen, obwohl wir tiefe Gespräche lieben“ 80 → der erste passt wörtlich zum Thumbnail.
- Faktencheck fand 1 MUSS, wieder eine *Studienbeschreibung*: bei Kardas Exp. 4a wurde gefragt, wie wichtig einem die **eigenen** Antworten sind – nicht die des Gegenübers. → Bei „wir schätzen X vs. Y“-Befunden immer die genaue Item-Formulierung im Methodenteil lesen.
- Endkontrolle prüft jetzt auch Bildtexte (Karteikarten, Motion-Werte) und alle DOIs: fand ein unbelegtes „USA“ auf einer Karteikarte und eine Zitat-Karte, die wörtlich wirkte → Zitate echter Forscher im Bild nur mit „(sinngemäß)“, Karteikarten nur mit belegten Angaben.
- Endkontrolle lief parallel zum Render und war früh fertig → Render nach 10 Min. abgebrochen, Bild-Korrekturen eingebaut, neu gestartet; spart einen kompletten zweiten Render (~25 Min.). Faktencheck-Endkontrolle immer direkt nach `--drehbuch` starten.
- Freesound: `sk.py find … --online --immer` braucht mehr als 2 Min. (Download + earshot-Rang) → nie mit `timeout 110` starten, sondern mit nohup im Hintergrund. Für Meer und Kaffeemaschine bestand trotzdem kein Treffer den Filter; Zug-Atmo kam aus Laurins Goldsmith-Sounds (subway_train, Gemini PREMIUM).
- Gemini wünscht sich mehr Foley (Kaffeeküche, Meer) – Konflikt mit „wenige Sounds“ aus EFFEKTE.md. Laurin: Soll Denkmuster leise Raum-Atmos an Orts-Szenen bekommen (wie Regen in 009, Zug in 010)?
- Hook wieder 49 s und offene Frage erst bei 29 s → nächstes Mal die Warum-Frage spätestens im dritten Satz.
- Kosten: 10 × Helena + 2 Motive; Kontostand sank von 52,8 auf 16,15 (36,65, evtl. parallele Läufe). **Unter 30 Credits für den nächsten Lauf – Laurin muss aufladen.**
