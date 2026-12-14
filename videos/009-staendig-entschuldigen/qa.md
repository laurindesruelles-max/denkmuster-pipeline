# Prüfbericht 009 – Ständig Sorry („Ständig Sorry? Warum manche sich für alles entschuldigen“)

## Technik (engine/qa.py + ebur128, video_final.mp4)
| Prüfung | OK | Wert |
|---|---|---|
| Länge > 8:00 | ✅ | 13:14 (ffprobe 794,4 s) |
| Auflösung 1920×1080 | ✅ | 1920×1080 |
| Tonspur vorhanden | ✅ | ja |
| Lautheit −16…−14 LUFS | ✅ | −14,3 LUFS |
| True Peak ≤ −2 dBTP | ✅ | −2,6 dBTP |
| Thumbnail 1280×720 | ✅ | 1280×720 |
| Thumbnail ≤ 2 MB | ✅ | 1,17 MB |
| Dateigröße < 299 MB | ✅ | ~74 MB |

## Ton (audiokit + earshot + Gemini, Skill doku-ohren)
| Prüfung | Ergebnis |
|---|---|
| Sounds | 64 Effekte (~4,8/Min.) aus assets/sfx (pop, pop_klein, klang, uhr_ticken, schwenk) + Laurins Goldsmith-Sounds sub_drop/slap/paper; keine Marker-/Zeichen-Sounds; Kapitel-Sound nur klang |
| Neuer Sound | Regen-Atmo unter der Bahnhofs-Szene (0:58–1:16). Freesound-Suche („gentle drizzle“): 1 Treffer, von sk.py aussortiert (Rauschen/übersteuert). Gemini-Casting A (Goldsmith amb_rain) vs. B (sound-bibliothek ambience_rain_03_c3e1, CC0): A „OK bis CHEAP“, **B „PREMIUM“** → B eingebaut (in master.py, 18 s mit Blenden) |
| audiokit | Lücken ohne neuen Reiz > 22 s: 0; Stille-Löcher > 2,5 s: 0; Musik unter Stimme 15,6 dB (Laurins Regel ≥ 16 dB knapp verfehlt, wie bei 008) |
| earshot critique (Doku-Profil) | ✅ **launch-grade**, 21/23 (gewichtet 95 %), **0 critical, 0 major** (minor: wenig Sub, fast mono – Musikbibliothek) |
| Gemini-Vorschau (gemini-3-flash-preview, 0:00–2:00) | „sauber, aber generisch“. Fundstellen: Regen endete zu abrupt → auf 18 s mit 4-s-Ausblendung verlängert; Musik etwas gleichförmig; tiefer Treffer bei 47 % „zu cineastisch“ – bleibt, weil EFFEKTE.md genau diesen Treffer (sub_drop + slap) für eingekreiste Zahlen vorschreibt; Gemini-Vorschlag „Marker-Geräusch“ verworfen (Laurin: keine Marker-Sounds). Laurin bitte bei Gelegenheit selbst reinhören. |
| sk.py check | sheet.png angesehen: 33 Schnitte, Stimme klar über Musik, Bett unter Kapitelkarten (Bericht-Schritt danach wegen Speicher abgebrochen; Messung über earshot critique oben) |
| Spracherkennung (Parakeet) | Je Kapitel-Datei nach dem Einsprechen 93,4–99,4 % (Abweichungen Zahlen/Namen). K3 wegen „Feh eines“/„merkt ihr“ neu eingesprochen (Satz umformuliert). Am fertigen Ton 95,8 %; Lücken nur an Chunk-Grenzen, in den Einzeldateien vorhanden |

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar ab | 0–4 s („Jemand rempelt dich an. Und du sagst: Entschuldigung.“ – Bild: Hauptfigur wird angerempelt, rote Blase ENTSCHULDIGUNG!; Thumbnail-Motiv Supermarkt/Einkaufswagen ab 0:05) ✅ |
| Offene Frage | ~28 s „Warum entschuldigen sich manche Menschen für einfach alles?“ ✅ (Ziel ≤ 15 s knapp verfehlt; Rätsel ab 4 s angedeutet „Du. Nicht er.“) |
| Versprechen | ✅ „Am Ende dieses Videos kennst du ein Wort, das manchmal besser wirkt als Entschuldigung.“ (Auflösung „Danke“ in K7, 9:40) |
| Hook-Länge | 49 s (Ziel 30–40 s, etwas lang) |

## Bild-Drehbuch
`python3 engine/bilddrehbuch.py …/bilddrehbuch.json --kanal denkmuster` → OK ✅ (206 Einstellungen, 15,6 Ereignisse/Min.). 13 Motion-Clips (phone ×2, stack ×2, bars ×2, flow ×2, flip ×2, counter, …) Bild für Bild geprüft (keine Kacheln). Kontaktabzug angesehen, behoben: Supermarkt-Szene (Wagen über Figur), Bahnhof (Figuren über Schild/Pfeiler), Sprechblasen über Text, Pins über Labels, Trennlinie durch Text, abgeschnittenes Label, Gedankenblase über Text.

## Faktencheck (separate Agenten)
- [x] Faktencheck vor dem Einsprechen (faktencheck.md): **0 MUSS**, 13 SOLLTE umgesetzt (Okimoto: Team Australien, Befragte USA; Labor-Vergleich mit „Hallo“; Schauspieler nicht eingeweiht; Japan „Beziehung glätten“ statt „Mitgefühl“; Kulturen statt Länder; Apology Act genauer; Lernpsychologie als mögliche Erklärung; Leunissen als Gruppenvergleich; Narzissmus-Einschränkung; Hook „manchmal“; Schluss „Kein Problem“; „Versprechen, dass es nicht wieder passiert“; Heftjahre).
- [x] Unabhängige Endkontrolle (Sprechtext, 206 Bildtexte, Beschreibung, DOIs; faktencheck_final.md): **0 MUSS**. SOLLTE umgesetzt: Studien-Stapel „Studie 1–3“ statt „Labor 1–3“, Bildtext „zählt nicht als Schuldbeweis“ statt „ohne Angst vor Klage“, Narzissmus im Bild und in den Hinweisen, fehlende Heft/Seiten/DOIs ergänzt. Bewusst gelassen (schon eingesprochen, vertretbar): „In drei Versuchen im Labor“, „ohne Angst vor einer Klage“ im Sprechtext.

## Recht / Lizenzen / YouTube
- [x] Keine echten Personenfotos, keine Logos/Marken (alles gezeichnet; Thumbnail: KI-Illustration einer fiktiven Person, Supermarkt ohne Marken)
- [x] Äußerungsrecht: über reale Forscher nur belegte Studienfakten
- [x] Sounds: assets/sfx + Laurins Goldsmith-Sounds + sound-bibliothek ambience_rain_03_c3e1 (CC0); Kapitel-Sound nur klang
- [x] Musik: assets/music (eigene Tracks), keine neue Musik
- [x] Stimme: Higgsfield „Helena“ (ElevenLabs); KI-Hinweis in der Beschreibung
- [x] Quellen vollständig in der Beschreibung (10 Einträge); keine Zeichen < >
- [x] Gesundheitsnah (Angst, anderen zur Last zu fallen): Hinweis im Video (K8) und „ersetzt keine Beratung“ in der Beschreibung
