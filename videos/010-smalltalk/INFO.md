# 010 – Smalltalk
Titel: „Smalltalk nervt? Warum wir uns nicht tiefer trauen“ (vidIQ-Score 81; Alternativen „Der Denkfehler, der uns beim Smalltalk festhält“ 81, „Warum wir Smalltalk machen, obwohl wir tiefe Gespräche lieben“ 80)
YouTube: https://www.youtube.com/watch?v=0ifwoVVKGKY – eingeplant öffentlich So 20.12.2026, 17:00 (vidIQ postId 31d8076a-350a-4b7b-a77e-b3f46bcfd311)
Thumbnail: thumbnail.png = thumb_a.png („SMALLTALK? / Warum wir uns / nicht tiefer trauen.“, Motiv A: Hauptfigur in der Kaffeeküche, kleine Wetter-Sprechblase, riesige Gedankenwelt – passt zum ersten Bild des Hooks). Variante B (Nahaufnahme, Lippen zusammengepresst, Tür mit Licht) stärker im Gesicht, erzählt die Szene aber nicht.
Bau: `DM_SFX=/home/claude/dm_sfx python3 scenes.py` (dm_sfx = assets/sfx + gs_sub_drop/gs_slap/gs_paper aus goldsmith-pipeline/assets/sfx, dm_zug.wav = goldsmith subway_train 4× geloopt, 22 s, Fade 1,5/3 s) → video.mp4, `python3 master.py` → video_v2.mp4 (Musikbett unter Karten, Zug-Atmo, Höhepunkt „Das ist der Denkfehler“ 6:58), `sh endmaster.sh 417.98 2.9` → video_final.mp4 (−14,4 LUFS).
`python3 scenes.py --drehbuch` → bilddrehbuch.json, Prüfung OK (228 Einstellungen, 17,4/Min.). 14 Motion-Clips. `python3 asr_final.py` = ASR am fertigen Ton (95,7 %).
Higgsfield: 10 × Helena + 2 Thumbnail-Motive (Kontostand 52,8 → 16,15). vidIQ: 15 (3× Titel-Score).
Faktencheck: faktencheck.md (vor dem Einsprechen, 1 MUSS / 9 SOLLTE umgesetzt), faktencheck_final.md (Endkontrolle, 0 MUSS / 3 SOLLTE umgesetzt).
