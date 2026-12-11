"""ASR am fertigen Ton (video_final.mp4) gegen den Sprechtext aller Kapitel."""
import sys, re, difflib
sys.path.insert(0, "../../engine")
import wordtimes as W
norm = lambda w: re.sub(r"[^\wäöüß]", "", w.lower())
a = W.load("video_final.mp4"); rec = W.recognize(a)
A = [norm(w) for i in range(10) for w in open(f"vo/k{i}.txt").read().split()]
B = [norm(w["w"]) for w in rec]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
print(f"ASR-Übereinstimmung: {sm.ratio()*100:.1f} %")
for t, a1, a2, b1, b2 in sm.get_opcodes():
    if t != "equal": print(t, " ".join(A[a1:a2]), "->", " ".join(B[b1:b2]))
