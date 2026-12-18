"""ASR-Abgleich je Kapitel-Datei (LESSONS 005: TTS kann Wörter verschlucken)."""
import json, re, difflib, sys
norm = lambda w: re.sub(r"[^\wäöüß]", "", w.lower())
for i in map(int, sys.argv[1:]):
    A = [norm(w) for w in open(f"vo/k{i}.txt").read().split()]; d = json.load(open(f"vo/k{i}.json"))
    B = [norm(w) for w in d["recognized"].split()]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    miss = [" ".join(A[a:b]) + " -> " + " ".join(B[c:e]) for t, a, b, c, e in sm.get_opcodes() if t != "equal"]
    print(f"K{i}: {sm.ratio()*100:.1f} %  ({d['dur']:.1f} s)  ", "; ".join(miss)[:600])
