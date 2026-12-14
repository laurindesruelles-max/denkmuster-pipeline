"""Gemini hört zu (Skill doku-ohren): direkter generateContent-Aufruf, Audio als MP3 inline, Rückfall auf weitere Flash-Modelle.
GEMINI_API_KEY nur zur Laufzeit setzen. Aufruf: GEMINI_API_KEY=… python3 engine/gemini_hoeren.py datei.wav "Frage"  (bei 503 nach 60 s erneut)"""
import os, sys, json, base64, subprocess, urllib.request
f, prompt = sys.argv[1], sys.argv[2]
mp3 = "/tmp/gem_in.mp3"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-ac", "1", "-b:a", "48k", mp3], check=True)
data = base64.b64encode(open(mp3, "rb").read()).decode()
for model in ["gemini-3-flash-preview", "gemini-3.6-flash", "gemini-3.8-flash", "gemini-3.5-flash"]:
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": data}}, {"text": prompt}]}]}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={os.environ['GEMINI_API_KEY']}",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=240))
        print(f"[{model}]"); print(r["candidates"][0]["content"]["parts"][0]["text"]); break
    except Exception as e:
        print(model, "FEHLER", str(e)[:200], file=sys.stderr)
