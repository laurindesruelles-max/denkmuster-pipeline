# 008 – Liking Gap
Titel: „War ich komisch? Warum andere dich mehr mögen, als du denkst“ (vidIQ-Score 82; Alternativen „Warum du nach Gesprächen denkst, du warst komisch“ 79, „Die Sympathie-Lücke: Andere mögen dich mehr, als du glaubst“ 73) · Länge 11:59
Thumbnail: thumbnail.png = thumb_a.png („WAR ICH KOMISCH? / Sie mögen dich / mehr als du denkst.“, Motiv A: Frau mit Locken und orangem Schal auf dem Sofa, Handy, Gedankenblase mit Fragezeichen). Variante B (Café, sie lächelt, er zweifelt, Herz) erzählt das Thema schön, aber die Schrift liegt über der Frau → unruhiger.
Bau: `DM_SFX=/home/claude/dm_sfx python3 scenes.py` (dm_sfx = assets/sfx + gs_sub_drop/gs_slap/gs_paper aus goldsmith-pipeline/assets/sfx) → video.mp4, `python3 master.py` → video_v2.mp4, `sh endmaster.sh 90.74 2.2` → video_final.mp4 (EQ, De-Esser, Höhen −5 dB, Höhepunkt-Swell, Limiter 192/48 kHz).
`python3 scenes.py --drehbuch` → bilddrehbuch.json, Prüfung OK (196 Einstellungen, 16,3/Min.). `python3 asr_final.py` = ASR am fertigen Ton.
Higgsfield: 10 × Helena (keine Neueinsprachen) + 2 Thumbnail-Motive. vidIQ: 15 (3× Titel-Score).
