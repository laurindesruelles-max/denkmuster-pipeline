# Prüfbericht 007 – Immer zu früh („Immer zu früh da? Das steckt wirklich dahinter“)

## Technik (engine/qa.py + ebur128, video_final.mp4)
| Prüfung | OK | Wert |
|---|---|---|
| Länge > 8:00 | ✅ | 13:12 (ffprobe 792,3 s) |
| Auflösung 1920×1080 | ✅ | 1920×1080 |
| Tonspur vorhanden | ✅ | ja |
| Lautheit −16…−14 LUFS | ✅ | −14,7 LUFS |
| True Peak ≤ −2 dBTP | ✅ | −2,2 dBTP |
| Thumbnail 1280×720 | ✅ | 1280×720 |
| Thumbnail ≤ 2 MB | ✅ | 1,24 MB |
| Dateigröße < 299 MB | ✅ | 80 MB |

## Ton (audiokit + earshot + Gemini, Skill doku-ohren)
| Prüfung | Ergebnis |
|---|---|
| Sounds | 85 Effekte (~6,4/Min.), nur abgenommene assets/sfx (pop, pop_klein, schwenk, klang, uhr_ticken) + Laurins Goldsmith-Sounds sub_drop/slap/paper; keine Marker-/Zeichen-Sounds; **keine neuen Sounds** → kein Freesound-Casting nötig |
| audiokit | Lücken ohne neuen Reiz > 22 s: 0; Musik unter Stimme 15,4 dB; Musik ohne Bewegung > 75 s: keine |
| earshot critique (Doku-Profil), 1. Lauf | „close“ 18/23, **1 major**: lautester 3-s-Abschnitt nur +2,7 LU |
| Korrektur | Höhepunkt 2:49,8 (K2 „Doch die meisten machten genau das **Gegenteil**“, Flip) im Endmaster um ~+5 dB angehoben, Limiter 192 kHz + 48 kHz |
| earshot critique, 2. Lauf | ✅ „close“, 19/23 (gewichtet 90 %), **0 critical, 0 major** (lautester 3-s-Abschnitt +4,7 LU; Rest minor: fast mono, Höhen/Mitten der Musikbibliothek) |
| Gemini-Vorschau (gemini-3.6-flash; 3-flash-preview/3.8/3.5 überlastet, 503) | 0:00–2:00 „fast“, 2:30–4:30 „nicht bereit“, Höhepunkt-Ausschnitt „nicht bereit“. Gemini kritisiert v. a. Stock-Musik, fehlende Foley/Atmo und TTS-Stimme (Kanal-Vorgaben) und widerspricht sich (einmal „zu viele Pops“, einmal „gar keine SFX“). Konkrete Fundstellen: Kapitelkarten-Sound 0:38/3:56 „zu trocken“, Pop bei ~4:15. Nicht als Absolutnote gewertet (doku-ohren); Laurin bitte bei Gelegenheit selbst reinhören. |
| Spracherkennung am fertigen Ton (Parakeet) | ✅ 94,1 % wörtlich (Abweichungen fast nur Zahlen/Namen); 5 vermeintlich fehlende Stellen per Einzel-ASR geprüft: vorhanden. ASR je Kapitel-Datei direkt nach dem Einsprechen: K0 „fragst du dich“ → „du“ verschluckt, K6 ebenso, K7 „perfekte Fahrt“/„Frühkommer“ undeutlich → umformuliert und neu eingesprochen (3 Dateien) |

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar ab | 0–5 s („Dein Termin ist um drei Uhr. Es ist zwanzig vor drei. Und du bist schon da.“ – Bild: Uhr 15:00/14:40 + Gebäude, Thumbnail-Motiv Uhr + Wartender) ✅ |
| Offene Frage | ~22 s „Stimmt etwas nicht mit mir?“ (Bild-Frage „viel zu früh!“ ab ~5 s) ✅ |
| Versprechen | ✅ „sieben Gründe … einer davon hat mit zwei Eimern zu tun“ |
| Hook-Länge | 37 s ✅ |

## Bild-Drehbuch
`python3 engine/bilddrehbuch.py …/bilddrehbuch.json --kanal denkmuster` → OK ✅ (222 Einstellungen, 16,8 Ereignisse/Min.). 12 Motion-Clips (phone, bars ×3, counter ×3, flip ×2, flow ×2, stack). Kontaktabzüge angesehen, behoben: Überlappungen (Vermutung/Netz, Experiment-Label/Hauptfigur, „Platz frei“, Diagramm im Gang, „etwas gewissenhafter“, „nicht groß“, Regenschirm/Stationen, Uhr-Schlange/Trennlinie, „5 Min.?“/Handy), Mond-Zeichnung neu.
**Engine-Fix:** Remotion lieferte gekachelte 3×3-Bilder in fast allen Motion-Clips (GPU-Standard, concurrency 2). `engine/motion/render.mjs` jetzt mit `chromiumOptions: {gl: "swangle"}`, concurrency 1 → alle 12 Clips neu gerendert und Bild für Bild geprüft.

## Faktencheck (separate Agenten)
- [x] Faktencheck vor dem Einsprechen: 2 MUSS umgesetzt (Begriff „Planungsfehlschluss“ stammt von Kahneman & Tversky 1979, nicht Buehler 1994; unbelegter Halbsatz zu Fournier 2019 gestrichen) + SOLL umgesetzt (Berufstätige statt junge Menschen, „Vermutung“-Kennzeichnungen, Begriff „bekannt gemacht“, Fournier als Erstautorin, Ellis & Jenkins: zwei Stichproben, Bok vorsichtiger, Maister „Harvard-Professor“).
- [x] Unabhängige Endkontrolle (Ton, Bildtexte, Beschreibung): **veröffentlichungsreif, 0 MUSS**; alle Zahlen/Bildtexte geprüft; 13 Quellen geprüft. SOLL umgesetzt: Heft-/Seitenangaben Bok, Wasserman, Fournier ergänzt.

## Recht / Lizenzen / YouTube
- [x] Keine echten Personenfotos, keine Logos/Marken (alles gezeichnet; Thumbnail: KI-Illustration einer fiktiven Person, Café ohne Namen)
- [x] Äußerungsrecht: über reale Forscher nur belegte Studienfakten
- [x] Sounds: assets/sfx + Laurins Goldsmith-Sounds; Kapitel-Sound nur klang
- [x] Musik: assets/music (eigene Tracks), keine neue Musik
- [x] Stimme: Higgsfield „Helena“ (ElevenLabs); KI-Hinweis in der Beschreibung
- [x] Quellen vollständig in der Beschreibung (13 Einträge); keine Zeichen < >
- [x] Kein Gesundheitsthema im engeren Sinn (Neurotizismus nur als Persönlichkeitsmerkmal, keine Diagnose)
- [x] Hinweis: Rosenbaums Eimer-Experiment kam in 005 (Aufschieben) schon als kurzer Clip vor – hier ausführlich als eigenes Kapitel, kein Themen-Doppel.
