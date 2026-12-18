# Nachbearbeitung nach kit.py-Render (wie 004–008): Musikbett unter Kapitelkarten, ein Höhepunkt (+sub_drop, kurzer Swell), Ende trimmen, Limiter.
import json, subprocess, re
CARD, GAP = 5.0, 0.7; T = [None, 1, 1, 1, 1, 1, 1, 1, 1, None]; plan = [1, 4, 3, 2, 3, 1, 2, 4, 2, 5]
t = 0; CT = []; VS = []
for i in range(10):
    d = json.load(open(f'vo/k{i}.json'))['dur']; lead = CARD if T[i] else (0.5 if i == 0 else 0.8)
    CT.append(t); VS.append(t + lead); t += lead + d + GAP
vend = VS[9] + json.load(open('vo/k9.json'))['dur']
# Höhepunkt: K5 „Das ist der Denkfehler.“ – die abgedeckte Karte aus dem Hook wird aufgedeckt
w = json.load(open('vo/k5.json'))['words']
i = next(j for j in range(len(w) - 3) if w[j]['w'].lower() == 'das' and w[j + 3]['w'].lower().startswith('denkfehler'))
HIT = round(VS[5] + w[i + 3]['s'], 2)
M = "/home/claude/denkmuster-pipeline/assets/music/dm_music_{}.mp3"
inp = ["-i", "video.mp4"]
f = ["[0:a]volume=0.4dB,volume='if(gt(t,%.2f),1+1.1*min((t-%.2f)/1.2,1),1)':eval=frame,volume='1+1.0*(min(max((t-%.1f)/0.4,0),1)*min(max((%.1f-t)/0.6,0),1))':eval=frame[a0]" % (vend + 0.2, vend + 0.2, HIT - 0.4, HIT + 2.6)]; lab = "[a0]"
inp += ["-i", "/home/claude/dm_sfx/gs_sub_drop.wav"]; ms = int((HIT + 0.65) * 1000); f.append(f"[1:a]aformat=channel_layouts=stereo,aresample=48000,volume=0.25,adelay={ms}|{ms}[hit]"); lab += "[hit]"
# Zug-Atmo (Goldsmith subway_train, CC0, 22 s mit Blenden; Gemini-Casting PREMIUM) unter der Pendler-Szene im Zug
ZUG = float(subprocess.check_output(["python3", "scenes.py", "--zug"], stderr=subprocess.DEVNULL).decode().split()[-1])
inp += ["-i", "/home/claude/dm_sfx/dm_zug.wav"]; ms = int(ZUG * 1000); f.append(f"[2:a]aformat=channel_layouts=stereo,aresample=48000,volume=0.14,adelay={ms}|{ms}[zug]"); lab += "[zug]"
n = 3
for k in range(1, 9):
    inp += ["-i", M.format(plan[k])]; ms = int((CT[k] - 0.2) * 1000); L = CARD + 0.8
    f.append(f"[{n}:a]atrim=20:{20+L:.2f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,aresample=48000,loudnorm=I=-30,afade=t=in:d=0.6,afade=t=out:st={L-1.0:.2f}:d=1.0,adelay={ms}|{ms}[c{k}]"); lab += f"[c{k}]"; n += 1
f.append(lab + f"amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.72:attack=2:release=50:level=false,aresample=192000,alimiter=limit=0.74:level=false,aresample=48000[o]")
end = round(vend + 2.2, 1)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inp + ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[o]", "-t", str(end), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "video_v2.mp4"], check=True); print("HIT", HIT, "end", end)
