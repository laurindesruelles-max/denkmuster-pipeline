"""Denkmuster 008 – War ich komisch? Warum andere dich mehr mögen, als du denkst (Liking Gap).
Szenen mit engine/kit.py + engine/bausteine.py (ein Satz = ein Bild, Wortzeiten aus vo/k*.json).
Jede Einstellung wird mit S(...) gesetzt – daraus entsteht bilddrehbuch.json (python3 scenes.py --drehbuch).
Sounds: assets/sfx + Laurins Goldsmith-Sounds sub_drop/slap/paper als gs_*.wav (DM_SFX=/home/claude/dm_sfx, siehe INFO.md)."""
import os, sys, math, json
import cairo
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_, "..", "..", "engine"))
from kit import *
from bausteine import *

TITLES = [None, "Fünf Minuten im Labor", "Kurz, lang und schüchtern", "Die Mitbewohner", "Die Signale, die du verpasst",
          "Das peinliche T-Shirt", "Der Zug nach Chicago", "Wann endet ein Gespräch?", "Was du tun kannst", None]
v = Video(__file__, titles=TITLES, music_plan=[1, 3, 2, 4, 1, 3, 2, 4, 2, 5], hook_music_from=7.0)
b = v.b
A = v.at
SHOTS = []
# Farbregel (EFFEKTE.md): Schwarz auf Weiß, Blau/Orange nur an der Hauptfigur, Rot = Betonung
_check, _bell, _bulb, _heart = check, bell, bulb, heart
def heart(b_, t, x, y, s=1.0, col=RED): _heart(b_, t, x, y, s * 2.5, col)
def check(b_, t, x, y, s=1.0, col=INK): _check(b_, t, x, y, s, col)
def bell(b_, t, x, y, col=INK): _bell(b_, t, x, y, col)
def bulb(b_, t, x, y, col=INK): _bulb(b_, t, x, y, col)

def S(k, phrase, anim, zeigt, inhalt=("geschehen",), gen="schema", neu="", num="", nth=0):
    t = A(k, phrase, nth)
    SHOTS.append(dict(t=t, k=k, animation=anim, zeigt=zeigt, inhalt=list(inhalt), genauigkeit=gen, neugier=neu, num=num))
    return t

def pan(k, p, t, z=1.0, dx=0, dy=0, sound=False):
    x, y = v.P(k, p); v.go(t - 0.4, x + dx, y + dy, z, d=0.6, sound=sound); return x, y

def fig(t, x, y, s=1.0, **kw): return v.fig(t, x, y, s, **kw)
def hero(t, x, y, s=1.0, face="neutral", pose="stand"): return fig(t, x, y, s, hero=True, face=face, pose=pose)

# ---------- Sound-Plan (EFFEKTE.md, Version 2) ----------
def treffer(t, v_=0.5):
    """Zahl wird eingekreist: tiefer trockener Treffer (sub_drop + leiser slap), kein aha_funkeln."""
    b.snd("gs_sub_drop.wav", t, v_); b.snd("gs_slap.wav", t, v_ * 0.35)

def zahl2(t, x, y, s, size=200, col=RED):
    zahl(b, t, x, y, s, size, col, kreis=True, sound=False); treffer(t + 0.6)
    return t + 1.0

def streich(t, x, y, s, size=90, t_strike=None):
    """Mythos durchstreichen mit trockenem Papier-Wisch."""
    b.txt(t, max(0.4, 0.04 * len(s)), s, x, y, size, INK)
    ts = t_strike if t_strike is not None else t + 1.0
    L = len(s) * size * 0.25
    b.s(ts, 0.3, line(x - L, y - size * 0.2, x + L, y - size * 0.35, n=10), RED, 11)
    b.snd("gs_paper.wav", ts, 0.35)
    return ts + 0.3

def deckkarte(t, x, y, txt="???", w=640, h=220):
    """Neugier-Lücke: abgedeckte Karte (schraffiert), Auflösung später."""
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), INK, 7)
    for i in range(int(w / 46)):
        b.s(t + 0.3 + i * 0.02, 0.05, line(x - w / 2 + 20 + i * 44, y + h / 2 - 15, x - w / 2 + 60 + i * 44, y - h / 2 + 15, n=3), GREY, 5)
    b.txt(t + 0.6, 0.3, txt, x, y + 30, 100, RED)

def figuren(t, x, y, n, cols=12, dx=50, dy=95, n_rot=0, t_rot=None):
    """n Mini-Strichmännchen im Raster, die ersten n_rot werden rot."""
    rows = math.ceil(n / cols); x0 = x - (cols - 1) * dx / 2; y0 = y - (rows - 1) * dy / 2
    tr = t_rot if t_rot is not None else t + 1.6
    def fn(ctx, tt, t=t, n=n, n_rot=n_rot, tr=tr, x0=x0, y0=y0, cols=cols, dx=dx, dy=dy):
        if tt < t: return
        shown = int(n * ease_out(prog(tt, t, t + 1.2))); nr = int(n_rot * ease_out(prog(tt, tr, tr + 1.0)))
        ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(shown):
            cx = x0 + (i % cols) * dx; cy = y0 + (i // cols) * dy
            ctx.set_source_rgba(*(RED if i < nr else INK))
            ctx.new_path(); ctx.arc(cx, cy - 26, 9, 0, 6.3); ctx.stroke()
            ctx.move_to(cx, cy - 17); ctx.line_to(cx, cy + 8); ctx.move_to(cx - 12, cy - 6); ctx.line_to(cx + 12, cy - 6)
            ctx.move_to(cx, cy + 8); ctx.line_to(cx - 9, cy + 26); ctx.move_to(cx, cy + 8); ctx.line_to(cx + 9, cy + 26); ctx.stroke()
    b.dyn.append(fn)

# ---------- 2D-Motion-Graphics (engine/motion_dm.py) ----------
import motion_dm as MO
import numpy as np
MCLIPS = []
MANIM = {"flow": "Gedankenwolken-Ablauf (`motion` flow)", "flip": "Mythos dreht sich um (`motion` flip)", "counter": "Zahl rot eingekreist (`motion` counter)",
         "grid": "Strichmännchen-Raster (`motion` grid)", "bars": "Schraffur-Balken (`motion` bars)", "stack": "Studien-Stapel (`motion` stack)", "phone": "Gezeichnetes Handy (`motion` phone)"}
SNDMAP = {"pop": ("pop_klein.wav", 0.8), "pop_klein": ("pop_klein.wav", 1.0)}
def motion(k, phrase, comp, props, ln, zeigt, inhalt=("erklaerung",), gen="schema", neu="", num="", sound=True, nth=0):
    """Motion-Clip als Vollbild über dem Board (weiche Blende 0,25 s); das Board läuft darunter weiter."""
    t = S(k, phrase, MANIM[comp], zeigt, inhalt, gen, neu, num, nth)
    key = MO.clip(comp, props, len=ln); MCLIPS.append((t, key, ln))
    if sound:
        for tt, n, g, d in MO.sounds(key, t):
            f, m = SNDMAP.get(n, (n + ".wav", 1.0)); b.snd(f, tt, g * m)
    return t

def _motion_overlay(ctx, t):
    for t0, key, ln in MCLIPS:
        if t0 <= t < t0 + ln:
            a = min(1.0, (t - t0) / 0.25, (t0 + ln - t) / 0.25)
            fr = np.array(MO.frame(key, t - t0))
            bgra = np.ascontiguousarray(fr[:, :, [2, 1, 0, 3]])
            surf = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, 1920, 1080)
            ctx.save(); ctx.identity_matrix(); ctx.set_source_surface(surf, 0, 0); ctx.paint_with_alpha(max(0.0, a)); ctx.restore()
b.overlay.append(_motion_overlay)

# ---------- Zeichnungen dieses Videos ----------
def sofa(t, x, y, s=1.0):
    """Sofa von vorn (Unterkante y), mit Armlehnen."""
    b.many(t, 0.6, [poly((x - 300 * s, y), (x - 300 * s, y - 230 * s), (x - 240 * s, y - 260 * s), (x + 240 * s, y - 260 * s), (x + 300 * s, y - 230 * s), (x + 300 * s, y), n=6),
                    line(x - 300 * s, y - 110 * s, x + 300 * s, y - 110 * s, n=10), rect(x - 360 * s, y - 170 * s, 60 * s, 170 * s), rect(x + 300 * s, y - 170 * s, 60 * s, 170 * s)], INK, 8)

def sitzende(t, x, y, s=1.0, hero_=True, face="worried"):
    """Figur sitzt (Füße auf y)."""
    return fig(t, x, y, s, hero=hero_, face=face, pose="sit")

def gedanke(t, x, y, w, h, txt=None, size=56, col=INK, hx=None, hy=None):
    """Gedankenblase mit kleinen Kreisen zum Kopf (hx, hy)."""
    b.s(t, 0.5, circle(x, y, w / 2, ry=h / 2, n=48), col, 7)
    if hx is not None:
        for i, r in enumerate((26, 18, 11)):
            f = 0.35 + i * 0.22
            b.s(t + 0.2 + i * 0.08, 0.1, circle(x + (hx - x) * f, y + h / 2 * 0.9 + (hy - y - h / 2) * f, r, n=12), col, 6)
    if txt: b.txt(t + 0.4, max(0.35, 0.04 * len(txt)), txt, x, y + size * 0.3, size, col)

def tisch(t, x, y, w=520):
    b.many(t, 0.5, [line(x - w / 2, y - 160, x + w / 2, y - 160, n=10), line(x - w / 2 + 40, y - 160, x - w / 2 + 40, y, n=4), line(x + w / 2 - 40, y - 160, x + w / 2 - 40, y, n=4)], INK, 8)

def blatt(t, x, y, w=300, h=400, n=6, col=INK):
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), col, 7)
    for i in range(n):
        b.s(t + 0.3 + i * 0.06, 0.08, line(x - w * 0.38, y - h * 0.32 + i * h * 0.12, x + w * 0.3 * (0.6 if i == n - 1 else 1), y - h * 0.32 + i * h * 0.12, n=5), GREY, 5)

def skala7(t, x, y, w, vals, size=56):
    """Skala 1–7 mit Markern: vals = [(t, wert, farbe, label)]."""
    b.s(t, 0.4, line(x - w / 2, y, x + w / 2, y, n=20), INK, 8)
    for k in range(7):
        px = x - w / 2 + w * k / 6
        b.s(t + 0.4 + k * 0.03, 0.05, line(px, y - 18, px, y + 18, n=2), INK, 5)
        b.txt(t + 0.45 + k * 0.03, 0.15, str(k + 1), px, y + 75, 46, GREY)
    for i_, (tk, val, col, lb) in enumerate(vals):
        def fn(ctx, tt, tk=tk, val=val, col=col, lb=lb, dy=(85 if i_ == 0 else 190)):
            if tt < tk: return
            vv = 1 + (val - 1) * ease_out(prog(tt, tk, tk + 0.9)); px = x - w / 2 + w * (vv - 1) / 6
            ctx.set_source_rgba(*col); ctx.move_to(px, y - 22); ctx.line_to(px - 22, y - 62); ctx.line_to(px + 22, y - 62); ctx.close_path(); ctx.fill()
            if dy > 100: ctx.set_line_width(4); ctx.move_to(px, y - 66); ctx.line_to(px, y - dy + 30); ctx.stroke()
            dtext(ctx, lb, px, y - dy, size, col)
        b.dyn.append(fn)

def haus(t, x, y, w=520, h=560, tuer=True, rows=3):
    """Gebäude mit Fensterraster und Eingangstür (Unterkante y)."""
    b.s(t, 0.6, rect(x - w / 2, y - h, w, h), INK, 8)
    for r in range(rows):
        for c in range(3):
            b.s(t + 0.4 + (r * 3 + c) * 0.03, 0.08, rect(x - w / 2 + 50 + c * (w - 100) / 3 + 10, y - h + 50 + r * 120, (w - 100) / 3 - 30, 80), GREY, 5)
    if tuer: b.many(t + 0.7, 0.3, [rect(x - 60, y - 150, 120, 150), circle(x + 35, y - 75, 7, n=10)], INK, 7)

def kalender(t, x, y, w=420, h=360, txt=None):
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), INK, 7); b.s(t + 0.3, 0.2, line(x - w / 2, y - h / 2 + 70, x + w / 2, y - h / 2 + 70, n=8), INK, 7)
    for i in range(4): b.s(t + 0.4 + i * 0.03, 0.1, line(x - w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, x + w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, n=6), GREY, 4)
    for i in range(6): b.s(t + 0.5 + i * 0.03, 0.1, line(x - w / 2 + (i + 1) * w / 7, y - h / 2 + 70, x - w / 2 + (i + 1) * w / 7, y + h / 2, n=6), GREY, 4)
    if txt: b.txt(t + 0.6, 0.3, txt, x, y - h / 2 + 52, 46, RED)

def kamera(t, x, y, s=1.0):
    """Videokamera auf Stativ mit rotem Aufnahme-Punkt."""
    b.many(t, 0.5, [rect(x - 120 * s, y - 80 * s, 200 * s, 130 * s), poly((x + 80 * s, y - 40 * s), (x + 160 * s, y - 80 * s), (x + 160 * s, y + 50 * s), (x + 80 * s, y + 10 * s), closed=True, n=3),
                    line(x - 20 * s, y + 50 * s, x - 90 * s, y + 260 * s, n=5), line(x - 20 * s, y + 50 * s, x + 50 * s, y + 260 * s, n=5), line(x - 20 * s, y + 50 * s, x - 20 * s, y + 260 * s, n=5)], INK, 7)
    b.s(t + 0.5, 0.15, circle(x - 80 * s, y - 50 * s, 12 * s, n=10), RED, 8)

def tshirt(t, x, y, s=1.0, col=INK, gesicht=True):
    """T-Shirt von vorn, mit gezeichnetem Gesicht (fiktiv, kein echter Mensch)."""
    b.s(t, 0.6, poly((x - 90 * s, y - 200 * s), (x - 230 * s, y - 140 * s), (x - 190 * s, y - 60 * s), (x - 140 * s, y - 85 * s), (x - 140 * s, y + 200 * s),
                     (x + 140 * s, y + 200 * s), (x + 140 * s, y - 85 * s), (x + 190 * s, y - 60 * s), (x + 230 * s, y - 140 * s), (x + 90 * s, y - 200 * s),
                     (x + 50 * s, y - 165 * s), (x - 50 * s, y - 165 * s), closed=True, n=4), col, 8)
    if gesicht:
        b.many(t + 0.5, 0.4, [circle(x, y + 10 * s, 70 * s, n=30), circle(x - 25 * s, y - 5 * s, 7 * s, n=8), circle(x + 25 * s, y - 5 * s, 7 * s, n=8),
                              arc(x, y + 25 * s, 30 * s, 0.3, 2.8, n=12), bez((x - 75 * s, y - 20 * s), (x - 60 * s, y - 90 * s), (x + 60 * s, y - 90 * s), (x + 75 * s, y - 20 * s))], RED, 6)

def scheinwerfer(t, x, y, tx, ty, w=260, col=GREY):
    """Scheinwerfer oben (x, y) wirft Lichtkegel auf (tx, ty)."""
    b.many(t, 0.4, [rect(x - 50, y - 40, 100, 80), line(x - 50, y - 40, x - 90, y - 90, n=3)], INK, 7)
    b.many(t + 0.3, 0.4, [line(x - 40, y + 40, tx - w / 2, ty, n=10), line(x + 40, y + 40, tx + w / 2, ty, n=10), circle(tx, ty, w / 2, ry=40, n=30)], col, 5)

def buehne(t, x, y, w=1100):
    b.many(t, 0.5, [line(x - w / 2, y, x + w / 2, y, n=16), line(x - w / 2, y + 60, x + w / 2, y + 60, n=16), line(x - w / 2, y, x - w / 2, y + 60, n=2), line(x + w / 2, y, x + w / 2, y + 60, n=2)], INK, 8)

def zug(t, x, y, s=1.0, n_fen=5):
    """Pendlerzug von der Seite (Unterkante y)."""
    w = 1300 * s
    b.many(t, 0.7, [poly((x - w / 2, y), (x - w / 2, y - 300 * s), (x + w / 2 - 80 * s, y - 300 * s), (x + w / 2, y - 220 * s), (x + w / 2, y), closed=True, n=6)] +
           [circle(x - w / 2 + 160 * s + i * 320 * s, y + 10 * s, 45 * s, n=18) for i in range(4)], INK, 8)
    for i in range(n_fen):
        b.s(t + 0.5 + i * 0.05, 0.12, rect(x - w / 2 + 60 * s + i * 230 * s, y - 250 * s, 160 * s, 110 * s), GREY, 5)

def gleis(t, x, y, w=1700):
    b.many(t, 0.5, [line(x - w / 2, y + 60, x + w / 2, y + 60, n=16)] + [line(x - w / 2 + i * 85, y + 45, x - w / 2 + i * 85 + 30, y + 80, n=2) for i in range(int(w / 85))], GREY, 5)

def umschlag(t, x, y, s=1.0, txt=None, col=INK):
    b.many(t, 0.4, [rect(x - 150 * s, y - 95 * s, 300 * s, 190 * s), poly((x - 150 * s, y - 95 * s), (x, y + 15 * s), (x + 150 * s, y - 95 * s), n=4)], col, 7)
    if txt: b.txt(t + 0.4, 0.3, txt, x, y + 170 * s, int(52 * s), RED)

def pult(t, x, y, s=1.0):
    """Rednerpult mit Mikrofon (Unterkante y)."""
    b.many(t, 0.5, [poly((x - 120 * s, y), (x - 90 * s, y - 280 * s), (x + 90 * s, y - 280 * s), (x + 120 * s, y), closed=True, n=4),
                    line(x - 150 * s, y - 280 * s, x + 150 * s, y - 300 * s, n=4), line(x + 40 * s, y - 290 * s, x + 80 * s, y - 380 * s, n=3)], INK, 8)
    b.s(t + 0.4, 0.15, circle(x + 85 * s, y - 395 * s, 18 * s, n=10), INK, 7)

def sprechblasen(t, x, y, n=3, dx=160, col=GREY):
    for i in range(n):
        b.s(t + i * 0.15, 0.25, circle(x + i * dx, y - (i % 2) * 40, 60, ry=40, n=20), col, 5)

def herz_klein(t, x, y, s=0.6): heart(b, t, x, y, s)

def stoppuhr(t, x, y, r=110, txt=None):
    b.many(t, 0.5, [circle(x, y, r, n=40), rect(x - 25, y - r - 40, 50, 30), line(x, y, x, y - r * 0.7, n=3)], INK, 8)
    if txt: b.txt(t + 0.5, 0.3, txt, x, y + r + 80, 64, RED)

def frage_rot(t, x, y, size=220):
    b.txt(t, 0.4, "?", x, y + size * 0.3, size, RED)

def hookbild(t, X, Y, txt, face="worried", txt_col=INK, s=0.75):
    """Rückkehr zum Hook: Hauptfigur auf dem Sofa, Gedankenblase mit verändertem Text."""
    sofa(t, X - 450, Y + 420, s); sitzende(t + 0.3, X - 470, Y + 380, s, True, face)
    gedanke(t + 0.6, X + 250, Y - 150, 820, 300, txt, 64, txt_col, X - 450, Y + 120)

# ===================== K0 Hook =====================
X, Y = v.P(0, 0)
t = S(0, "Ein Gespräch", "Hauptfigur (blaue Locke, oranger Schal)", "Zwei Figuren am Tisch, Sprechblasen; rechts die Hauptfigur mit blauer Locke und orangem Schal", ("geschehen",), "exakt")
tisch(t, X - 100, Y + 420, 600); fig(t + 0.1, X - 500, Y + 420, 0.9, face="happy"); hero(t + 0.2, X + 300, Y + 420, 0.9, face="happy")
sprechblasen(t + 0.5, X - 380, Y - 140, 3, 160)
t = S(0, "War ich komisch", "Blick in den Kopf", "Über der Hauptfigur eine rote Gedankenblase: WAR ICH KOMISCH?", ("gefuehl",), "exakt", "frage:komisch")
gedanke(t - 0.1, X + 450, Y - 250, 700, 220, "War ich komisch?", 76, RED, X + 320, Y + 90)
t = S(0, "Du sitzt abends", "Pose wechselt", "Kamera fährt: die Hauptfigur sitzt abends allein auf dem Sofa, Mond im Fenster", ("geschehen", "zeit"), "exakt")
X, Y = pan(0, 1, t)
sofa(t, X - 200, Y + 430, 1.0); sitzende(t + 0.3, X - 230, Y + 380, 1.0, True, "neutral")
b.s(t + 0.5, 0.4, rect(X + 380, Y - 420, 360, 300), INK, 7); b.many(t + 0.8, 0.4, [arc(X + 560, Y - 270, 55, math.pi / 2, 3 * math.pi / 2, n=20), bez((X + 560, Y - 325), (X + 530, Y - 300), (X + 530, Y - 240), (X + 560, Y - 215))], INK, 6)
t = S(0, "Heute hast du", "Blick in den Kopf", "Erinnerungsblase: die neue Kollegin, beide lächeln", ("geschehen",), "schema")
gedanke(t, X - 500, Y - 250, 560, 330, None, 56, INK, X - 230, Y + 50)
fig(t + 0.4, X - 620, Y - 150, 0.45, face="happy"); fig(t + 0.5, X - 380, Y - 150, 0.45, face="happy", hero=True)
label(b, t + 0.6, "neue Kollegin", X - 620, Y - 350, 40, GREY)
t = S(0, "Eigentlich war es", "Live-Strich", "Neben der Erinnerung ein kleiner Haken: NETT", ("gefuehl",), "schema")
check(b, t, X - 150, Y - 330, 0.7, INK); label(b, t + 0.2, "nett", X - 150, Y - 200, 60, INK)
t = S(0, "Aber jetzt spielst", "Gedankenschleife", "Pfeile kreisen um den Kopf der Hauptfigur – das Gespräch läuft noch mal ab", ("gefuehl",), "schema")
schleife(b, t, t + 9.0, X - 230, Y + 80, 190, RED)
t = S(0, "Warum habe ich", "Schlüsselwort erscheint", "Rechts erscheinen nacheinander die Grübel-Fragen: DER WITZ?", ("gefuehl",), "schema")
label(b, t, "der Witz?", X + 500, Y + 20, 70, RED)
t = S(0, "Habe ich zu viel", "Schlüsselwort erscheint", "Darunter erscheint rot die zweite Grübel-Frage: ZU VIEL GEREDET?", ("gefuehl",), "schema")
label(b, t, "zu viel geredet?", X + 500, Y + 130, 70, RED)
t = S(0, "Sie fand mich", "Schlüsselwort erscheint", "SIE FAND MICH SELTSAM. – rot unterstrichen", ("gefuehl",), "schema")
schluesselwort(b, t, X + 500, Y + 260, "seltsam!", 90, RED, INK)
motion(0, "Kennst du das", "phone", {"label": "KENNST DU DAS?", "app": "22:47", "messages": [["Schön, dich kennenzulernen!", False], ["Fand ich auch!", True], ["(… war ich komisch?)", True]]}, 4.4,
       "Gezeichnetes Handy: SCHÖN, DICH KENNENZULERNEN! – FAND ICH AUCH! – (… WAR ICH KOMISCH?)", ("geschehen",), "schema")
t = S(0, "Forscher haben", "Studien-Karteikarte", "Kamera fährt: ein Labor-Tisch mit Fragebogen und Stift, Überschrift GEMESSEN", ("erklaerung",), "schema")
X, Y = pan(0, 2, t)
blatt(t, X - 500, Y + 50, 320, 420); label(b, t + 0.4, "gemessen", X - 500, Y - 250, 70, INK)
t = S(0, "Und das Ergebnis", "Mitmach-Test", "Daneben eine abgedeckte Karte: ERGEBNIS: ???", ("geschehen",), "schema", "frage:ergebnis")
deckkarte(t, X + 300, Y - 150, "Ergebnis: ???", 640, 200)
t = S(0, "Die anderen mögen", "Waage kippt" if False else "Metapher verwandelt sich", "Die Karte wird aufgedeckt: SIE MÖGEN DICH MEHR, ALS DU GLAUBST – zwei Herzen, das rechte größer", ("erklaerung",), "schema", "antwort:ergebnis")
label(b, t, "Sie mögen dich mehr,", X + 300, Y + 100, 70, RED); label(b, t + 0.6, "als du glaubst.", X + 300, Y + 190, 70, RED)
herz_klein(t + 0.8, X + 100, Y + 340, 0.8); heart(b, t + 1.0, X + 500, Y + 340, 1.4)
t = S(0, "Aber warum", "Blick in den Kopf", "Kamera fährt: ein Kopf im Profil, darin ein großes rotes Fragezeichen: WARUM TÄUSCHT ER DICH?", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(0, 3, t)
head_profile(b, t - 0.2, X - 350, Y + 120, 300, INK, 10, 0.6); frage_rot(t + 0.4, X - 330, Y + 40, 260)
label(b, t + 0.6, "Warum täuscht er dich?", X + 400, Y - 200, 70, INK)
t = S(0, "Und am Ende", "Zahl in Handschrift", "Rechts drei leere Kästchen 1 2 3: DREI WEGE", ("zahl",), "exakt", num="3 Wege")
for i in range(3):
    b.s(t + 0.2 + i * 0.15, 0.3, rect(X + 120 + i * 240 - 60, Y + 120, 120, 120), INK, 8); b.txt(t + 0.3 + i * 0.15, 0.2, str(i + 1), X + 120 + i * 240, Y + 330, 64, GREY)
label(b, t + 0.6, "3 Wege", X + 360, Y + 30, 80, RED)

# ===================== K1 Fünf Minuten im Labor =====================
t = S(1, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2018 · Yale University, USA · Boothby, Cooney, Sandstrom, Clark", ("zeit", "ort", "person"), "exakt", num="2018")
X, Y = pan(1, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 150, "2018", "Yale University, USA", "Boothby u. a.")
pin(b, A(1, "in den USA"), X + 450, Y - 50, "USA", RED, 60)
t = S(1, "Die Psychologin", "Experiment nachgespielt", "Unten werden zwei fremde Figuren an einen Tisch gesetzt", ("geschehen", "person"), "exakt")
tisch(t, X + 200, Y + 470, 500); fig(t + 0.2, X - 150, Y + 470, 0.75); fig(t + 0.4, X + 550, Y + 470, 0.75, hero=True)
t = S(1, "Die beiden sollen", "Tagesuhr", "Kamera fährt: eine Stoppuhr läuft: 5 MINUTEN", ("zahl", "zeit"), "exakt", num="5 Minuten")
X, Y = pan(1, 1, t)
stoppuhr(t, X - 550, Y - 50, 150, "5 Minuten"); b.snd("uhr_ticken.wav", t + 0.6, 0.15)
tisch(t + 0.4, X + 300, Y + 450, 520); fig(t + 0.5, X - 20, Y + 450, 0.7, face="happy"); fig(t + 0.6, X + 620, Y + 450, 0.7, face="happy", hero=True)
t = S(1, "Zum Einstieg", "Gezeichnetes Handy" if False else "Live-Strich", "Über dem Tisch Sprechblasen: WOHER KOMMST DU? – WAS MACHST DU GERN?", ("geschehen",), "exakt")
bubble(b, A(1, "Woher kommst"), X + 30, Y - 250, 520, 160, "Woher kommst du?", 48)
bubble(b, A(1, "Was machst"), X + 620, Y - 80, 520, 160, "Was machst du gern?", 48, tail=(1, 1))
t = S(1, "Dann ist die Zeit", "Tagesuhr", "Die Stoppuhr klingelt: ZEIT UM! rot", ("zeit",), "schema")
label(b, t, "Zeit um!", X - 550, Y - 280, 70, RED)
t = S(1, "Jeder bekommt", "Live-Strich", "Kamera fährt: ein Fragebogen mit zwei Fragen wird gezeichnet", ("geschehen",), "schema")
X, Y = pan(1, 2, t)
blatt(t, X - 550, Y + 30, 360, 520, 3)
t = S(1, "Erstens", "Schlüsselwort erscheint", "Neben dem Bogen: 1. WIE SEHR MAGST DU DEIN GEGENÜBER?", ("erklaerung",), "schema")
label(b, t + 0.2, "1. Wie sehr magst du ihn?", X + 280, Y - 200, 72, INK)
t = S(1, "Und zweitens", "Schlüsselwort erscheint", "Darunter rot: 2. WIE SEHR MAG ER DICH?", ("erklaerung",), "schema")
label(b, t + 0.2, "2. Wie sehr mag er dich?", X + 280, Y - 60, 72, RED)
t = S(1, "Rate mal", "Mitmach-Test", "Mitmach-Frage: RATE MAL! – Countdown 3 2 1 in Handschrift", ("geschehen",), "schema", "frage:skala")
label(b, t, "Rate mal!", X + 280, Y + 150, 90, INK)
for i, n_ in enumerate("321"): b.txt(t + 0.6 + i * 0.6, 0.2, n_, X + 100 + i * 180, Y + 380, 110, RED)
t = S(1, "Auf einer Skala", "Handgezeichnetes Diagramm", "Kamera fährt: eine Skala 1–7, ein schwarzer Marker gleitet auf 5,8: ICH MAG DICH", ("zahl", "vergleich"), "exakt", num="Skala 1-7, 5,8")
X, Y = pan(1, 3, t)
skala7(t, X, Y + 150, 1500, [(A(1, "fast sechs"), 5.82, INK, "ich mag dich: 5,8"), (A(1, "gut fünf"), 5.17, RED, "er mag mich: 5,2")], 52)
t = S(1, "Aber sie glaubten", "Handgezeichnetes Diagramm", "Ein roter Marker gleitet auf 5,2: ER MAG MICH (VERMUTET)", ("zahl",), "exakt", "antwort:skala", num="5,2")
label(b, t + 1.0, "vermutet", X + 120, Y + 330, 52, GREY)
motion(1, "Das klingt nach", "bars", {"label": "BOOTHBY U. A. 2018", "title": "Skala 1 bis 7", "unit": "", "bars": [["ich mag mein Gegenüber", 5.82, False], ["ich glaube, es mag mich", 5.17, True]]}, 4.6,
       "Schraffur-Balken: ICH MAG MEIN GEGENÜBER 5,82 – ICH GLAUBE, ES MAG MICH 5,17", ("vergleich", "zahl"), "exakt", num="5,82 und 5,17")
t = S(1, "Beide Seiten", "Experiment nachgespielt", "Kamera fährt: beide Figuren am Tisch, über jeder ein kleines Herz für den anderen und ein Fragezeichen für sich", ("erklaerung",), "schema")
X, Y = pan(1, 4, t)
tisch(t, X, Y + 450, 520); fig(t + 0.1, X - 320, Y + 450, 0.8, face="worried"); fig(t + 0.2, X + 320, Y + 450, 0.8, face="worried", hero=True)
heart(b, t + 0.6, X - 320, Y - 100, 1.0); heart(b, t + 0.8, X + 320, Y - 100, 1.0)
frage_rot(t + 1.2, X - 520, Y - 20, 140); frage_rot(t + 1.3, X + 520, Y - 20, 140)
t = S(1, "Jeder mochte", "Ursache-Wirkungs-Kette", "Pfeile kreuzen sich über dem Tisch: MAG DICH MEHR in beide Richtungen", ("erklaerung",), "schema")
arrow(b, t, X - 250, Y - 280, X + 250, Y - 280, RED, 7); arrow(b, t + 0.3, X + 250, Y - 200, X - 250, Y - 200, RED, 7)
label(b, t + 0.4, "mag dich mehr", X, Y - 330, 56, RED)
t = S(1, "Die Forschenden nannten", "Schlüsselwort erscheint", "Kamera fährt: LIKING GAP wird groß geschrieben und unterstrichen", ("erklaerung",), "schema")
X, Y = pan(1, 5, t)
schluesselwort(b, t + 0.6, X, Y - 200, "Liking Gap", 170, INK)
t = S(1, "Auf Deutsch", "Schlüsselwort erscheint", "Darunter rot: DIE SYMPATHIE-LÜCKE, dazu eine Lücke zwischen zwei Balken", ("erklaerung",), "schema")
label(b, t + 0.3, "die Sympathie-Lücke", X, Y - 20, 90, RED)
b.many(t + 0.8, 0.4, [rect(X - 500, Y + 180, 420, 90), rect(X + 80, Y + 180, 420, 90)], INK, 7)
t = S(1, "Du unterschätzt", "Pose wechselt", "Die Hauptfigur steht klein vor der Lücke und schaut hinunter", ("gefuehl",), "schema")
hero(t, X - 20, Y + 470, 0.6, face="worried")
t = S(1, "Nun könnte man", "Mythos durchstreichen", "Kamera fährt: der Einwand NUR BEI FREMDEN? wird geschrieben", ("erklaerung",), "schema", "frage:fremde")
X, Y = pan(1, 6, t)
label(b, t, "nur bei Fremden?", X - 300, Y - 200, 90, INK)
t = S(1, "Fünf Minuten sind", "Tagesuhr", "Daneben eine kleine Uhr: NUR 5 MIN.", ("zeit", "zahl"), "exakt", num="5 Minuten")
clock(b, t, X + 450, Y - 220, 80); label(b, t + 0.3, "nur 5 Min.", X + 450, Y - 60, 60, INK)
t = S(1, "Doch die Lücke", "Pose wechselt", "Unten bleibt die Lücke zwischen zwei Balken offen, die Hauptfigur kratzt sich am Kopf", ("geschehen",), "schema")
b.many(t, 0.4, [rect(X - 600, Y + 250, 420, 90), rect(X - 20, Y + 250, 420, 90)], INK, 7); hero(t + 0.4, X + 650, Y + 470, 0.7, face="worried")
label(b, t + 0.6, "hartnäckig", X - 300, Y + 150, 70, RED)

# ===================== K2 Kurz, lang und schüchtern =====================
t = S(2, "Die Forschenden wollten", "Schlüsselwort erscheint", "WANN WIRD DIE LÜCKE GRÖSSER? – zwei Balken mit Lücke, die Lücke wird mit Fragezeichen markiert", ("erklaerung",), "schema", "frage:groesser")
X, Y = pan(2, 0, t)
label(b, t, "Wann wird die Lücke größer?", X, Y - 300, 90, INK)
b.many(t + 0.5, 0.4, [rect(X - 600, Y, 420, 90), rect(X + 180, Y, 420, 90)], INK, 7); frage_rot(t + 0.9, X, Y + 90, 160)
t = S(2, "Also schauten", "Innerer Regler", "Unten ein Regler SCHÜCHTERN von wenig bis sehr", ("gefuehl",), "schema")
dial(b, t, X, Y + 380, None); label(b, t + 0.3, "schüchtern?", X + 420, Y + 400, 64, INK)
dial_needle(b, X, Y + 380, [(t + 0.2, 0.2), (A(2, "Bei sehr"), 0.95)], t + 0.2)
t = S(2, "Bei sehr schüchternen", "Pose wechselt", "Kamera fährt: eine schüchterne Figur duckt sich, über ihr eine große rote Lücke", ("gefuehl", "vergleich"), "schema", "antwort:groesser")
X, Y = pan(2, 1, t)
fig(t, X - 450, Y + 450, 0.9, face="worried", hero=True)
b.many(t + 0.4, 0.4, [rect(X - 820, Y - 150, 260, 80), rect(X - 340, Y - 150, 260, 80)], INK, 7); b.s(t + 0.8, 0.3, line(X - 560, Y - 110, X - 340, Y - 110, n=6), RED, 9)
t = S(2, "Sie lag bei", "Zahl in Handschrift", "Darüber in Rot: MEHR ALS 1 PUNKT, eingekreist", ("zahl",), "exakt", num="1 Punkt")
zahl2(t, X - 450, Y - 330, "> 1 Punkt", 110)
t = S(2, "Bei wenig schüchternen", "Pose wechselt", "Rechts eine lockere Figur, die Lücke über ihr ist winzig: FAST NULL", ("vergleich",), "schema")
fig(t, X + 450, Y + 450, 0.9, face="happy", pose="arms_up")
b.many(t + 0.4, 0.4, [rect(X + 180, Y - 150, 260, 80), rect(X + 460, Y - 150, 260, 80)], INK, 7)
label(b, t + 1.0, "fast null", X + 450, Y - 280, 70, INK)
t = S(2, "statistisch kaum", "Zahl in Handschrift", "Neben FAST NULL klein in Grau: 0,25 – NICHT SIGNIFIKANT", ("zahl",), "exakt", num="0,25")
label(b, t, "0,25 (nicht signifikant)", X + 450, Y - 380, 48, GREY)
motion(2, "Wer also ohnehin", "bars", {"label": "BOOTHBY U. A. 2018", "title": "Größe der Lücke (Punkte)", "unit": "", "bars": [["sehr schüchtern", 1.14, True], ["mittel", 0.55, False], ["wenig schüchtern", 0.25, False]]}, 4.6,
       "Schraffur-Balken: Lücke SEHR SCHÜCHTERN 1,14 – MITTEL 0,55 – WENIG SCHÜCHTERN 0,25 (nicht signifikant)", ("vergleich", "zahl"), "exakt", num="1,14 / 0,55 / 0,25")
t = S(2, "Dann kam eine", "Tagesuhr", "Kamera fährt: eine Stoppuhr, deren Zeiger immer weiter läuft: LÄNGER?", ("zeit",), "schema", "frage:laenger")
X, Y = pan(2, 2, t)
tagesuhr(b, t, X - 550, Y - 30, [(t, 0.0), (t + 1.5, 0.75)], 170, "länger?")
t = S(2, "An der Harvard", "Studien-Karteikarte", "Karteikarte: HARVARD UNIVERSITY · 102 Fremde · 2 bis 45 Minuten", ("ort", "zahl"), "exakt", num="102 Fremde")
karteikarte(b, t, X + 350, Y - 150, "Harvard", "102 Fremde", "2 bis 45 Minuten")
t = S(2, "manche nur ein", "Zeitstrahl Leben", "Darunter ein Zeitbalken von 2 MIN bis 45 MIN, Paare an beiden Enden", ("zeit", "zahl"), "exakt", num="2 Minuten bis 45 Minuten")
b.s(t, 0.6, line(X - 200, Y + 300, X + 800, Y + 300, n=16), INK, 8)
label(b, t + 0.2, "2 Min.", X - 200, Y + 400, 56, INK); label(b, A(2, "andere fast"), "45 Min.", X + 800, Y + 400, 56, RED)
t = S(2, "Auch hier", "Zahl in Handschrift", "Über dem Zeitbalken überall kleine Lücken-Zeichen, rot: AUCH HIER", ("vergleich",), "schema", "antwort:laenger")
for i in range(4): b.s(t + i * 0.15, 0.2, line(X - 100 + i * 280, Y + 220, X - 40 + i * 280, Y + 220, n=3), RED, 9)
label(b, t + 0.4, "Lücke bleibt", X + 300, Y + 160, 60, RED)
t = S(2, "Und es waren", "Ortsmarke" if False else "Live-Strich", "Kamera fährt: ein gezeichnetes Großbritannien mit Ortsmarke", ("ort",), "exakt")
X, Y = pan(2, 3, t)
b.s(t, 1.0, poly((X - 600, Y + 350), (X - 520, Y + 150), (X - 610, Y - 50), (X - 540, Y - 300), (X - 450, Y - 380), (X - 420, Y - 150), (X - 330, Y + 50), (X - 300, Y + 300), (X - 450, Y + 380), closed=True, n=6), INK, 7)
pin(b, A(2, "In Großbritannien"), X - 430, Y + 120, "Großbritannien", RED, 56)
t = S(2, "In Großbritannien besuchten", "Studien-Karteikarte", "Karteikarte: WORKSHOP · WIE MAN MIT FREMDEN SPRICHT · Erwachsene", ("person", "ort"), "exakt")
karteikarte(b, t + 0.6, X + 350, Y - 200, "Workshop", "Mit Fremden reden", "Erwachsene")
t = S(2, "Hundert von ihnen", "100 Figuren", "Darunter 100 Strichmännchen: 100 AUSGEWERTET", ("zahl",), "exakt", num="100")
figuren(t, X + 350, Y + 220, 100, cols=20, dx=42, dy=68); label(b, t + 1.2, "100 ausgewertet", X + 350, Y + 500, 56, INK)
t = S(2, "Hier ging es", "Blick in den Kopf", "Kamera fährt: Gedankenblase WIE INTERESSANT FINDET MICH MEIN GEGENÜBER?", ("erklaerung",), "schema")
X, Y = pan(2, 4, t)
head_profile(b, t - 0.2, X - 600, Y + 200, 240, INK, 10, 0.6); gedanke(t, X + 150, Y - 180, 1000, 300, "Wie interessant findet er mich?", 64, INK, X - 500, Y + 50)
t = S(2, "Nach einem kurzen", "Handgezeichnetes Diagramm", "Darunter Vorher/Nachher-Lücke: vorher kleiner, nachher größer, rot", ("vergleich",), "schema")
b.s(t, 0.3, line(X - 200, Y + 200, X + 50, Y + 200, n=4), INK, 8); b.s(t + 0.3, 0.3, line(X - 200, Y + 260, X - 30, Y + 260, n=4), RED, 8); label(b, t + 0.2, "vorher", X - 80, Y + 360, 52, GREY)
b.s(t + 0.8, 0.3, line(X + 300, Y + 200, X + 700, Y + 200, n=4), INK, 8); b.s(t + 1.1, 0.3, line(X + 300, Y + 260, X + 520, Y + 260, n=4), RED, 8); label(b, t + 1.0, "nachher: größer", X + 500, Y + 360, 52, RED)
t = S(2, "Also gut", "Live-Strich", "Kamera fährt: links viele kleine fremde Figuren, abgehakt: FREMDE", ("erklaerung",), "schema")
X, Y = pan(2, 5, t)
figuren(t, X - 550, Y + 50, 12, cols=4, dx=70, dy=110); check(b, t + 0.8, X - 550, Y - 250, 0.8, INK); label(b, t + 0.6, "Fremde", X - 550, Y + 330, 64, INK)
t = S(2, "Aber was ist", "Live-Strich", "Rechts eine Tür zu einer gemeinsamen Wohnung, Fragezeichen: UND MITBEWOHNER?", ("geschehen",), "schema", "frage:mitbewohner")
door(b, t, X + 400, Y + 400); frage_rot(t + 0.5, X + 650, Y - 50, 200)
t = S(2, "Mit denen du", "Hauptfigur (blaue Locke, oranger Schal)", "Vor der Tür die Hauptfigur mit Koffer", ("geschehen",), "schema")
hero(t, X + 100, Y + 470, 0.8); b.s(t + 0.4, 0.3, rect(X - 20, Y + 360, 90, 110), INK, 7)
t = S(2, "Genau das hat", "Live-Strich", "Über der Tür: WOHNHEIM", ("ort",), "schema")
label(b, t, "Wohnheim", X + 400, Y - 300, 80, INK)

# ===================== K3 Die Mitbewohner =====================
t = S(3, "September", "Tagesuhr", "Kalenderblatt SEPTEMBER 2016 wird abgerissen", ("zeit",), "exakt", num="September 2016")
X, Y = pan(3, 0, t)
kalender(t, X - 550, Y, 420, 360, "Sept. 2016")
t = S(3, "An der Yale", "Live-Strich", "Daneben ein Wohnheim mit Fenstern, Figuren mit Kisten ziehen ein, Ortsmarke YALE", ("ort", "geschehen"), "exakt")
haus(t, X + 300, Y + 470, 600, 620, True, 4); pin(b, t + 0.5, X + 750, Y - 250, "Yale", RED, 56)
walker(b, t + 0.5, t + 3.5, X - 250, X + 200, Y + 470, 0.55, hero=True)
t = S(3, "Sie teilen sich", "Netz der Menschen", "Kamera fährt: vier fremde Figuren in einer Wohnung, noch ohne Verbindungslinien", ("geschehen",), "schema")
X, Y = pan(3, 1, t)
b.s(t, 0.6, rect(X - 800, Y - 400, 1600, 880), INK, 8)
pts = [(X - 500, Y + 400), (X - 150, Y + 400), (X + 200, Y + 400), (X + 550, Y + 400)]
netz(b, t + 0.3, pts, [], 0.7, hero_i=1)
t = S(3, "Hundertzwei von", "Zahl in Handschrift", "Oben: 102 STUDIERENDE, rot eingekreist", ("zahl",), "exakt", num="102")
zahl2(t, X - 300, Y - 230, "102", 150); label(b, t + 0.4, "Studierende", X + 200, Y - 210, 70, INK)
t = S(3, "Fünfmal im Laufe", "Zeitstrahl Leben", "Kamera fährt: Zeitstrahl mit 5 Messpunkten SEPT – OKT – DEZ – FEB – MAI", ("zeit", "zahl"), "exakt", num="5 Messungen")
X, Y = pan(3, 2, t)
MON = ["Sept.", "Okt.", "Dez.", "Feb.", "Mai"]
b.s(t, 0.8, line(X - 800, Y + 50, X + 800, Y + 50, n=20), INK, 8)
for i, m in enumerate(MON):
    b.s(t + 0.3 + i * 0.12, 0.15, circle(X - 700 + i * 350, Y + 50, 26, n=14), INK, 7); b.txt(t + 0.4 + i * 0.12, 0.2, m, X - 700 + i * 350, Y + 160, 56, INK)
t = S(3, "Wie sehr magst", "Live-Strich", "Über dem Zeitstrahl zwei Fragezeichen-Blasen: MAGST DU SIE? – MÖGEN SIE DICH?", ("erklaerung",), "schema")
bubble(b, t, X - 350, Y - 280, 520, 150, "Magst du sie?", 52); bubble(b, A(3, "Und wie sehr"), X + 350, Y - 280, 520, 150, "Mögen sie dich?", 52, RED)
t = S(3, "Man würde erwarten", "Mythos durchstreichen", "Kamera fährt: die Erwartung NACH EIN PAAR WOCHEN WEG wird geschrieben", ("erklaerung",), "schema", "frage:weg")
X, Y = pan(3, 3, t)
label(b, t, "nach ein paar Wochen weg?", X, Y - 300, 80, INK)
t = S(3, "Man sieht sich", "Experiment nachgespielt", "Darunter die Mitbewohner beim Essen am Tisch, einer zeigt auf Unordnung", ("geschehen",), "schema")
tisch(t, X - 200, Y + 450, 560); fig(t + 0.2, X - 520, Y + 450, 0.7, face="happy"); fig(t + 0.3, X + 120, Y + 450, 0.7, face="happy", hero=True)
b.many(A(3, "streitet"), 0.4, [poly((X + 450, Y + 450), (X + 500, Y + 380), (X + 560, Y + 440), (X + 610, Y + 370), (X + 650, Y + 450), n=4)], GREY, 6)
label(b, A(3, "streitet"), "Unordnung!", X + 560, Y + 250, 56, RED)
motion(3, "Doch die Lücke", "flip", {"teaser": "Nach ein paar Wochen …", "front": {"icon": "clock", "title": "Lücke weg?"}, "back": {"title": "Lücke blieb", "sub": "im Oktober, Dezember, Februar"}, "at": 1.6}, 4.4,
       "Notizzettel dreht sich: LÜCKE WEG? – Rückseite rot: LÜCKE BLIEB, IM OKTOBER, DEZEMBER, FEBRUAR", ("erklaerung",), "schema", "antwort:weg")
t = S(3, "Im Dezember", "Zeitstrahl Leben", "Zurück am Zeitstrahl: Okt., Dez., Feb. bekommen rote Lücken-Zeichen", ("zeit", "vergleich"), "exakt", num="Oktober, Dezember, Februar")
X, Y = v.P(3, 2); v.go(t - 0.4, X, Y, 1.0, d=0.6, sound=False)
for i in range(4): b.s(t + i * 0.25, 0.2, line(X - 730 + i * 350, Y - 40, X - 670 + i * 350, Y - 40, n=3), RED, 10)
t = S(3, "Erst bei der", "Zeitstrahl Leben", "Beim Mai-Punkt ein roter Haken: MAI – NICHT MEHR NACHWEISBAR", ("zeit",), "exakt", "antwort:mitbewohner", num="Mai 2017")
check(b, t + 0.4, X + 700, Y - 60, 0.9, RED); label(b, t + 0.6, "weg", X + 700, Y + 260, 70, RED)
t = S(3, "Monatelang", "Gewicht auf den Schultern", "Kamera fährt: die Hauptfigur in der Wohnung trägt eine graue Last: MONATELANG UNTERSCHÄTZT", ("gefuehl",), "schema", "antwort:fremde")
X, Y = pan(3, 4, t)
hero(t, X - 300, Y + 470, 1.0, face="worried"); gewicht(b, X - 300, Y + 200, [(t, 0.0), (t + 1.0, 0.8)], t)
label(b, t + 0.8, "unterschätzt", X - 300, Y - 130, 60, RED)
label(b, t + 0.6, "monatelang", X + 400, Y - 200, 80, INK)
t = S(3, "Und als die", "Live-Strich", "Rechts ein Geldschein: 100 DOLLAR für die genaueste Schätzung", ("zahl",), "exakt", num="100 Dollar")
b.many(t, 0.5, [rect(X + 150, Y + 50, 500, 240)], INK, 7); b.txt(t + 0.5, 0.3, "100 Dollar", X + 400, Y + 195, 80, RED)
t = S(3, "änderten sich", "Mythos durchstreichen", "Darunter wird GENAUER? geschrieben und rot durchgestrichen", ("vergleich",), "schema")
streich(t, X + 400, Y + 420, "genauer?", 80, t + 0.8)
t = S(3, "Wenn also selbst", "Blick in den Kopf", "Kamera fährt: ein Kopf, darin eine Lupe sucht: WO SITZT DER FEHLER?", ("erklaerung",), "schema", "frage:fehler")
X, Y = pan(3, 5, t)
head_profile(b, t - 0.2, X - 400, Y + 150, 300, INK, 10, 0.6)
b.many(t + 0.4, 0.4, [circle(X - 330, Y + 30, 70, n=24), line(X - 280, Y + 80, X - 200, Y + 160, n=3)], RED, 9)
label(b, t + 0.7, "Wo sitzt der Fehler?", X + 380, Y - 150, 80, INK)
t = S(3, "dann muss der", "Live-Strich", "Die Lupe wandert, ein rotes X bei ZEIT und bei GELD", ("erklaerung",), "schema")
label(b, t, "Zeit?", X + 150, Y + 300, 64, GREY); cross(b, t + 0.2, X + 300, Y + 280, 0.5, RED)
label(b, t + 0.5, "Geld?", X + 500, Y + 300, 64, GREY); cross(b, t + 0.7, X + 650, Y + 280, 0.5, RED)
t = S(3, "Und tatsächlich", "Live-Strich", "Rechts unten eine Videokamera mit rotem Aufnahme-Punkt", ("geschehen",), "schema")
kamera(t, X + 550, Y - 30, 0.8)

# ===================== K4 Die Signale, die du verpasst =====================
t = S(4, "Die Gespräche im", "Experiment nachgespielt", "Kamera filmt zwei Figuren am Tisch, roter Aufnahme-Punkt", ("geschehen",), "schema")
X, Y = pan(4, 0, t)
kamera(t, X - 650, Y + 50, 0.9); tisch(t + 0.3, X + 250, Y + 450, 520); fig(t + 0.4, X - 60, Y + 450, 0.75, face="happy"); fig(t + 0.5, X + 560, Y + 450, 0.75, face="worried", hero=True)
b.many(t + 0.7, 0.4, [line(X - 500, Y - 10, X - 150, Y - 150, n=6), line(X - 500, Y + 80, X - 150, Y + 200, n=6)], GREY, 4)
t = S(4, "Danach schauten", "Experiment nachgespielt", "Kamera fährt: zwei Beobachter sitzen vor einem Bildschirm", ("geschehen", "person"), "exakt", num="2 Beobachter")
X, Y = pan(4, 1, t)
b.s(t, 0.5, rect(X - 150, Y - 350, 640, 400), INK, 8); fig(t + 0.3, X - 600, Y + 450, 0.8, pose="sit"); fig(t + 0.4, X - 300, Y + 450, 0.8, pose="sit")
label(b, t + 0.5, "2 Beobachter", X - 450, Y - 150, 64, INK)
t = S(4, "Ihre Aufgabe", "Live-Strich", "Auf dem Bildschirm das Gespräch, darüber: WIE SEHR MAG A DEN B?", ("erklaerung",), "schema")
fig(t, X + 30, Y - 0, 0.45, face="happy"); fig(t + 0.1, X + 310, Y - 0, 0.45, face="happy")
label(b, t + 0.3, "Wie sehr mag A den B?", X + 170, Y + 150, 56, INK)
t = S(4, "Und die Beobachter", "Zahl in Handschrift", "Neben dem Bildschirm ein großer roter Haken: LAGEN GUT", ("erklaerung",), "schema")
check(b, t, X + 700, Y - 200, 1.4, RED); label(b, t + 0.3, "lagen gut", X + 700, Y, 64, RED)
t = S(4, "Sie erkannten", "Live-Strich", "Auf dem Bildschirm erscheint zwischen den kleinen Figuren ein Herz: ERKANNT", ("erklaerung",), "schema")
heart(b, t, X + 170, Y - 120, 0.6); label(b, t + 0.3, "erkannt", X + 170, Y - 230, 48, RED)
t = S(4, "Die Signale waren", "Metapher verwandelt sich", "Kamera fährt: zwischen zwei Figuren fliegen kleine Herzen als Signale", ("erklaerung",), "schema")
X, Y = pan(4, 2, t)
fig(t, X - 500, Y + 450, 0.9, face="happy"); hero(t + 0.1, X + 500, Y + 450, 0.9, face="worried")
for i in range(4): heart(b, t + 0.4 + i * 0.3, X - 300 + i * 200, Y - 20 - 40 * math.sin(i), 0.6)
label(b, A(4, "Sichtbar von"), "sichtbar von außen", X, Y - 300, 64, INK)
t = S(4, "Nur die Person", "Pose wechselt", "Die Hauptfigur schaut weg auf ein eigenes Fragezeichen – die Herzen erreichen sie nicht", ("gefuehl",), "schema", "frage:wegsehen")
frage_rot(t, X + 650, Y - 50, 180); cross(b, t + 0.4, X + 300, Y - 20, 0.8, RED)
t = S(4, "Die Forschenden vermuten", "Blick in den Kopf", "Kamera zoomt in den Kopf der Hauptfigur: ein Spiegel, in dem sie sich selbst sieht", ("erklaerung",), "schema", "antwort:wegsehen")
X, Y = pan(4, 3, t)
head_profile(b, t - 0.2, X - 550, Y + 200, 280, INK, 10, 0.6); gedanke(t, X + 150, Y - 100, 900, 520, None, 56, INK, X - 450, Y + 80)
b.s(t + 0.5, 0.4, circle(X + 150, Y - 100, 150, ry=190, n=36), INK, 7); hero(t + 0.8, X + 150, Y + 40, 0.5, face="worried")
t = S(4, "nämlich mit", "Schlüsselwort erscheint", "Unter dem Spiegel rot: MIT SICH SELBST", ("erklaerung",), "schema")
label(b, t, "mit sich selbst", X + 150, Y + 250, 60, RED)
t = S(4, "Während du redest", "Gedankenschleife", "Kamera fährt: die Hauptfigur redet, über ihr ein zweites Programm als Kreislauf-Pfeile", ("erklaerung",), "schema")
X, Y = pan(4, 4, t)
hero(t, X - 500, Y + 470, 0.9, face="neutral"); sprechblasen(t + 0.3, X - 380, Y - 50, 2, 150)
schleife(b, t + 0.5, t + 14, X + 250, Y - 120, 200, RED); label(b, t + 0.8, "Programm 2", X + 250, Y - 105, 52, RED)
t = S(4, "Was sage ich", "Schlüsselwort erscheint", "Um die Schleife erscheinen: WAS SAGE ICH ALS NÄCHSTES?", ("gefuehl",), "schema")
label(b, t, "Was sage ich als Nächstes?", X + 400, Y + 200, 56, INK)
t = S(4, "Wirke ich", "Schlüsselwort erscheint", "Darunter erscheint die Frage WIRKE ICH LANGWEILIG?", ("gefuehl",), "schema")
label(b, t, "Wirke ich langweilig?", X + 400, Y + 290, 56, INK)
t = S(4, "War das jetzt", "Schlüsselwort erscheint", "Unter den anderen Fragen erscheint rot: WAR DAS UNHÖFLICH?", ("gefuehl",), "schema")
label(b, t, "War das unhöflich?", X + 400, Y + 380, 56, RED)
t = S(4, "Dieses Programm frisst", "Innerer Regler", "Ein Akku AUFMERKSAMKEIT leert sich", ("erklaerung",), "schema")
battery(b, t, X - 150, Y - 380, INK); battery_fill(b, X - 150, Y - 380, t + 0.3, t + 2.5, 1.0, 0.2); label(b, t + 0.3, "Aufmerksamkeit", X - 150, Y - 260, 48, GREY)
motion(4, "Und es zeigt", "flow", {"label": "IM GESPRÄCH", "nodes": [{"icon": "person", "label": "Gespräch"}, {"icon": "think", "label": "Programm 2"}, {"icon": "sad", "label": "eigene Fehler"}], "packet": "doc", "branch": {"after": 0, "label": "Signale verpasst", "icon": "heart"}}, 4.8,
       "Gedankenwolken-Ablauf: GESPRÄCH → PROGRAMM 2 → EIGENE FEHLER, Abzweig SIGNALE VERPASST", ("erklaerung",), "schema")
t = S(4, "In einer weiteren", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2018 · Studie 2 · 84 Teilnehmende", ("zahl", "zeit"), "exakt", num="84 Teilnehmende, 2018")
X, Y = pan(4, 5, t)
karteikarte(b, t, X - 450, Y - 180, "Studie 2 (2018)", "84 Teilnehmende", "Boothby u. a.")
t = S(4, "welche Momente", "Live-Strich", "Rechts ein Zettel mit drei Momenten 1 2 3", ("geschehen",), "schema")
blatt(t, X + 400, Y - 80, 360, 440, 3)
for i in range(3): b.txt(t + 0.4 + i * 0.15, 0.2, f"{i + 1}.", X + 260, Y - 200 + i * 105, 56, INK)
t = S(4, "Diese Momente sahen", "Handgezeichnetes Diagramm", "Neben jedem Moment ein rotes Minus", ("vergleich",), "schema")
for i in range(3): b.s(t + i * 0.2, 0.2, line(X + 580, Y - 215 + i * 105, X + 650, Y - 215 + i * 105, n=3), RED, 11)
t = S(4, "Und genau das", "Ursache-Wirkungs-Kette", "Unten Kette: NEGATIVE MOMENTE → LÜCKE (TEIL)", ("erklaerung",), "schema")
label(b, t, "negative Momente", X - 450, Y + 300, 60, INK); label(b, t + 0.5, "Teil der Lücke", X + 400, Y + 300, 60, RED)
kette(b, t + 0.2, [(X - 450, Y + 300), (X + 400, Y + 300)], RED, 110, -20)
t = S(4, "Das heißt", "Zwei Wege", "Kamera fährt: Board teilt sich: links DU: PATZER, rechts GEGENÜBER: GEFÜHL", ("vergleich",), "schema")
X, Y = pan(4, 6, t)
zwei_wege(b, t, X, Y, "du: Patzer", "Gegenüber: Gefühl", 820, 80)
cross(b, t + 0.6, X - 450, Y + 50, 1.2, RED); herz_klein(t + A(4, "Dein Gegenüber") - t + 0.3, X + 450, Y + 50, 1.6)
t = S(4, "Dein Gegenüber bewertet", "Pose wechselt", "Links die Hauptfigur zerknirscht, rechts das Gegenüber lächelt", ("gefuehl",), "schema")
hero(t, X - 450, Y + 470, 0.6, face="worried"); fig(t + 0.2, X + 450, Y + 470, 0.6, face="happy")
t = S(4, "Und dazu kommt", "Live-Strich", "Kamera fährt: ein Scheinwerfer wird gezeichnet, darunter noch leer: FEHLER NR. 2", ("erklaerung",), "schema", "frage:fehler2")
X, Y = pan(4, 7, t)
scheinwerfer(t, X - 300, Y - 380, X - 300, Y + 420, 320); label(b, t + 0.4, "Fehler Nr. 2", X + 450, Y - 200, 80, RED)
t = S(4, "Du glaubst", "Hauptfigur (blaue Locke, oranger Schal)", "Im Lichtkegel die Hauptfigur, die sich ertappt fühlt", ("gefuehl",), "schema", "antwort:fehler")
hero(t, X - 300, Y + 420, 0.8, face="worried")

# ===================== K5 Das peinliche T-Shirt =====================
t = S(5, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2000 · Cornell University · Gilovich, Medvec, Savitsky", ("zeit", "ort", "person"), "exakt", num="2000")
X, Y = pan(5, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 150, "2000", "Cornell University", "Gilovich u. a.")
t = S(5, "Der Psychologe", "Live-Strich", "Rechts wird ein T-Shirt gezeichnet", ("geschehen",), "schema")
tshirt(t, X + 450, Y + 50, 1.0, INK, gesicht=False)
t = S(5, "Darauf das Gesicht", "Live-Strich", "Auf dem T-Shirt erscheint ein rot gezeichnetes Gesicht eines erfundenen Sängers mit Notenzeichen", ("geschehen",), "schema")
tshirt(t, X + 450, Y + 50, 1.0, INK, gesicht=True); label(b, t + 0.8, "peinlich!", X + 450, Y + 380, 70, RED)
t = S(5, "So sollen sie", "Experiment nachgespielt", "Kamera fährt: die Figur im T-Shirt betritt einen Raum mit sitzenden Studierenden", ("geschehen",), "schema")
X, Y = pan(5, 1, t)
door(b, t, X - 700, Y + 450); walker(b, t + 0.2, t + 2.5, X - 700, X - 300, Y + 450, 0.8, hero=True)
for i in range(4): fig(t + 0.5 + i * 0.15, X + i * 220, Y + 450, 0.6, pose="sit")
t = S(5, "Danach die Frage", "Mitmach-Test", "Darüber: WIE VIELE HABEN ES BEMERKT? – rate mit!", ("geschehen",), "schema", "frage:bemerkt")
label(b, t, "Wie viele haben es bemerkt?", X + 200, Y - 300, 72, INK); label(b, t + 0.8, "rate mit!", X + 200, Y - 180, 64, RED)
t = S(5, "Die Träger schätzten", "Zahl in Handschrift", "Kamera fährt: GESCHÄTZT: 46 % wird groß geschrieben", ("zahl",), "exakt", num="46 Prozent")
X, Y = pan(5, 2, t)
label(b, t, "geschätzt", X - 450, Y - 250, 70, INK); zahl(b, t + 0.3, X - 450, Y + 30, "46 %", 170, INK, kreis=False, sound=False)
t = S(5, "Tatsächlich waren", "Zahl in Handschrift", "Rechts: TATSÄCHLICH: 23 %, rot eingekreist", ("zahl",), "exakt", "antwort:bemerkt", num="23 Prozent")
label(b, t, "tatsächlich", X + 450, Y - 250, 70, RED); zahl2(t + 0.3, X + 450, Y + 30, "23 %", 170)
motion(5, "Nicht mal jeder", "bars", {"label": "GILOVICH U. A. 2000", "title": "Wer hat das T-Shirt bemerkt?", "unit": " %", "bars": [["geschätzt", 46, False], ["tatsächlich", 23, True]]}, 4.4,
       "Schraffur-Balken: GESCHÄTZT 46 % – TATSÄCHLICH 23 %", ("vergleich", "zahl"), "exakt", num="46 Prozent, 23 Prozent")
t = S(5, "Psychologen nennen", "Schlüsselwort erscheint", "Kamera fährt: SPOTLIGHT-EFFEKT wird groß geschrieben und unterstrichen", ("erklaerung",), "schema", "antwort:fehler2")
X, Y = pan(5, 3, t)
schluesselwort(b, t + 0.5, X, Y - 300, "Spotlight-Effekt", 140, INK)
t = S(5, "Wir fühlen uns", "Metapher verwandelt sich", "Eine Bühne, ein Scheinwerfer, die Hauptfigur allein im Lichtkegel", ("gefuehl",), "schema")
buehne(t, X, Y + 400, 1100); scheinwerfer(t + 0.3, X - 600, Y - 150, X, Y + 380, 300); hero(t + 0.6, X, Y + 400, 0.7, face="worried")
t = S(5, "Aber die anderen", "Mythos durchstreichen", "Darunter: PUBLIKUM wird geschrieben und rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 500, Y - 120, "Publikum", 80, A(5, "Sie stehen"))
t = S(5, "Sie stehen selbst", "Board-Panorama" if False else "Metapher verwandelt sich", "Kamera fährt: viele Figuren, jede in ihrem eigenen kleinen Lichtkegel", ("erklaerung",), "schema")
X, Y = pan(5, 4, t)
for i in range(5):
    xx = X - 720 + i * 360; scheinwerfer(t + i * 0.2, xx, Y - 300, xx, Y + 420, 200); fig(t + 0.4 + i * 0.2, xx, Y + 420, 0.55, hero=(i == 2), face="worried")
t = S(5, "Ein verwandter", "Schlüsselwort erscheint", "Kamera fährt: ILLUSION DER DURCHSCHAUBARKEIT, daneben eine gläserne Figur", ("erklaerung",), "schema")
X, Y = pan(5, 5, t)
schluesselwort(b, t + 0.5, X - 100, Y - 330, "Illusion der Durchschaubarkeit", 100, INK)
t = S(5, "Wir glauben", "Blick in den Kopf", "Eine Figur, deren Kopf durchsichtig ist, darin ein zitterndes Herz: NERVÖS", ("gefuehl",), "schema", "frage:nervoes")
fig(t, X - 400, Y + 450, 1.0, face="worried", col=GREY); heart(b, t + 0.4, X - 400, Y + 120, 0.9)
for i in range(3): b.s(t + 0.8 + i * 0.1, 0.15, arc(X - 400, Y + 120, 70 + i * 25, -0.6, 0.6, n=8), RED, 5)
label(b, t + 0.6, "nervös", X - 400, Y - 100, 64, RED)
t = S(5, "Doch in Versuchen", "Zwei Wege", "Rechts: Redner am Pult – SELBST: SEHR NERVÖS, PUBLIKUM: KAUM", ("vergleich",), "schema", "antwort:nervoes")
pult(t, X + 350, Y + 450, 0.9); fig(t + 0.2, X + 150, Y + 450, 0.8, hero=True, face="worried")
label(b, t + 0.6, "selbst: sehr nervös", X + 500, Y - 150, 56, RED)
t = S(5, "als sie selbst", "Zwei Wege", "Darunter erscheint: PUBLIKUM: KAUM NERVÖS – Zuhörer-Figur nickt", ("vergleich",), "schema")
label(b, t, "Publikum: kaum", X + 500, Y - 60, 56, INK); fig(t + 0.2, X + 750, Y + 450, 0.5, pose="sit", face="happy")
t = S(5, "Das ist eine", "Pose wechselt", "Die Rednerin richtet sich auf und lächelt", ("gefuehl",), "schema")
X, Y = pan(5, 6, t)
hero(t, X - 400, Y + 470, 1.0, face="happy")
t = S(5, "Das Zittern", "Handgezeichnetes Diagramm", "Zwei Wellen: links stark zitternd DU SPÜRST, rechts flach ANDERE HÖREN", ("vergleich",), "schema")
wave(b, t, X + 100, Y - 150, 600, 60, 8, RED); label(b, t + 0.3, "du spürst", X + 400, Y - 260, 52, RED)
wave(b, t + 0.7, X + 100, Y + 100, 600, 12, 8, INK); label(b, t + 0.9, "andere merken", X + 400, Y + 20, 52, INK)
t = S(5, "Wenn wir aber", "Live-Strich", "Kamera fährt: zwei Figuren, eine Sprechblase mit Fragezeichen: WOLLEN SIE ÜBERHAUPT REDEN?", ("erklaerung",), "schema", "frage:reden")
X, Y = pan(5, 7, t)
hero(t, X - 450, Y + 470, 0.9, face="worried"); fig(t + 0.2, X + 300, Y + 470, 0.9)
t = S(5, "dann liegen wir", "Live-Strich", "Über beiden erscheint die rote Sprechblase WOLLEN SIE ÜBERHAUPT REDEN?", ("erklaerung",), "schema")
bubble(b, A(5, "ob sie"), X - 50, Y - 250, 760, 200, "Wollen sie überhaupt reden?", 56, RED)

# ===================== K6 Der Zug nach Chicago =====================
t = S(6, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2014 · Vorortbahnhof bei Chicago (Homewood) · Epley & Schroeder", ("zeit", "ort", "person"), "exakt", num="2014")
X, Y = pan(6, 0, t)
karteikarte(b, t + 0.2, X - 450, Y - 220, "2014", "Bahnhof bei Chicago", "Epley & Schroeder")
pin(b, A(6, "ein Vorortbahnhof"), X + 400, Y - 150, "Chicago", RED, 60)
t = S(6, "Es ist Morgen", "Tagesuhr", "Bahnsteig mit Uhr auf 8 Uhr morgens, wartende Pendler", ("zeit", "geschehen"), "exakt", num="morgens")
gleis(t, X, Y + 400, 1700); tagesuhr(b, t + 0.2, X + 650, Y + 80, [(t, 8.0)], 90)
for i in range(4): fig(t + 0.4 + i * 0.12, X - 500 + i * 180, Y + 380, 0.55)
t = S(6, "Das Forschungsteam", "Experiment nachgespielt", "Kamera fährt: eine Figur verteilt Umschläge an die Pendler", ("geschehen",), "schema")
X, Y = pan(6, 1, t)
fig(t, X - 650, Y + 450, 0.8, face="happy")
for i in range(3): umschlag(t + 0.4 + i * 0.3, X - 300 + i * 450, Y - 300, 0.8)
t = S(6, "Die einen sollen", "Zwei Wege" if False else "Live-Strich", "Umschlag 1 öffnet sich: REDEN, zwei Figuren mit Sprechblasen", ("geschehen",), "exakt")
label(b, t, "reden", X - 300, Y - 100, 64, RED); fig(t + 0.3, X - 400, Y + 450, 0.6, face="happy"); fig(t + 0.4, X - 200, Y + 450, 0.6, face="happy", hero=True); sprechblasen(t + 0.6, X - 380, Y + 120, 2, 140)
t = S(6, "Die anderen sollen", "Live-Strich", "Umschlag 2: ALLEIN, eine Figur sitzt still", ("geschehen",), "exakt")
label(b, t, "allein", X + 150, Y - 100, 64, INK); fig(t + 0.3, X + 150, Y + 450, 0.6, pose="sit")
t = S(6, "Eine dritte Gruppe", "Live-Strich", "Umschlag 3: WIE IMMER, eine Figur mit Handy", ("geschehen",), "exakt")
label(b, t, "wie immer", X + 600, Y - 100, 64, INK); fig(t + 0.3, X + 600, Y + 450, 0.6); phone(b, t + 0.5, X + 680, Y + 230, 0.4)
t = S(6, "Vorher hatten", "Blick in den Kopf", "Kamera fährt: Kopf mit Gedankenblase: REDEN = UNANGENEHM", ("erklaerung",), "schema")
X, Y = pan(6, 2, t)
head_profile(b, t - 0.2, X - 600, Y + 200, 250, INK, 10, 0.6); gedanke(t, X + 100, Y - 150, 900, 280, "reden = unangenehm", 70, INK, X - 500, Y + 50)
t = S(6, "Das Ergebnis war", "Mythos dreht sich um (`motion` flip)" if False else "Mythos durchstreichen", "UNANGENEHM wird rot durchgestrichen, darunter: UMGEKEHRT!", ("erklaerung",), "schema", "antwort:reden")
streich(t, X + 250, Y + 220, "unangenehm", 90, t + 0.5); label(b, t + 0.9, "umgekehrt!", X + 250, Y + 380, 90, RED)
t = S(6, "Wer geredet hatte", "Handgezeichnetes Diagramm", "Kamera fährt: zwei Balken: GEREDET höher als ALLEIN", ("vergleich",), "schema")
X, Y = pan(6, 3, t)
bars(b, X - 250, Y + 300, [(t + 0.3, 0.8, RED, "geredet"), (A(6, "die für sich"), 0.55, INK, "allein")], h=560, bw=220, gap=160, axis_t=t)
label(b, t + 0.5, "angenehme Fahrt (Schema)", X - 250, Y - 340, 64, INK); zug(t + 0.6, X + 600, Y + 330, 0.35, 3)
t = S(6, "Und wie viele", "Mitmach-Test", "Kamera fährt: Zugwaggon mit vielen Fenstern: WIE VIELE WOLLEN REDEN?", ("geschehen",), "schema", "frage:wieviele")
X, Y = pan(6, 4, t)
zug(t, X, Y + 300, 1.0, 5); label(b, t + 0.6, "Wie viele wollen reden?", X, Y - 300, 80, INK)
motion(6, "Die Pendler schätzten", "counter", {"label": "EPLEY & SCHROEDER 2014", "value": 46, "suffix": " %", "caption": "GESCHÄTZT: SO VIELE WOLLEN REDEN"}, 4.0,
       "Zahl zählt hoch und wird rot eingekreist: 46 % – GESCHÄTZT: SO VIELE WOLLEN REDEN", ("zahl",), "exakt", num="46 Prozent")
t = S(6, "Doch von denen", "Zahl in Handschrift", "In den Fenstern lächelnde Gesichter, groß: 0 ABGEWIESEN, rot eingekreist", ("zahl",), "exakt", "antwort:wieviele", num="0 abgewiesen")
for i in range(5): fig(t + i * 0.1, X - 520 + i * 230, Y + 100, 0.3, face="happy")
zahl2(t + 0.8, X + 450, Y - 120, "0 abgewiesen", 100)
t = S(6, "Später gingen", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2021/22 · Kardas, Kumar & Epley · 12 Experimente", ("person", "zeit"), "exakt", num="2021")
X, Y = pan(6, 5, t)
karteikarte(b, t, X - 450, Y - 200, "2021/22", "Kardas, Kumar & Epley", "12 Experimente")
t = S(6, "In zwölf Experimenten", "100 Figuren", "Rechts viele Mini-Figuren: über 1.800 Menschen", ("zahl",), "exakt", num="1800")
figuren(t, X + 420, Y - 150, 120, cols=15, dx=40, dy=78); label(b, t + 1.0, "über 1.800 Menschen", X + 420, Y + 220, 60, RED)
t = S(6, "Zum Beispiel", "Live-Strich", "Unten eine Sprechblase: WOFÜR BIST DU AM DANKBARSTEN?", ("geschehen",), "exakt")
bubble(b, t, X, Y + 380, 1100, 170, "Wofür bist du am dankbarsten?", 60)
motion(6, "Die Gespräche waren", "flip", {"teaser": "Tiefe Fragen …", "front": {"icon": "sad", "title": "peinlich?"}, "back": {"title": "weniger peinlich", "sub": "als erwartet – Interesse unterschätzt"}, "at": 1.6}, 4.4,
       "Notizzettel dreht sich: PEINLICH? – Rückseite rot: WENIGER PEINLICH ALS ERWARTET, INTERESSE UNTERSCHÄTZT", ("erklaerung",), "schema")
t = S(6, "Und die Menschen", "Pose wechselt", "Kamera fährt: zwei Figuren im tiefen Gespräch, beide lächeln, Herz dazwischen", ("gefuehl",), "schema")
X, Y = pan(6, 6, t)
fig(t, X - 300, Y + 470, 0.9, face="happy", hero=True); fig(t + 0.2, X + 300, Y + 470, 0.9, face="happy"); heart(b, t + 0.6, X, Y - 50, 1.2)
t = S(6, "Wir unterschätzen", "Live-Strich", "Darüber: WIR UNTERSCHÄTZEN, WIE GERN ANDERE REDEN", ("erklaerung",), "schema")
label(b, t, "Wir unterschätzen,", X, Y - 380, 70, INK); label(b, t + 0.5, "wie gern andere reden.", X, Y - 290, 70, RED)
t = S(6, "Doch es gibt", "Tagesuhr", "Kamera fährt: eine Uhr, ein Gespräch, ein rotes ENDE? am Rand", ("zeit",), "schema", "frage:ende")
X, Y = pan(6, 7, t)
clock(b, t, X - 450, Y - 80, 150); label(b, t + 0.3, "Ende?", X + 400, Y - 80, 140, RED)
t = S(6, "Und zwar ganz", "Live-Strich", "Ein Ausgang-Schild mit Tür", ("geschehen",), "schema")
door(b, t, X + 400, Y + 470)

# ===================== K7 Wann endet ein Gespräch? =====================
t = S(7, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2021 · Harvard University · Mastroianni u. a.", ("zeit", "ort", "person"), "exakt", num="2021")
X, Y = pan(7, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2021", "Harvard University", "Mastroianni u. a.")
t = S(7, "Adam Mastroianni", "100 Figuren", "Rechts 252 Mini-Figuren in Paaren: 252 FREMDE", ("zahl",), "exakt", num="252 Fremde")
figuren(t, X + 420, Y - 60, 252, cols=21, dx=34, dy=62); label(b, t + 1.2, "252 Fremde", X + 420, Y + 380, 70, RED)
t = S(7, "Sie dürfen", "Tagesuhr", "Kamera fährt: Uhr mit rotem Bereich bis 45 MINUTEN, Tür AUFHÖREN, WANN DU WILLST", ("zeit", "zahl"), "exakt", num="45 Minuten")
X, Y = pan(7, 1, t)
tagesuhr(b, t, X - 450, Y - 30, [(t, 0.0), (A(7, "höchstens"), 0.75)], 200, "max. 45 Min.")
door(b, t + 0.4, X + 450, Y + 470); label(b, t + 0.6, "Ende, wann du willst", X + 450, Y - 250, 60, INK)
t = S(7, "Danach fragt", "Blick in den Kopf", "Kamera fährt: zwei Köpfe, zwei Gedankenblasen: WANN WOLLTE ICH AUFHÖREN?", ("erklaerung",), "schema")
X, Y = pan(7, 2, t)
head_profile(b, t - 0.2, X - 650, Y + 250, 200, INK, 9, 0.5); gedanke(t, X - 250, Y - 200, 620, 220, "Wann wollte ich?", 56, INK, X - 600, Y + 100)
t = S(7, "Und wann", "Blick in den Kopf", "Zweite Blase rot: UND DER ANDERE?", ("erklaerung",), "schema", "frage:aufhoeren")
gedanke(t, X + 450, Y + 20, 620, 220, "Und der andere?", 56, RED)
t = S(7, "Das Ergebnis ist", "Mitmach-Test", "Darunter eine abgedeckte Karte: WIE OFT PASSTE ES? ???", ("geschehen",), "schema")
deckkarte(t, X + 300, Y + 380, "Wie oft passte es?", 720, 170)
motion(7, "Nur in knapp", "grid", {"label": "MASTROIANNI U. A. 2021", "n": 100, "icon": "person", "hot": 0, "hotN": 2, "value": 2, "suffix": " %", "caption": "KNAPP: BEIDE WOLLTEN GENAU DANN AUFHÖREN"}, 4.6,
       "Strichmännchen-Raster: 100 Figuren, knapp 2 rot – KNAPP 2 %: BEIDE WOLLTEN GENAU DANN AUFHÖREN", ("zahl",), "exakt", "antwort:aufhoeren", num="2 Prozent")
t = S(7, "In fast der", "Handgezeichnetes Diagramm", "Kamera fährt: ein Kreis, fast die Hälfte rot schraffiert: BEIDE WOLLTEN FRÜHER – 47 %", ("zahl", "vergleich"), "exakt", "antwort:ende", num="47 Prozent")
X, Y = pan(7, 3, t)
b.s(t, 0.6, circle(X - 350, Y + 50, 280, n=60), INK, 8)
b.many(t + 0.6, 0.4, [line(X - 350, Y + 50, X - 350, Y - 230, n=6), line(X - 350, Y + 50, X - 350 + 280 * math.sin(0.47 * 2 * math.pi), Y + 50 - 280 * math.cos(0.47 * 2 * math.pi), n=6)], RED, 7)
b.s(t + 1.0, 0.8, arc(X - 350, Y + 50, 260, -math.pi / 2, -math.pi / 2 + 0.47 * 2 * math.pi, n=40), RED, 22)
b.txt(t + 1.3, 0.3, "47 %", X - 230, Y + 80, 90, RED)
label(b, t + 1.0, "fast die Hälfte:", X + 400, Y - 150, 64, INK); label(b, t + 1.3, "beide wollten früher", X + 400, Y - 60, 64, RED)
t = S(7, "und trotzdem lief", "Pose wechselt", "Zwei Figuren reden weiter, beide schauen heimlich auf die Uhr", ("geschehen",), "schema")
fig(t, X + 200, Y + 470, 0.6, face="worried"); fig(t + 0.1, X + 600, Y + 470, 0.6, face="worried", hero=True); clock(b, t + 0.5, X + 400, Y + 160, 50)
t = S(7, "Und die Schätzungen", "Handgezeichnetes Diagramm", "Kamera fährt: Zielscheibe, Pfeile weit daneben: IM SCHNITT 64 % DANEBEN (GEMESSEN AN DER GESPRÄCHSDAUER)", ("zahl",), "exakt", num="64 Prozent")
X, Y = pan(7, 4, t)
for r in (220, 150, 80): b.s(t + (220 - r) / 400, 0.3, circle(X - 350, Y + 50, r, n=40), INK, 7)
for i, (dx_, dy_) in enumerate(((260, -180), (-280, 190), (230, 230))): arrow(b, t + 0.6 + i * 0.25, X - 350 + dx_ * 1.8, Y + 50 + dy_ * 1.8, X - 350 + dx_, Y + 50 + dy_, RED, 6)
label(b, t + 1.0, "64 % daneben", X + 450, Y - 50, 80, RED); label(b, t + 1.4, "(gemessen an der Gesprächsdauer)", X + 450, Y + 50, 46, GREY)
t = S(7, "Das zeigt etwas", "Blick in den Kopf", "Kamera fährt: ein Kopf mit verschlossener Tür davor", ("erklaerung",), "schema")
X, Y = pan(7, 5, t)
head_profile(b, t - 0.2, X - 550, Y + 200, 280, INK, 10, 0.6); door(b, t + 0.5, X - 80, Y + 470)
t = S(7, "Wir raten", "Live-Strich", "Rechts: WIR RATEN, ein Würfel", ("erklaerung",), "schema")
label(b, t, "Wir raten.", X + 350, Y - 250, 90, INK)
b.many(t + 0.3, 0.4, [rect(X + 250, Y - 50, 200, 200), circle(X + 300, Y, 12, n=8), circle(X + 350, Y + 50, 12, n=8), circle(X + 400, Y + 100, 12, n=8)], INK, 7)
t = S(7, "Und genau wie", "Live-Strich", "Darunter rot: OFT FALSCH – WIE BEIM LIKING GAP", ("erklaerung",), "schema")
label(b, t + 0.4, "oft falsch", X + 350, Y + 300, 80, RED)
t = S(7, "Es gibt noch", "Studien-Karteikarte", "Kamera fährt: eine verdeckte Karteikarte LETZTE STUDIE", ("erklaerung",), "schema", "frage:schwaeche")
X, Y = pan(7, 6, t)
deckkarte(t, X - 200, Y - 150, "letzte Studie", 700, 240)
t = S(7, "Wie wirkt es", "Pose wechselt", "Die Hauptfigur hebt zögernd die Hand: SCHWÄCHE ZEIGEN?", ("gefuehl",), "schema")
hero(t, X + 500, Y + 470, 0.9, face="worried", pose="arms_up"); label(b, t + 0.4, "Schwäche zeigen?", X - 200, Y + 250, 80, RED)

# ===================== K8 Was du tun kannst =====================
t = S(8, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2018 · Universität Mannheim · Bruk, Scholl, Bless", ("zeit", "ort", "person"), "exakt", num="2018")
X, Y = pan(8, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 170, "2018", "Universität Mannheim", "Bruk u. a.")
pin(b, A(8, "Universität Mannheim"), X + 450, Y - 120, "Mannheim", RED, 60)
t = S(8, "Anna Bruk", "Experiment nachgespielt", "Unten drei Situationskarten werden gezeichnet", ("geschehen",), "schema")
for i in range(3): b.s(t + 0.2 + i * 0.15, 0.3, rect(X - 750 + i * 520, Y + 180, 440, 260), INK, 7)
t = S(8, "Einen Fehler", "Live-Strich", "Karte 1: FEHLER ZUGEBEN", ("geschehen",), "schema")
label(b, t, "Fehler zugeben", X - 530, Y + 330, 52, INK)
t = S(8, "Als Erster", "Live-Strich", "Karte 2: GEFÜHLE GESTEHEN mit Herz", ("geschehen",), "schema")
label(b, t, "Gefühle gestehen", X - 10, Y + 330, 52, INK); herz_klein(t + 0.3, X - 10, Y + 240, 0.5)
t = S(8, "Vor einer Jury", "Live-Strich", "Karte 3: VOR JURY SINGEN mit Notenzeichen", ("geschehen",), "schema")
label(b, t, "vor Jury singen", X + 510, Y + 330, 52, INK); notes(b, t + 0.3, X + 510, Y + 240, 3, INK)
t = S(8, "Das Muster", "Zwei Wege", "Kamera fährt: Board teilt sich: links ICH: SCHWÄCHE, rechts ANDERE: MUT", ("vergleich",), "schema")
X, Y = pan(8, 1, t)
zwei_wege(b, t, X, Y, "bei mir selbst", "bei anderen", 820, 80)
label(b, A(8, "sah eher Schwäche"), "Schwäche", X - 450, Y + 50, 100, INK); hero(A(8, "sah eher Schwäche"), X - 450, Y + 450, 0.6, face="sad")
t = S(8, "Wer dieselbe", "Pose wechselt", "Rechts erscheint MUT in Rot, die Figur steht aufrecht", ("vergleich",), "schema", "antwort:schwaeche")
label(b, A(8, "sah eher Mut"), "Mut", X + 450, Y + 50, 130, RED); fig(A(8, "sah eher Mut"), X + 450, Y + 450, 0.6, face="happy", pose="arms_up")
t = S(8, "Die Forscher nennen", "Schlüsselwort erscheint", "Kamera fährt: BEAUTIFUL-MESS-EFFEKT groß, darunter DAS SCHÖNE DURCHEINANDER", ("erklaerung",), "schema")
X, Y = pan(8, 2, t)
schluesselwort(b, t + 0.4, X, Y - 250, "Beautiful-Mess-Effekt", 120, INK); label(b, A(8, "Das schöne"), "das schöne Durcheinander", X, Y - 60, 80, RED)
b.s(A(8, "Das schöne") + 0.6, 1.0, spiral(X, Y + 260, 140, turns=3.0), GREY, 6)
t = S(8, "Was heißt das", "Mitmach-Test", "Kamera fährt: zurück zu den drei Kästchen 1 2 3 vom Anfang: WAS HEISST DAS FÜR DICH?", ("erklaerung",), "schema")
X, Y = pan(8, 3, t)
label(b, t, "Was heißt das für dich?", X, Y - 330, 90, INK)
for i in range(3):
    b.s(t + 0.4 + i * 0.15, 0.3, rect(X - 480 + i * 480 - 70, Y - 120, 140, 140), INK, 8); b.txt(t + 0.5 + i * 0.15, 0.2, str(i + 1), X - 480 + i * 480, Y + 100, 70, GREY)
t = S(8, "Hier sind drei", "Zahl in Handschrift", "Darunter: 3 WEGE, die zur Forschung passen", ("zahl",), "exakt", num="3 Wege")
label(b, t + 0.2, "3 Wege, die zur Forschung passen", X, Y + 300, 70, RED)
t = S(8, "Erstens", "Zahl in Handschrift", "Kästchen 1 wird rot abgehakt: LÜCKE EINRECHNEN", ("erklaerung",), "schema")
b.s(t, 0.25, poly((X - 530, Y - 50), (X - 490, Y), (X - 400, Y - 110), n=5), RED, 12); b.snd("pop_klein.wav", t + 0.1, 0.3)
label(b, t + 0.4, "Lücke einrechnen", X - 480, Y + 200, 52, RED)
t = S(8, "Wenn du nach", "Handgezeichnetes Diagramm", "Kamera fährt: Skala: DEIN GEFÜHL steht bei MITTELMÄSSIG, ein roter Pfeil schiebt ihn höher: EHER BESSER", ("vergleich",), "schema")
X, Y = pan(8, 4, t)
skala7(t, X, Y + 50, 1400, [(t + 0.4, 4.0, INK, "mittelmäßig?"), (A(8, "dann lief"), 5.0, RED, "eher besser")], 56)
t = S(8, "Allein das zu", "Live-Strich", "Darunter eine Glühbirne: WISSEN HILFT", ("erklaerung",), "schema")
bulb(b, t, X - 400, Y + 330, INK); label(b, t + 0.3, "Wissen hilft", X + 50, Y + 370, 70, RED)
t = S(8, "In einem Versuch", "Experiment nachgespielt", "Kamera fährt: Karteikarte SAVITSKY & GILOVICH 2003, daneben eine Rednerin am Pult", ("person", "zeit"), "exakt", num="2003")
X, Y = pan(8, 5, t)
karteikarte(b, t, X - 450, Y - 200, "2003", "Savitsky & Gilovich", "Reden halten")
pult(t + 0.3, X + 450, Y + 470, 0.9); fig(t + 0.5, X + 200, Y + 470, 0.8, face="worried")
t = S(8, "Wer vorher von", "Pose wechselt", "Die Rednerin wird ruhiger: Publikum-Figuren mit Haken: ENTSPANNTER, BESSERE REDE", ("vergleich",), "schema")
fig(t + 0.2, X - 200, Y + 470, 0.5, pose="sit", face="happy"); fig(t + 0.3, X - 500, Y + 470, 0.5, pose="sit", face="happy")
t = S(8, "entspannter", "Live-Strich", "Roter Haken über dem Publikum: ENTSPANNTER", ("vergleich",), "schema")
check(b, t, X + 730, Y - 160, 0.7, RED); label(b, t, "entspannter", X + 730, Y - 30, 56, RED)
t = S(8, "und auch die Rede", "Live-Strich", "Darunter rot: BESSERE REDE", ("vergleich",), "schema")
label(b, t + 0.3, "bessere Rede", X + 730, Y + 60, 56, RED)
t = S(8, "Zweitens", "Zahl in Handschrift", "Kamera fährt: Kästchen 2 wird abgehakt: SCHEINWERFER NACH AUSSEN", ("erklaerung",), "schema")
X, Y = v.P(8, 3); v.go(t - 0.4, X, Y, 1.0, d=0.6, sound=False)
b.s(t + 0.3, 0.25, poly((X - 50, Y - 50), (X - 10, Y), (X + 80, Y - 110), n=5), RED, 12); b.snd("pop_klein.wav", t + 0.4, 0.3)
label(b, t + 0.6, "Scheinwerfer nach außen", X, Y + 200, 52, RED)
t = S(8, "Stell Fragen", "Metapher verwandelt sich", "Kamera fährt: der Scheinwerfer dreht sich vom Ich weg auf das Gegenüber, das lächelt und nickt", ("erklaerung",), "schema")
X, Y = pan(8, 6, t)
hero(t, X - 500, Y + 470, 0.9, face="happy"); scheinwerfer(t + 0.3, X - 100, Y - 380, X + 400, Y + 470, 300); fig(t + 0.6, X + 400, Y + 470, 0.9, face="happy")
bubble(b, A(8, "hör zu"), X - 350, Y - 120, 300, 130, "Und du?", 52)
t = S(8, "Die Signale sind", "Live-Strich", "Kleine Herzen fliegen jetzt bis zur Hauptfigur", ("gefuehl",), "schema")
for i in range(3): heart(b, t + i * 0.3, X + 200 - i * 220, Y + 30, 0.6)
t = S(8, "Drittens", "Zahl in Handschrift", "Kamera fährt: Kästchen 3 wird abgehakt: SCHÖNES DURCHEINANDER", ("erklaerung",), "schema")
X, Y = v.P(8, 3); v.go(t - 0.4, X, Y, 1.0, d=0.6, sound=False)
b.s(t + 0.3, 0.25, poly((X + 430, Y - 50), (X + 470, Y), (X + 560, Y - 110), n=5), RED, 12); b.snd("pop_klein.wav", t + 0.4, 0.3)
label(b, t + 0.6, "schönes Durcheinander", X + 480, Y + 200, 52, RED)
motion(8, "Sich verletzlich", "flip", {"teaser": "Ich zeige eine Schwäche …", "front": {"icon": "sad", "title": "peinlich?"}, "back": {"title": "eher mutig", "sub": "so sehen es die anderen"}, "at": 1.6}, 4.4,
       "Notizzettel dreht sich: PEINLICH? – Rückseite rot: EHER MUTIG, SO SEHEN ES DIE ANDEREN", ("erklaerung",), "schema")
t = S(8, "Und noch ein", "Live-Strich", "Kamera fährt: ein Herz und ein Telefon: HILFE HOLEN IST STÄRKE", ("erklaerung",), "schema")
X, Y = pan(8, 7, t)
heart(b, t, X - 450, Y - 50, 1.6); phone(b, t + 0.4, X - 100, Y, 0.9)
t = S(8, "sprich mit einer", "Live-Strich", "Daneben: ÄRZTIN, ARZT ODER PSYCHOTHERAPEUTIN", ("erklaerung",), "schema")
label(b, t, "Ärztin, Arzt oder", X + 450, Y - 100, 64, INK); label(b, t + 0.6, "Psychotherapeutin", X + 450, Y - 10, 64, INK)
t = S(8, "Das ist kein", "Mythos durchstreichen", "SCHWÄCHE wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 450, Y + 250, "Schwäche", 90, A(8, "Schwäche", 2) if False else t + 1.0)

# ===================== K9 Schluss =====================
t = S(9, "Erinnerst du dich", "Hauptfigur (blaue Locke, oranger Schal)", "Rückkehr zum Hook: die Hauptfigur auf dem Sofa, Grübel-Blase WAR ICH KOMISCH?", ("geschehen",), "schema")
X, Y = pan(9, 0, t)
hookbild(t, X, Y, "War ich komisch?", "worried", INK)
t = S(9, "Das Gespräch mit", "Gedankenschleife", "Die alten Grübel-Fragen erscheinen grau: DER WITZ? ZU VIEL GEREDET?", ("gefuehl",), "schema")
label(b, t + 0.3, "der Witz?", X + 700, Y + 60, 56, GREY); label(b, t + 0.8, "zu viel geredet?", X + 680, Y + 150, 56, GREY)
t = S(9, "Jetzt weißt du", "Mythos durchstreichen", "Die Grübel-Blase wird rot durchgestrichen", ("erklaerung",), "schema", "antwort:warum")
b.s(t + 0.3, 0.3, line(X - 50, Y - 120, X + 550, Y - 190, n=10), RED, 11); b.snd("gs_paper.wav", t + 0.3, 0.3)
t = S(9, "Wahrscheinlich fand", "Pose wechselt", "Neue Blase rot: SIE FAND DICH NETTER, die Hauptfigur lächelt", ("gefuehl",), "schema", "antwort:komisch")
gedanke(t, X + 250, Y + 330, 760, 160, "Sie fand dich netter.", 64, RED); treffer(t + 0.6, 0.4)
t = S(9, "Und vielleicht sitzt", "Zwei Wege", "Kamera fährt: rechts die Kollegin auf ihrem eigenen Sofa mit derselben Blase", ("geschehen",), "schema")
X, Y = pan(9, 1, t)
sofa(t, X + 350, Y + 420, 0.75); fig(t + 0.3, X + 330, Y + 380, 0.75, pose="sit", face="worried")
gedanke(t + 0.6, X - 300, Y - 150, 700, 260, "War ich komisch?", 64, INK, X + 300, Y + 120)
t = S(9, "Jetzt bist du", "Mitmach-Test", "Kamera fährt: ein großes Kommentarfeld wird gezeichnet, darin die Frage", ("geschehen",), "schema")
X, Y = pan(9, 2, t)
comment_box(b, t, X, Y - 80)
label(b, A(9, "Wann hast du"), "Wann dachtest du: War ich komisch?", X, Y - 120, 46, INK)
t = S(9, "Und hat sich", "Live-Strich", "Im Kommentarfeld rot: UND WAR AM ENDE ALLES GUT?", ("geschehen",), "schema")
label(b, t, "Und war am Ende alles gut?", X, Y - 40, 48, RED)
t = S(9, "Schreib es in", "Pose wechselt", "Die Hauptfigur tippt auf einem Handy: IN DIE KOMMENTARE", ("geschehen",), "schema")
hero(t, X - 650, Y + 470, 0.8, face="happy"); phone(b, t + 0.3, X - 480, Y + 250, 0.6); label(b, t + 0.4, "in die Kommentare", X + 200, Y + 360, 64, INK)
t = S(9, "Und wenn du mehr", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: DENKMUSTER-Schriftzug, Hauptfigur jubelt, eine Glocke wird gezeichnet", ("geschehen",), "exakt")
X, Y = pan(9, 3, t)
b.txt(A(9, "Abonniere"), 0.8, "Denkmuster", X, Y - 250, 170, INK); b.txt(A(9, "Abonniere") + 0.5, 0.3, "abonnieren", X, Y - 120, 80, INK)
tt = A(9, "Glocke"); bell(b, tt, X + 520, Y + 150); b.snd("pop.wav", tt + 0.4, 0.4)
fig(t + 0.3, X - 450, Y + 450, 1.0, hero=True, face="happy", pose="arms_up")
label(b, t + 0.2, "warum Menschen tun, was sie tun", X, Y + 20, 60, GREY)
S(9, "Abonniere", "Schlüsselwort erscheint", "DENKMUSTER wird groß geschrieben, darunter ABONNIEREN", ("geschehen",), "exakt")
t = S(9, "Dann verpasst", "Live-Strich", "Glocke wackelt, kleine Striche um die Glocke", ("geschehen",), "schema")
for i in range(3): b.s(t + i * 0.1, 0.12, line(X + 620 + i * 20, Y + 40 - i * 40, X + 680 + i * 20, Y + 10 - i * 40, n=3), RED, 6)
t = S(9, "Bis zum", "Board-Panorama", "Kamera fährt weit zurück: das ganze Schluss-Board als ein Bild", ("gefuehl",), "stimmung")
v.go(t, v.P(9, 1)[0] + 500, v.P(9, 1)[1], 0.32, d=2.5, sound=False); b.snd("klang.wav", t + 2.0, 0.15)

# ---------------- Bild-Drehbuch aus den Einstellungen ----------------
def drehbuch():
    shots = sorted(SHOTS, key=lambda s: s["t"])
    for k, ttl in enumerate(TITLES):
        if ttl: shots.append(dict(t=v.CT[k] + 0.3, k=k, animation="Schlüsselwort erscheint", zeigt=f"Kapitelkarte {k}: Nummer im Kreis, Titel „{ttl}“ wird geschrieben und rot unterstrichen",
                                  inhalt=["erklaerung"], genauigkeit="schema", neugier="", num="", satz=f"(Kapitelkarte) {ttl}"))
    shots.sort(key=lambda s: s["t"])
    allw = [(v.VSTART[i] + w["s"], w["w"]) for i, d in enumerate(v.words) for w in d["words"]]
    out = []
    for i, s in enumerate(shots):
        t1 = shots[i + 1]["t"] if i + 1 < len(shots) else v.TOTAL
        satz = s.get("satz") or " ".join(w for tw, w in allw if s["t"] - 0.05 <= tw < t1 - 0.05)
        if s["num"]: satz += f" [{s['num']}]"
        out.append(dict(satz=satz, sek=round(t1 - s["t"], 2), zeigt=s["zeigt"], animation=s["animation"], inhalt=s["inhalt"],
                        genauigkeit=s["genauigkeit"], neugier=s["neugier"], kapitel=s["k"]))
    json.dump(out, open(os.path.join(v.dir, "bilddrehbuch.json"), "w"), ensure_ascii=False, indent=1)
    print("bilddrehbuch.json:", len(out), "Einstellungen")

if __name__ == "__main__":
    if "--check" in sys.argv:
        print("FEHLEND:", v.missing, "TOTAL", round(v.TOTAL, 1)); sys.exit(0)
    if "--drehbuch" in sys.argv:
        drehbuch(); sys.exit(0)
    MO.build(v.dir)
    v.render()
