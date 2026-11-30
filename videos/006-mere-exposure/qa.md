# Prüfbericht 006 – Mere-Exposure („Warum dir ein Lied erst beim dritten Hören gefällt“)

## Technik (engine/qa.py + ebur128, video_final.mp4)
| Prüfung | OK | Wert |
|---|---|---|
| Länge > 8:00 | ✅ | 13:16 |
| Auflösung 1920×1080 | ✅ | 1920×1080 |
| Tonspur vorhanden | ✅ | ja |
| Lautheit −16…−14 LUFS | ✅ | −14,7 LUFS |
| True Peak ≤ −2 dBTP | ✅ | −3,2 dBTP |
| Thumbnail 1280×720 | ✅ | 1280×720 |
| Thumbnail ≤ 2 MB | ✅ | 1,19 MB |

## Ton (audiokit + earshot + Gemini, Skill doku-ohren)
| Prüfung | Ergebnis |
|---|---|
| Sounds | 79 Effekte (~6,0/Min.), nur abgenommene assets/sfx + Laurins Goldsmith-Sounds sub_drop/slap/paper; keine Marker-/Zeichen-Sounds; **keine neuen Sounds** → kein Casting/Freesound nötig |
| audiokit | Musik ohne Bewegung > 75 s: keine; 22 Musikabschnitte, längster 51 s |
| earshot critique (Doku-Profil) | ✅ „close“, 19/23 (gewichtet 90 %), **0 critical, 0 major** (Rest minor: Sub-Bass, Mitten/Höhen, Stereo-Breite der Musikbibliothek) |
| Nachbearbeitung (master.py) | Musikbett unter allen Kapitelkarten, Höhepunkt 2:58 (K2 „In sechzig Prozent der Fälle“, +sub_drop, kurzer Swell), Ende getrimmt; danach EQ (Bass +3 dB/80 Hz, −1,5 dB/2,2 kHz, Höhen −3 dB), Gain +1,9 dB, Limiter (192 kHz + 48 kHz) |
| Gemini-Vorschau (gemini-3-flash-preview, 0:00–2:00 und 2:30–4:30) | beide „launch-ready“: Stimme klar, Musik gut unter der Stimme, Effekte dezent |
| Spracherkennung am fertigen Ton (Parakeet) | ✅ 94,6 % wörtlich (Abweichungen fast nur Zahlen/Namen); zwei vermeintlich fehlende Stellen („Ein Beispiel aus ihrer Studie“, „Dann zeigten sie“) per Einzel-ASR geprüft: vorhanden. Zusätzlich ASR je Kapitel-Datei direkt nach dem Einsprechen (92–99 %, nur Zahlen/Namen) |

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar ab | 0–5 s („Ein neues Lied läuft im Radio“, Bild: Radio + Noten, Thumbnail-Motiv Musik) ✅ |
| Offene Frage | ~11 s „Hat sich das Lied verändert?“ ✅ |
| Versprechen | ✅ „sieben Stationen“ + „Test mit deinem eigenen Gesicht“ |
| Hook-Länge | 45 s (etwas über 30–40 s) |

## Bild-Drehbuch
`python3 engine/bilddrehbuch.py …/bilddrehbuch.json --kanal denkmuster` → OK ✅ (223 Einstellungen, 16,8 Ereignisse/Min.). 13 Motion-Clips (flow ×4, flip ×2, bars ×3, grid, phone ×2, stack). Kontaktabzüge angesehen; behoben: Durchstreichen an falscher Stelle, Uni-Name über „33 Paare“, Hörsaal-Reihen, Kopf unten abgeschnitten, Kommentarfeld-Text zu breit, Gebäude oben abgeschnitten, Beschriftungen überlappend. Grid-Baustein um `hotN` erweitert (21 von 33 rot statt „jede n-te“).

## Faktencheck (separate Agenten)
- [x] Recherche-Agent: 15 Primärquellen geprüft (Namenskorrektur Montoya, Westgate „41 % der möglichen Fälle“ statt „41 % der Freunde“).
- [x] Faktencheck vor dem Einsprechen: 1 MUSS (Zajonc-Wörter: „lokanta“ ist echtes Türkisch → „die meisten sind Fantasiewörter“, Beispielwörter Afworbu/Zabulon statt nicht belegtem „iktitaf“) + 7 SOLL umgesetzt (Mita Exp. 2, Szpunar „tendenziell“, Montoya „vor allem bei Bildern“, Zajonc-Erklärung „stammt von Zajonc selbst“, Hasher „Philadelphia und Umgebung“/„zwanzig Aussagen“, Moreland ohne unbelegte 130, Wardle Kontrollgruppe).
- [x] Unabhängige Endkontrolle: **veröffentlichungsreif, 0 MUSS**; alle 14 Quellenangaben geprüft. SOLL in Beschreibung übernommen (Westgate West, Erhebung 1946–47); übrige SOLL (Formulierungsnuancen) bewusst nicht neu eingesprochen.

## Recht / Lizenzen / YouTube
- [x] Keine echten Personenfotos, keine Logos/Marken (alles gezeichnet; Thumbnail: KI-Illustration einer fiktiven Person, Kopfhörer ohne Marke)
- [x] Äußerungsrecht: über reale Forscher nur belegte Studienfakten
- [x] Sounds: assets/sfx + Laurins Goldsmith-Sounds; Kapitel-Sound nur klang
- [x] Musik: assets/music (eigene Tracks), keine neue Musik
- [x] Stimme: Higgsfield „Helena“ (ElevenLabs); KI-Hinweis in der Beschreibung
- [x] Quellen vollständig in der Beschreibung (14 Einträge); keine Zeichen < >
- [x] Kein Gesundheitsthema im engeren Sinn
