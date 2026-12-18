# Prüfbericht 010 – Smalltalk („Smalltalk nervt? Warum wir uns nicht tiefer trauen“)

## Technik (engine/qa.py + ebur128, video_final.mp4)
| Prüfung | OK | Wert |
|---|---|---|
| Länge > 8:00 | ✅ | 13:04 (ffprobe 784,9 s) |
| Auflösung 1920×1080 | ✅ | 1920×1080 |
| Tonspur vorhanden | ✅ | ja |
| Lautheit −16…−14 LUFS | ✅ | −14,4 LUFS |
| True Peak ≤ −2 dBTP | ✅ | −2,7 dBFS Spitze |
| Thumbnail 1280×720 | ✅ | 1280×720 |
| Thumbnail ≤ 2 MB | ✅ | 1,21 MB |
| Dateigröße < 299 MB | ✅ | ~79 MB |

## Ton (audiokit + earshot + Gemini, Skill doku-ohren)
| Prüfung | Ergebnis |
|---|---|
| Sounds | 55 Effekte (~4,2/Min.) aus assets/sfx (pop, pop_klein, klang, schwenk) + Laurins Goldsmith-Sounds sub_drop/slap/paper; keine Marker-/Zeichen-Sounds; Kapitel-Sound nur klang |
| Neuer Sound | Zug-Atmo unter der Pendler-Szene in K6 (22 s mit Blenden). Freesound zuerst gesucht (Zug, Meer, Kaffeemaschine): Treffer kamen, aber keiner bestand den sk.py-Filter (Lizenz/Länge/earshot-Rang). Aus dem Bestand: Laurins Goldsmith-Sound subway_train (CC0). Gemini-Casting A (roh) vs. B (Tiefpass): **A PREMIUM**, B OK → A eingebaut (master.py) |
| audiokit | Musik unter Stimme 15,4 dB (Laurins Regel ≥ 16 dB knapp verfehlt, wie bei 008/009); 1 Lücke ohne neuen Ton-Reiz 8:49–9:14 (25 s, Bild wechselt dort weiter: Handy-Missionen, Stein schrumpft) |
| earshot critique (Doku-Profil) | ✅ **launch-grade**, 21/23 (gewichtet 95 %), **0 critical, 0 major** (minor: wenig Sub, fast mono – Musikbibliothek) |
| Gemini-Vorschau (gemini-3-flash-preview, 0:00–2:00) | Stimme „exzellent“, Musik gut unter der Stimme, Pops sitzen. Vorschläge: Foley in der Kaffeeküche, Meeresrauschen bei der Insel, Kapitel-Klang „etwas spitz“. Nicht umgesetzt: Freesound lieferte nichts Brauchbares, EFFEKTE.md verlangt wenige Sounds; Kapitel-Klang ist Laurins Erkennungssound. Laurin bitte bei Gelegenheit reinhören (Insel-Szene 0:51–1:10). |
| Spracherkennung (Parakeet) | Je Kapitel-Datei 93,1–100 % (Abweichungen nur Zahlen/Namen). Am fertigen Ton 95,7 %; Einzelstellen an Chunk-Grenzen (K0 „Am Ende dieses Videos“) im 8-s-Ausschnitt geprüft: vollständig |

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar ab | ~5 s („Und, wie war dein Wochenende? Gut. Und deins? Auch gut.“ – Bild: Kaffeeküche, Thumbnail-Szene) ✅ |
| Offene Frage | 29 s „Warum eigentlich?“ (Ziel ≤ 15 s verfehlt; Neugier ab 13 s: Gedankenblase „was dich wirklich bewegt“, „Aber du sagst es nicht“) |
| Versprechen | ✅ „Am Ende dieses Videos kennst du diesen Denkfehler. Und eine einfache Frage …“ (Auflösung 6:13 und 10:43, Schluss 12:12) |
| Hook-Länge | 49 s (Ziel 30–40 s, etwas lang) |

## Bild-Drehbuch
`python3 engine/bilddrehbuch.py …/bilddrehbuch.json --kanal denkmuster` → OK ✅ (228 Einstellungen, 17,4 Ereignisse/Min.). 14 Motion-Clips (flip ×3, bars ×2, stack ×2, flow ×3, phone ×2, counter, grid) Bild für Bild geprüft (5 Zeitpunkte je Clip, keine Kacheln). Kontaktabzug angesehen, behoben: Kalender über Sprechblase (Hook + Schluss), Pin/Glühbirne über Palme, Werkzeug-Label über Figur, rote Linie durch Karteikarte, Tonwellen über Zähler, Lupen-Label im Kopf, Info-Zettel über Trennlinie, Sprechblase über Karteikarte, Netz-Linien über Überschrift, Buch zu groß.

## Faktencheck (separate Agenten)
- [x] Faktencheck vor dem Einsprechen (faktencheck.md): **1 MUSS** umgesetzt (Kardas Exp. 4a: gemessen wurde, wie wichtig einem die *eigenen* Antworten sind, nicht die des Gegenübers), 9 SOLLTE umgesetzt (Mehl-Studierende in Texas; Milek inkl. Originalstichprobe; Exp. 2 nur Peinlichkeit stärker überschätzt; „im Schnitt danebenliegen“ statt „fast alle“; Epley/Schroeder „niemand abgewiesen“ = echter Zugversuch; Kardas-Grenze „beide wussten, dass es eine Übung war“; Smalltalk-Aussage korrelativ; Aron: Fremde statt „Paare“; Sandstrom: Erwartung von Ablehnung, Vergleich mit Beobachtern).
- [x] Unabhängige Endkontrolle (Sprechtext, 228 Bildtexte, Motion-Werte, Beschreibung, alle DOIs; faktencheck_final.md): **0 MUSS**. 3 SOLLTE umgesetzt: Zitat-Karte „Nicholas Epley (sinngemäß)“, Karteikarte Hart u. a. ohne unbelegtes „USA“, Hinweis zu Exp. 6b (keine klare Vorliebe für künftige Gespräche) in der Beschreibung.

## Recht / Lizenzen / YouTube
- [x] Keine echten Personenfotos, keine Logos/Marken (alles gezeichnet; Thumbnail: KI-Illustration einer fiktiven Person; Café ohne Markennamen)
- [x] Äußerungsrecht: über reale Forscher nur belegte Studienfakten; Epley-Zitat als „sinngemäß“ gekennzeichnet
- [x] Sounds: assets/sfx + Laurins Goldsmith-Sounds (sub_drop, slap, paper, subway_train; CC0); Kapitel-Sound nur klang
- [x] Musik: assets/music (eigene Tracks), keine neue Musik
- [x] Stimme: Higgsfield „Helena“ (ElevenLabs); KI-Hinweis in der Beschreibung
- [x] Quellen vollständig in der Beschreibung (10 Studien + Pressemitteilung); keine Zeichen < >
- [x] Kein Gesundheitsthema im engeren Sinn; Hinweis „niemand muss jedes Gespräch vertiefen“ im Video
