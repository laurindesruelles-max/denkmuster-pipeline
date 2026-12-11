# Prüfbericht 008 – Liking Gap („War ich komisch? Warum andere dich mehr mögen, als du denkst“)

## Technik (engine/qa.py + ebur128, video_final.mp4)
| Prüfung | OK | Wert |
|---|---|---|
| Länge > 8:00 | ✅ | 11:59 (ffprobe 719,0 s) |
| Auflösung 1920×1080 | ✅ | 1920×1080 |
| Tonspur vorhanden | ✅ | ja |
| Lautheit −16…−14 LUFS | ✅ | −14,6 LUFS |
| True Peak ≤ −2 dBTP | ✅ | −2,6 dBTP |
| Thumbnail 1280×720 | ✅ | 1280×720 |
| Thumbnail ≤ 2 MB | ✅ | 1,11 MB |
| Dateigröße < 299 MB | ✅ | ~65 MB |

## Ton (audiokit + earshot + Gemini, Skill doku-ohren)
| Prüfung | Ergebnis |
|---|---|
| Sounds | 57 Effekte (~4,8/Min.), nur abgenommene assets/sfx (pop, pop_klein, klang, uhr_ticken) + Laurins Goldsmith-Sounds sub_drop/slap/paper; keine Marker-/Zeichen-Sounds; **keine neuen Sounds** → kein Freesound-Casting nötig |
| audiokit | Lücken ohne neuen Reiz > 22 s: 0; Musik unter Stimme 15,6 dB; 1 Stille-Loch > 2,5 s im kit-Mix → durch master.py (Musikbett unter Kapitelkarten) behoben |
| earshot critique (Doku-Profil), 1. Lauf | „close“ 19/23, 0 major (minor: Höhen/Mitten zu hell, Sub, Stereo) |
| Korrektur | Endmaster: milder De-Esser, Höhen −5 dB ab 8 kHz, −1 dB bei 3 kHz; Höhepunkt K1 „…als er selbst vermutete“ (1:30,7) +~5 dB vor dem Limiter |
| earshot critique, 2. Lauf | ✅ **launch-grade**, 21/23 (gewichtet 95 %), **0 critical, 0 major** (minor: wenig Sub, fast mono – Musikbibliothek) |
| Gemini-Vorschau (gemini-3-flash-preview, 0:00–2:00) | „fast bereit“. Fundstellen: Pop beim Handy-Clip ~0:20 etwas scharf, Kapitel-Klang 0:37 etwas laut, Zischlaute → De-Esser im Endmaster ergänzt. „Scribble-Geräusch 0:07“ gibt es nicht (keine Marker-Sounds, bekannte Gemini-Halluzination). Laurin bitte bei Gelegenheit selbst reinhören. |
| sk.py check | −14,6 LUFS / −2,6 dBTP; Sync zu Schnitten 81 % innerhalb 100 ms; sheet.png angesehen: Stimme klar über Musik, Bett unter Kapitelkarten |
| Spracherkennung am fertigen Ton (Parakeet) | ✅ 94,9 % wörtlich (Abweichungen fast nur Zahlen/Namen). ASR je Kapitel-Datei nach dem Einsprechen: 92,7–98,7 % (Zahlen/Namen); Verdachtsstellen („Woher kommst du?“, „Wofür bist du…“, „stellt sich“) per Einzel-ASR geprüft: vorhanden |

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar ab | 0–4 s („Ein Gespräch ist vorbei, und dein Kopf fragt: War ich komisch?“ – Bild: Gespräch am Tisch + rote Gedankenblase; Thumbnail-Motiv Frau auf Sofa mit Gedankenblase) ✅ |
| Offene Frage | ~3 s „War ich komisch?“, ~28 s „Aber warum täuscht dich dein Kopf so verlässlich?“ ✅ |
| Versprechen | ✅ „Am Ende kennst du drei Wege, die dir nach Gesprächen helfen können.“ |
| Hook-Länge | 37 s ✅ |

## Bild-Drehbuch
`python3 engine/bilddrehbuch.py …/bilddrehbuch.json --kanal denkmuster` → OK ✅ (196 Einstellungen, 16,3 Ereignisse/Min.). 11 Motion-Clips (phone, bars ×3, counter, flip ×3, flow, grid … ) Bild für Bild geprüft (keine Kacheln). Kontaktabzüge zweimal angesehen, behoben: winzige Herzen (Skalierung), überlappende Skalen-Beschriftungen, Workshop-Karte zu breit, 100 Figuren/Label, Gewicht-Label, „$100“, Zeit/Geld-Kreuze, Kette über Text, Pult/Label, Gedankenblase über verdeckter Karte, Kreisdiagramm 47 % neu.

## Faktencheck (separate Agenten)
- [x] Faktencheck vor dem Einsprechen: 4 MUSS umgesetzt (Workshop-Studie maß „interessant“, nicht Mögen; 100-Dollar-Anreiz nur bei der letzten Messung; Logik „Zeit hilft nicht“ korrigiert; Pendler wurden vom Forschungsteam angesprochen, nicht von Epley/Schroeder selbst) + SOLL umgesetzt (Jahre als Erscheinungsjahre, Monate Okt/Dez/Feb, keine erfundenen Signale, „Forschende vermuten“, Studie-2-Methode genau, Redner-Nervosität aus Savitsky & Gilovich 2003, Fahrt nur vs. Allein-Gruppe, „Mut“ statt „Mut und Ehrlichkeit“, Verletzlichkeit statt Patzer, „im Schnitt“).
- [x] Unabhängige Endkontrolle (Sprechtext, Bildtexte, Beschreibung, DOIs): **veröffentlichbar ja, 0 MUSS**. SOLL umgesetzt: Bildzeile „64 % daneben“ um „gemessen an der Gesprächsdauer“ ergänzt. Offen gelassen (Kleinigkeiten, Sprechtext schon eingesprochen): „fast eine Dreiviertelstunde“ (max. 45 Min.), T-Shirt-Peinlichkeit wurde im Vortest fürs Tragen bewertet.

## Recht / Lizenzen / YouTube
- [x] Keine echten Personenfotos, keine Logos/Marken (alles gezeichnet; T-Shirt-Gesicht erfunden; Thumbnail: KI-Illustration einer fiktiven Person)
- [x] Äußerungsrecht: der Sänger aus der Spotlight-Studie wird nicht genannt; über reale Forscher nur belegte Studienfakten
- [x] Sounds: assets/sfx + Laurins Goldsmith-Sounds; Kapitel-Sound nur klang
- [x] Musik: assets/music (eigene Tracks), keine neue Musik
- [x] Stimme: Higgsfield „Helena“ (ElevenLabs); KI-Hinweis in der Beschreibung
- [x] Quellen vollständig in der Beschreibung (8 Einträge mit DOI); keine Zeichen < >
- [x] Gesundheitsnah (Angst vor Gesprächen): Hinweis im Video und „ersetzt keine Beratung“ in der Beschreibung
