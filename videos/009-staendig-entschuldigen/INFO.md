# 009 – Ständig Sorry
Titel: „Ständig Sorry? Warum manche sich für alles entschuldigen“ (vidIQ-Score 84; Alternativen „Die Psychologie von Menschen, die sich ständig entschuldigen“ 77, „Warum entschuldigst du dich ständig? Das steckt dahinter“ 76)
Thumbnail: thumbnail.png = thumb_a.png („STÄNDIG SORRY? / Das steckt / wirklich dahinter.“, Motiv A: Frau mit blauen Locken und orangem Schal im Supermarkt, Einkaufswagen stößt an ihre Ferse, leere Sprechblasen – passt zum ersten Bild des Hooks). Variante B (Nahaufnahme, gefaltete Hände, Sprechblasen-Wirbel) stärker im Gesicht, erzählt aber die Szene nicht.
Bau: `DM_SFX=/home/claude/dm_sfx python3 scenes.py` (dm_sfx = assets/sfx + gs_sub_drop/gs_slap aus goldsmith-pipeline/assets/sfx, gs_paper = goldsmith paper.wav, dm_regen_b.wav = sound-bibliothek ambience_rain_03_c3e1 mit Blenden) → video.mp4, `python3 master.py` → video_v2.mp4 (Musikbett unter Karten, Regen-Atmo, Höhepunkt 47 %), `sh endmaster.sh HIT GAIN` → video_final.mp4.
`python3 scenes.py --drehbuch` → bilddrehbuch.json, Prüfung OK (206 Einstellungen, 15,6/Min.). 13 Motion-Clips. `python3 asr_final.py` = ASR am fertigen Ton.
Higgsfield: 11 × Helena (10 + 1 Neueinsprache K3) + 2 Thumbnail-Motive. vidIQ: 15 (3× Titel-Score).
Faktencheck: faktencheck.md (vor dem Einsprechen, 0 MUSS / 13 SOLLTE umgesetzt), faktencheck_final.md (Endkontrolle, 0 MUSS / 4 SOLLTE umgesetzt).
