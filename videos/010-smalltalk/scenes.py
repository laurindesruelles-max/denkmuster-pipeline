"""Denkmuster 010 – Warum wir Smalltalk machen, obwohl wir tiefe Gespräche lieber mögen.
Szenen mit engine/kit.py + engine/bausteine.py (ein Satz = ein Bild, Wortzeiten aus vo/k*.json).
Jede Einstellung wird mit S(...) gesetzt – daraus entsteht bilddrehbuch.json (python3 scenes.py --drehbuch).
Sounds: assets/sfx + Laurins Goldsmith-Sounds als gs_*.wav (DM_SFX=/home/claude/dm_sfx, siehe INFO.md); Zug-Atmo nur in master.py."""
import os, sys, math, json
import cairo
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_, "..", "..", "engine"))
from kit import *
from bausteine import *

TITLES = [None, "Worte ohne Inhalt", "Das Mikrofon in der Tasche", "Zehn Minuten mit Fremden", "Wetter gegen Tränen",
          "Der Fehler im Kopf", "Die Angst vor dem ersten Satz", "Die Ehrenrettung des Smalltalks", "Eine Stufe tiefer", None]
v = Video(__file__, titles=TITLES, music_plan=[1, 4, 3, 2, 3, 1, 2, 4, 2, 5], hook_music_from=6.0)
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

# ---------- Zeichnungen (aus 008 übernommen) ----------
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




# ---------- Zeichnungen dieses Videos ----------
def kaestchen(t, x, y, n, dx=110, sz=80, col=INK):
    for i in range(n): b.s(t + i * 0.05, 0.12, rect(x - (n - 1) * dx / 2 + i * dx - sz / 2, y - sz / 2, sz, sz), col, 6)

def bahnsteig(t, x, y, w=1500):
    """Bahnsteig mit Dach und Schild BAHNHOF (Boden y)."""
    gleis(t, x, y, w)
    b.many(t + 0.3, 0.5, [line(x - w / 2 + 100, y - 520, x + w / 2 - 100, y - 520, n=16), line(x - w / 2 + 160, y - 520, x - w / 2 + 160, y, n=6),
                          line(x + w / 2 - 160, y - 520, x + w / 2 - 160, y, n=6)], INK, 8)
    b.s(t + 0.7, 0.3, rect(x - 150, y - 480, 300, 80), INK, 6); b.txt(t + 0.9, 0.3, "Bahnhof", x, y - 422, 54, INK)

def haekchen(t, x, y, s=1.0, col=RED):
    b.s(t, 0.25, poly((x - 30 * s, y), (x - 8 * s, y + 25 * s), (x + 35 * s, y - 35 * s), n=5), col, 10)

def kreuz(t, x, y, s=1.0, col=RED):
    b.many(t, 0.25, [line(x - 25 * s, y - 25 * s, x + 25 * s, y + 25 * s, n=3), line(x + 25 * s, y - 25 * s, x - 25 * s, y + 25 * s, n=3)], col, 9)

def becher(t, x, y, s=1.0):
    b.many(t, 0.4, [poly((x - 50 * s, y - 120 * s), (x - 40 * s, y), (x + 40 * s, y), (x + 50 * s, y - 120 * s), n=4), arc(x + 55 * s, y - 70 * s, 30 * s, -1.4, 1.4, n=10)], INK, 7)
    for i in range(3): b.s(t + 0.4 + i * 0.1, 0.2, bez((x - 20 * s + i * 20 * s, y - 140 * s), (x - 35 * s + i * 20 * s, y - 170 * s), (x - 5 * s + i * 20 * s, y - 190 * s), (x - 20 * s + i * 20 * s, y - 220 * s), n=8), GREY, 4)

def gleich(t, x, y, col=INK):
    b.many(t, 0.2, [line(x - 40, y - 15, x + 40, y - 15, n=3), line(x - 40, y + 15, x + 40, y + 15, n=3)], col, 9)

REGEN_T = []

def kaffeemaschine(t, x, y, s=1.0):
    """Kaffeemaschine auf der Arbeitsplatte (Unterkante y)."""
    b.many(t, 0.5, [rect(x - 110 * s, y - 300 * s, 220 * s, 300 * s), rect(x - 80 * s, y - 270 * s, 160 * s, 70 * s),
                    line(x - 70 * s, y - 120 * s, x + 70 * s, y - 120 * s, n=5)], INK, 8)
    b.s(t + 0.4, 0.2, rect(x - 40 * s, y - 100 * s, 80 * s, 90 * s), GREY, 6)

def kueche(t, x, y, w=1500):
    """Kaffeeküche: Arbeitsplatte, Hängeschrank, Kaffeemaschine, Fenster (Boden y)."""
    b.many(t, 0.6, [line(x - w / 2, y - 320, x + w / 2 - 700, y - 320, n=14), line(x - w / 2, y - 300, x + w / 2 - 700, y - 300, n=14),
                    line(x - w / 2 + 40, y - 300, x - w / 2 + 40, y, n=5), line(x + w / 2 - 740, y - 300, x + w / 2 - 740, y, n=5)], INK, 7)
    b.many(t + 0.3, 0.5, [rect(x - w / 2 + 20, y - 900, 560, 220), line(x - w / 2 + 300, y - 900, x - w / 2 + 300, y - 680, n=5)], GREY, 6)
    kaffeemaschine(t + 0.5, x - w / 2 + 180, y - 320, 0.8)
    becher(t + 0.7, x - w / 2 + 420, y - 320, 0.7)
    b.s(t + 0.5, 0.4, line(x - 900, y + 20, x + 900, y + 20, n=20), GREY, 5)

def wetter(t, x, y, s=1.0, col=INK):
    """Sonne mit Wolke davor (Wetter-Symbol)."""
    b.s(t, 0.35, circle(x - 35 * s, y - 35 * s, 45 * s, n=24), col, 7)
    for i in range(7):
        a = -2.9 + i * 0.42
        b.s(t + 0.3 + i * 0.03, 0.06, line(x - 35 * s + 60 * s * math.cos(a), y - 35 * s + 60 * s * math.sin(a), x - 35 * s + 85 * s * math.cos(a), y - 35 * s + 85 * s * math.sin(a), n=2), col, 5)
    cloud(b, t + 0.4, x + 25 * s, y + 20 * s, 0.85 * s, col)

def insel(t, x, y, s=1.0):
    """Insel mit Palme im Meer."""
    b.s(t, 0.5, arc(x, y + 40 * s, 260 * s, math.pi, 2 * math.pi, n=30, ry=90 * s), INK, 8)
    b.s(t + 0.4, 0.3, bez((x + 20 * s, y - 40 * s), (x + 10 * s, y - 160 * s), (x - 30 * s, y - 260 * s), (x - 20 * s, y - 330 * s), n=12), INK, 8)
    for a in (-2.6, -1.9, -1.2, -0.5):
        b.s(t + 0.7, 0.15, bez((x - 20 * s, y - 330 * s), (x - 20 * s + 80 * s * math.cos(a), y - 330 * s + 60 * s * math.sin(a) - 30 * s),
                              (x - 20 * s + 140 * s * math.cos(a), y - 330 * s + 120 * s * math.sin(a)), (x - 20 * s + 170 * s * math.cos(a), y - 330 * s + 170 * s * math.sin(a) + 40 * s), n=10), INK, 7)
    for i in range(3): wave(b, t + 0.3 + i * 0.1, x - 450 * s + i * 300 * s, y + 90 * s + (i % 2) * 40 * s, 220 * s, 14 * s, 2, GREY)

def rekorder(t, x, y, s=1.0):
    """Kleines Aufnahmegerät mit Mikrofon-Gitter und rotem Aufnahme-Punkt."""
    b.many(t, 0.4, [rect(x - 70 * s, y - 120 * s, 140 * s, 240 * s), circle(x, y - 50 * s, 45 * s, n=20)], INK, 8)
    for i in range(3): b.s(t + 0.35 + i * 0.04, 0.08, line(x - 30 * s, y - 70 * s + i * 20 * s, x + 30 * s, y - 70 * s + i * 20 * s, n=3), GREY, 4)
    b.s(t + 0.5, 0.12, circle(x - 35 * s, y + 70 * s, 12 * s, n=10), RED, 9)

def schnipsel(t, x, y, n=24, cols=8, dx=150, dy=90):
    for i in range(n):
        xx = x - (cols - 1) * dx / 2 + (i % cols) * dx; yy = y + (i // cols) * dy
        wave(b, t + i * 0.04, xx - 55, yy, 110, 18, 2, INK if i % 3 else RED, dur=0.2)

def kopfhoerer(t, x, y, s=1.0):
    b.many(t, 0.5, [arc(x, y, 90 * s, math.pi, 2 * math.pi, n=20), rect(x - 110 * s, y - 10 * s, 40 * s, 70 * s), rect(x + 70 * s, y - 10 * s, 40 * s, 70 * s)], INK, 8)

def karte_frage(t, x, y, txt, w=620, h=150, col=INK, size=44, rot=0.0):
    b.s(t, 0.35, rect(x - w / 2, y - h / 2, w, h), col, 7)
    b.txt(t + 0.25, max(0.35, 0.03 * len(txt)), txt, x, y + size * 0.3, size, col, rot=rot)

def kuerbis(t, x, y):
    b.many(t, 0.4, [circle(x, y, 70, ry=55, n=24), arc(x, y, 30, -1.6, 1.6, n=10, ry=55), line(x, y - 55, x + 10, y - 85, n=3)], INK, 7)

def fernseher(t, x, y):
    b.many(t, 0.4, [rect(x - 90, y - 60, 180, 120), line(x - 30, y + 60, x - 50, y + 90, n=2), line(x + 30, y + 60, x + 50, y + 90, n=2)], INK, 7)

def traene(t, x, y, s=1.0, col=INK):
    b.s(t, 0.3, poly((x, y - 40 * s), (x + 25 * s, y), (x + 20 * s, y + 25 * s), (x, y + 35 * s), (x - 20 * s, y + 25 * s), (x - 25 * s, y), closed=True, n=4), col, 7)

def waage(t, x, y, keys, l1="flach", l2="tief", w=700):
    """Waage: Balken kippt nach keys [(t, winkel)]; links/rechts Schalen mit Beschriftung."""
    b.many(t, 0.5, [poly((x - 80, y + 320), (x, y + 20), (x + 80, y + 320), closed=True, n=4), line(x - 200, y + 320, x + 200, y + 320, n=6)], INK, 8)
    def fn(ctx, tt, t=t, keys=keys):
        if tt < t + 0.4: return
        a = 0.0
        for i, (tk, ak) in enumerate(keys):
            if tt >= tk: a0 = keys[i - 1][1] if i else 0.0; a = a0 + (ak - a0) * ease(prog(tt, tk, tk + 1.0))
        ca, sa = math.cos(a), math.sin(a)
        ctx.set_source_rgba(*INK); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x - w / 2 * ca, y - w / 2 * sa); ctx.line_to(x + w / 2 * ca, y + w / 2 * sa); ctx.stroke()
        for sgn, lb in ((-1, l1), (1, l2)):
            px, py = x + sgn * w / 2 * ca, y + sgn * w / 2 * sa
            ctx.move_to(px, py); ctx.line_to(px - 70, py + 120); ctx.move_to(px, py); ctx.line_to(px + 70, py + 120); ctx.stroke()
            ctx.move_to(px - 110, py + 120); ctx.line_to(px + 110, py + 120); ctx.stroke()
            dtext(ctx, lb, px, py + 200, 64, RED if lb == l2 else INK)
    b.dyn.append(fn)

def bruecke(t, x, y, w=900):
    b.many(t, 0.7, [arc(x, y, w / 2, math.pi, 2 * math.pi, n=30, ry=200), line(x - w / 2, y, x + w / 2, y, n=14)], INK, 8)
    for i in range(1, 8): b.s(t + 0.5 + i * 0.04, 0.08, line(x - w / 2 + i * w / 8, y, x - w / 2 + i * w / 8, y - 200 * math.sin(math.pi * i / 8), n=3), GREY, 5)

def haende(t, x, y):
    """Händedruck: zwei Arme treffen sich."""
    b.many(t, 0.5, [line(x - 360, y + 60, x - 60, y, n=8), line(x - 360, y + 120, x - 60, y + 60, n=8), line(x + 360, y + 60, x + 60, y, n=8), line(x + 360, y + 120, x + 60, y + 60, n=8)], INK, 8)
    b.s(t + 0.5, 0.3, circle(x, y + 30, 80, ry=50, n=24), INK, 8)
    for i in range(3): b.s(t + 0.7 + i * 0.05, 0.08, line(x - 40 + i * 30, y - 5, x - 30 + i * 30, y + 65, n=3), GREY, 4)

def werkzeug(t, x, y, s=1.0):
    """Schraubenschlüssel."""
    b.many(t, 0.5, [line(x - 150 * s, y + 150 * s, x + 80 * s, y - 80 * s, n=8), line(x - 120 * s, y + 180 * s, x + 110 * s, y - 50 * s, n=8),
                    arc(x + 120 * s, y - 120 * s, 70 * s, 2.0, 5.6, n=16)], INK, 8)

def kravatte(t, x, y, s=1.0):
    b.s(t, 0.2, poly((x, y), (x - 12 * s, y + 15 * s), (x, y + 60 * s), (x + 12 * s, y + 15 * s), closed=True, n=3), INK, 5)

def treppe(t, x, y, n=3, w=260, h=120, labels=None):
    for i in range(n):
        b.s(t + i * 0.25, 0.3, poly((x + i * w, y - i * h), (x + i * w, y - (i + 1) * h), (x + (i + 1) * w, y - (i + 1) * h), n=4), INK, 8)
        if labels: b.txt(t + i * 0.25 + 0.2, 0.3, labels[i], x + i * w + w / 2, y - (i + 1) * h - 30, 56, RED)

def buch_klein(t, x, y, s=0.4):
    b.many(t, 0.4, [rect(x - 150 * s, y - 200 * s, 300 * s, 400 * s), line(x - 120 * s, y - 200 * s, x - 120 * s, y + 200 * s, n=6)], INK, 7)
    for i in range(3): b.s(t + 0.4 + i * 0.05, 0.08, line(x - 80 * s, y - 100 * s + i * 60 * s, x + 110 * s, y - 100 * s + i * 60 * s, n=4), GREY, 4)

ZUG_T = []
def zug_ton(t):
    """Leise Zug-Atmo unter der Pendler-Szene: wird erst in master.py eingemischt (nach Gemini-Casting)."""
    ZUG_T.append(t)

# ===================== K0 Hook =====================
X, Y = v.P(0, 0)
t = S(0, "Montagmorgen", "Hauptfigur (blaue Locke, oranger Schal)", "Kaffeeküche: Arbeitsplatte, Kaffeemaschine, die Hauptfigur mit Becher; Kalenderblatt MONTAG", ("ort", "zeit"), "exakt")
kueche(t - 0.2, X, Y + 450); hero(t + 0.3, X - 150, Y + 450, 1.0, face="neutral")
kalender(t + 0.5, X + 80, Y - 400, 240, 200, "Montag")
t = S(0, "Deine Kollegin", "Figur bewegt sich", "Eine Kollegin läuft von rechts herein", ("geschehen",), "exakt")
walker(b, t, t + 1.4, X + 1000, X + 420, Y + 450, 1.0, hide=t + 1.4); fig(t + 1.4, X + 420, Y + 450, 1.0, face="happy")
t = S(0, "Und, wie war", "Live-Strich", "Sprechblase der Kollegin: WIE WAR DEIN WOCHENENDE?", ("geschehen",), "exakt")
bubble(b, t, X + 560, Y - 300, 560, 150, "Wie war dein Wochenende?", 46, INK, tail=(-1, 1))
t = S(0, "Gut. Und", "Live-Strich", "Sprechblase der Hauptfigur: GUT. UND DEINS?", ("geschehen",), "exakt")
bubble(b, t, X - 380, Y - 150, 420, 140, "Gut. Und deins?", 48, INK, tail=(1, 1))
t = S(0, "Auch gut", "Live-Strich", "Kleine Sprechblase der Kollegin: AUCH GUT.", ("geschehen",), "exakt")
bubble(b, t, X + 560, Y - 80, 300, 110, "Auch gut.", 46, GREY, tail=(-1, 1))
t = S(0, "Dann redet", "Live-Strich", "Zwischen beiden erscheint ein Wetter-Symbol (Sonne mit Wolke)", ("geschehen",), "schema")
wetter(t, X + 130, Y - 150, 0.9)
t = S(0, "Stille", "Live-Strich", "Grau geschrieben: STILLE … – beide schauen in ihren Becher", ("gefuehl",), "stimmung")
b.txt(t, 0.5, "… Stille …", X + 130, Y + 20, 64, GREY)
t = S(0, "Dabei geht dir", "Blick in den Kopf", "Kamera fährt: über der Hauptfigur wächst eine große Gedankenblase", ("gefuehl",), "schema", "frage:was")
X, Y = pan(0, 1, t)
hero(t, X - 550, Y + 450, 1.0, face="worried"); gedanke(t + 0.3, X + 200, Y - 150, 1000, 560, None, hx=X - 540, hy=Y + 40)
t = S(0, "Etwas, das dich", "Blick in den Kopf", "In der Gedankenblase: ein Weg, ein Herz, ein Stern – was sie wirklich bewegt", ("gefuehl",), "schema")
b.s(t, 0.6, bez((X - 200, Y + 50), (X - 50, Y - 150), (X + 150, Y + 30), (X + 350, Y - 250), n=24), INK, 7)
heart(b, t + 0.4, X + 400, Y - 300, 0.6); b.txt(t + 0.7, 0.4, "was dich wirklich bewegt", X + 200, Y + 60, 50, RED)
t = S(0, "Aber du sagst", "Mythos durchstreichen", "Vor ihrem Mund eine leere Sprechblase, rot durchgekreuzt", ("geschehen",), "exakt")
b.s(t, 0.3, circle(X - 300, Y + 180, 110, ry=60, n=24), INK, 6); kreuz(t + 0.3, X - 300, Y + 180, 1.6)
t = S(0, "Kennst du das", "Pose wechselt", "Kamera fährt: die Hauptfigur zuckt mit den Schultern, um sie herum viele kleine Wetter-Symbole", ("gefuehl",), "schema")
X, Y = pan(0, 2, t)
hero(t, X - 600, Y + 450, 1.0, face="worried")
for i, (dx, dy) in enumerate([(-150, -300), (200, -380), (550, -250), (100, -80), (450, 30), (750, -450)]):
    wetter(t + 0.3 + i * 0.22, X + dx, Y + dy, 0.6, INK if i % 2 else GREY)
t = S(0, "Viele Menschen sagen", "100 Figuren", "Darunter eine Reihe kleiner Figuren, rote Zeile: SMALLTALK? MAG ICH NICHT.", ("gefuehl",), "schema")
figuren(t, X + 250, Y + 330, 12, cols=12, dx=60); label(b, t + 0.6, "Smalltalk? Mag ich nicht.", X + 250, Y + 210, 56, RED)
t = S(0, "Und trotzdem bleiben", "Metapher verwandelt sich", "Ein Seil spannt sich vom Fuß der Hauptfigur zu einer großen Wetter-Wolke: FESTGEHALTEN", ("erklaerung",), "schema")
b.s(t, 0.6, bez((X - 580, Y + 440), (X - 400, Y + 500), (X - 300, Y + 100), (X - 150, Y - 40), n=20), RED, 6)
t = S(0, "Warum eigentlich", "Blick in den Kopf", "Kamera fährt: ein Kopf im Profil, darin ein großes rotes Fragezeichen", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(0, 3, t)
head_profile(b, t - 0.2, X - 450, Y + 120, 300, INK, 10, 0.6); frage_rot(t + 0.3, X - 430, Y + 40, 260)
label(b, t + 0.5, "Warum bleiben wir beim Wetter?", X + 350, Y - 280, 66, INK)
t = S(0, "Forscher haben", "Studien-Karteikarte", "Drei Studien-Karteikarten werden angeheftet: GETESTET", ("erklaerung",), "schema")
for i in range(3): b.s(t + i * 0.2, 0.3, rect(X + 50 + i * 260, Y - 160 + i * 25, 280, 170), INK, 6)
label(b, t + 0.6, "getestet", X + 380, Y + 130, 64, INK)
t = S(0, "Mit Fremden", "Experiment nachgespielt", "Unter den Karten: zwei Fremde, eine Führungskraft mit Krawatte, ein kleiner Zug", ("person",), "schema")
fig(t, X + 0, Y + 470, 0.55, face="neutral"); fig(t + 0.15, X + 110, Y + 470, 0.55, face="neutral")
tt = A(0, "Führungskräften"); fig(tt, X + 350, Y + 470, 0.55, face="neutral"); kravatte(tt + 0.5, X + 350, Y + 335, 0.6)
tt = A(0, "Pendlern"); zug(tt, X + 720, Y + 470, 0.28, 3)
t = S(0, "Und sie haben einen", "Mitmach-Test", "Kamera fährt: eine abgedeckte Karte DENKFEHLER: ???", ("erklaerung",), "schema", "frage:denkfehler")
X, Y = pan(0, 4, t)
deckkarte(t + 0.2, X - 350, Y - 150, "Denkfehler: ???", 680, 230)
t = S(0, "Am Ende dieses", "Schlüsselwort erscheint", "Darüber: AM ENDE WEISST DU …", ("erklaerung",), "schema")
label(b, t, "am Ende weißt du:", X - 350, Y - 360, 60, INK)
t = S(0, "Und eine einfache", "Mitmach-Test", "Zweite abgedeckte Karte: 1 FRAGE: ???", ("zahl",), "exakt", "frage:frage", num="1 Frage")
deckkarte(t + 0.2, X + 420, Y + 180, "1 Frage: ???", 600, 220); wetter(t + 0.8, X + 420, Y + 420, 0.6)

# ===================== K1 Worte ohne Inhalt =====================
t = S(1, "Fangen wir", "Live-Strich", "Meer mit Wellen, eine Insel mit Palme wird gezeichnet", ("ort",), "exakt")
X, Y = pan(1, 0, t)
insel(t, X - 250, Y + 250, 1.0)
t = S(1, "Der Anthropologe", "Hauptfigur (blaue Locke, oranger Schal)", "Ein Forscher-Strichmännchen mit Notizblock steht auf der Insel: MALINOWSKI", ("person",), "exakt")
fig(t, X - 150, Y + 250, 0.6, face="neutral"); blatt(t + 0.4, X - 60, Y + 130, 70, 90, 3); label(b, t + 0.5, "Bronisław Malinowski", X + 500, Y - 330, 60, INK)
t = S(1, "Trobriand-Inseln", "Live-Strich", "Rote Ortsmarke: TROBRIAND-INSELN, vor Neuguinea", ("ort",), "exakt")
pin(b, t, X - 650, Y - 150, "Trobriand-Inseln", RED, 60); tt = A(1, "Küste"); label(b, tt, "vor Neuguinea", X + 500, Y - 230, 50, GREY)
t = S(1, "Er beobachtet", "Live-Strich", "Ein großes Auge, darunter zwei Figuren im Gespräch", ("geschehen",), "schema")
eye(b, t, X + 500, Y - 50, 1.2, INK); fig(t + 0.3, X + 400, Y + 450, 0.6, face="happy"); fig(t + 0.4, X + 620, Y + 450, 0.6, face="happy")
sprechblasen(t + 0.6, X + 420, Y + 150, 2, 200)
t = S(1, "Und ihm fällt", "Live-Strich", "Eine Glühbirne leuchtet über dem Forscher auf", ("erklaerung",), "schema", "frage:was")
bulb(b, t, X + 120, Y - 200)
t = S(1, "Vieles, was Menschen", "Schlüsselwort erscheint", "Kamera fährt: rot geschrieben KEINE NEUE INFORMATION", ("erklaerung",), "schema")
X, Y = pan(1, 1, t)
label(b, t + 0.3, "keine neue Information", X, Y - 380, 80, RED)
t = S(1, "Grüße", "Live-Strich", "Erste Sprechblase links erscheint: HALLO!", ("geschehen",), "exakt")
bubble(b, t, X - 550, Y - 100, 360, 140, "Hallo!", 56, INK)
t = S(1, "Bemerkungen", "Live-Strich", "Zweite Sprechblase: HEUTE IST'S KALT, HM?", ("geschehen",), "exakt")
bubble(b, t, X, Y + 50, 460, 140, "Kalt heute, hm?", 52, INK)
t = S(1, "Fragen, deren", "Live-Strich", "Dritte Sprechblase: NA, ALLES GUT?", ("geschehen",), "exakt")
bubble(b, t, X + 550, Y - 100, 420, 140, "Na, alles gut?", 52, INK); label(b, t + 0.8, "jeder kennt die Antwort", X + 550, Y + 130, 44, GREY)
t = S(1, "Im Jahr", "Studien-Karteikarte", "Kamera fährt: Karteikarte 1923 · Malinowski · neuer Begriff", ("zeit", "person"), "exakt", num="1923")
X, Y = pan(1, 2, t)
karteikarte(b, t + 0.2, X - 450, Y - 200, "1923", "Malinowski", "ein neuer Begriff")
t = S(1, "Phatische Kommunikation", "Schlüsselwort erscheint", "Groß in Handschrift: PHATISCHE KOMMUNIKATION, rot unterstrichen", ("erklaerung",), "exakt")
schluesselwort(b, t, X + 380, Y - 200, "phatische", 110); schluesselwort(b, t + 0.6, X + 380, Y - 60, "Kommunikation", 100)
motion(1, "Gemeint sind", "flip", {"teaser": "Smalltalk ist …", "front": {"icon": "sad", "title": "leeres Gerede?"}, "back": {"title": "Worte, die verbinden", "sub": "Malinowski 1923"}, "at": 2.0}, 5.2,
       "Notizzettel LEERES GEREDE? dreht sich um: Rückseite rot WORTE, DIE VERBINDEN", ("erklaerung",), "schema", "antwort:verbinden")
t = S(1, "Wenn du sagst", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur sagt SCHÖNES WETTER HEUTE!, daneben eine Sonne", ("geschehen",), "exakt")
X, Y = pan(1, 3, t)
hero(t, X - 600, Y + 450, 1.0, face="happy"); bubble(b, t + 0.2, X - 300, Y - 250, 520, 150, "Schönes Wetter heute!", 50, INK, tail=(-1, 1)); wetter(t + 0.5, X + 100, Y - 330, 0.7)
t = S(1, "dann willst du", "Mythos durchstreichen", "Darunter: WETTERBERICHT – rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 300, Y - 60, "Wetterbericht", 80, t + 0.8)
t = S(1, "Du sagst eigentlich", "Blick in den Kopf", "Hinter der ersten Sprechblase erscheint eine zweite, rot: ICH SEHE DICH.", ("gefuehl",), "schema")
bubble(b, t, X + 300, Y + 150, 440, 140, "Ich sehe dich.", 54, RED, tail=(-1, 1))
t = S(1, "Ich bin dir", "Live-Strich", "Ein rotes Herz neben der Sprechblase: FREUNDLICH GESINNT", ("gefuehl",), "schema")
heart(b, t, X + 650, Y + 330, 0.6); label(b, t + 0.3, "freundlich gesinnt", X + 300, Y + 330, 46, GREY)
t = S(1, "Smalltalk ist also", "Live-Strich", "Kamera fährt: SMALLTALK = KEIN FEHLER, roter Haken", ("erklaerung",), "schema")
X, Y = pan(1, 4, t)
label(b, t, "Smalltalk:", X - 450, Y - 380, 70, INK); label(b, A(1, "kein Fehler"), "kein Fehler", X - 80, Y - 380, 70, RED); haekchen(A(1, "kein Fehler") + 0.5, X + 200, Y - 400)
t = S(1, "Er ist ein soziales", "Metapher verwandelt sich", "Ein Schraubenschlüssel wird gezeichnet: SOZIALES WERKZEUG", ("erklaerung",), "schema")
werkzeug(t, X - 600, Y - 170, 0.7); label(b, t + 0.4, "soziales Werkzeug", X - 600, Y + 30, 50, INK)
t = S(1, "Eine Art Händedruck", "Metapher verwandelt sich", "Zwei Arme reichen sich die Hand: HÄNDEDRUCK AUS WORTEN", ("erklaerung",), "schema")
haende(t, X + 300, Y - 120); label(b, t + 0.5, "Händedruck aus Worten", X + 300, Y + 70, 50, INK)
t = S(1, "Er baut eine", "Metapher verwandelt sich", "Darunter wird eine Brücke zwischen zwei Figuren gezeichnet", ("erklaerung",), "schema")
fig(t, X - 600, Y + 470, 0.6, hero=True, face="happy"); fig(t + 0.1, X + 600, Y + 470, 0.6, face="happy"); bruecke(t + 0.2, X, Y + 470, 1000)
t = S(1, "Aber was passiert", "Mitmach-Test", "Auf der Brücke ein großes rotes Fragezeichen: NIE DRÜBERGEHEN?", ("erklaerung",), "schema", "frage:bruecke")
frage_rot(t, X, Y + 300, 160); label(b, t + 0.4, "nie hinübergehen?", X, Y + 120, 50, RED)
t = S(1, "Wenn ein Gespräch", "Live-Strich", "An beiden Enden der Brücke ein Wetter-Symbol: ANFANG = WETTER, ENDE = WETTER", ("erklaerung",), "schema")
wetter(t, X - 600, Y + 160, 0.55); wetter(A(1, "aufhört"), X + 600, Y + 160, 0.55)

# ===================== K2 Das Mikrofon in der Tasche =====================
t = S(2, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2010 · Texas, USA · 79 Studierende", ("zeit", "ort", "person"), "exakt", num="2010")
X, Y = pan(2, 0, t)
karteikarte(b, t + 0.2, X - 450, Y - 200, "2010", "Texas, USA", "79 Studierende")
t = S(2, "Ein Team um", "Experiment nachgespielt", "Die Hauptfigur bekommt ein kleines Aufnahmegerät in die Hand gedrückt", ("geschehen",), "exakt")
fig(t, X + 200, Y + 450, 0.9, face="neutral"); hero(t + 0.2, X + 600, Y + 450, 0.9, face="worried"); rekorder(t + 0.6, X + 420, Y + 50, 0.8)
label(b, t + 0.7, "Matthias Mehl u. a.", X - 450, Y + 120, 50, GREY)
t = S(2, "Vier Tage lang", "Tagesuhr", "Kalender mit 4 roten Kreuzen: 4 TAGE", ("zeit", "zahl"), "exakt", num="4 Tage")
X, Y = pan(2, 1, t)
kalender(t, X - 550, Y - 150, 420, 360, "4 Tage")
for i in range(4): kreuz(t + 0.6 + i * 0.15, X - 690 + i * 60, Y - 20, 0.6)
t = S(2, "alle zwölfeinhalb", "Tagesuhr", "Eine Uhr, ein Tortenstück wird rot: ALLE 12,5 MIN.", ("zeit", "zahl"), "exakt", num="12,5 Min.")
clock(b, t, X + 50, Y - 150, 120); label(b, t + 0.4, "alle 12,5 Min.", X + 50, Y + 60, 56, RED)
t = S(2, "Für dreißig Sekunden", "Zahl in Handschrift", "Rekorder mit rotem Punkt: REC 30 SEK.", ("zahl",), "exakt", num="30 Sek.")
rekorder(t, X + 550, Y - 150, 1.0); label(b, t + 0.4, "30 Sek. Aufnahme", X + 550, Y + 60, 56, RED)
t = S(2, "So entstehen über", "Handgezeichnetes Diagramm", "Viele kleine Tonwellen füllen das Board, Zähler läuft auf ÜBER 20.000", ("zahl",), "exakt", num="20.000")
schnipsel(t, X, Y + 140, 24); counter(b, X, Y + 470, t + 0.3, t + 2.5, 0, 20000, 80, RED, "über ", " Schnipsel")
t = S(2, "Das Team hört", "Experiment nachgespielt", "Kamera fährt: eine Figur mit Kopfhörern sortiert in zwei Kisten: SMALLTALK | TIEFGANG", ("geschehen",), "schema")
X, Y = pan(2, 2, t)
fig(t, X - 600, Y + 450, 1.0, face="neutral"); kopfhoerer(t + 0.4, X - 600, Y + 70, 0.8)
tt = A(2, "Ist das Smalltalk"); kiste(b, tt, X - 50, Y + 300, 1.0); label(b, tt + 0.3, "Smalltalk", X - 50, Y + 80, 60, INK)
tt = A(2, "Oder ein Gespräch"); kiste(b, tt, X + 500, Y + 300, 1.0); label(b, tt + 0.3, "Tiefgang", X + 500, Y + 80, 60, RED)
S(2, "Oder ein Gespräch", "Live-Strich", "Zweite Kiste TIEFGANG erscheint", ("erklaerung",), "schema")
t = S(2, "Dann vergleichen", "Innerer Regler", "Ein Regler WOHLBEFINDEN wird über den Kisten gezeichnet", ("erklaerung",), "schema")
dial(b, t, X + 220, Y - 250, "Wohlbefinden"); dial_needle(b, X + 220, Y - 250, [(t + 0.5, 0.2), (t + 1.5, 0.8)], t + 0.4)
motion(2, "Bei den glücklichsten", "bars", {"label": "MEHL U. A. 2010", "title": "Anteil Smalltalk an allen Gesprächen", "unit": " %", "bars": [["die Glücklichsten", 10.2, False], ["die Unglücklichsten", 28.3, True]]}, 5.6,
       "Schraffur-Balken: Smalltalk-Anteil 10,2 % bei den Glücklichsten, 28,3 % bei den Unglücklichsten", ("zahl", "vergleich"), "exakt", num="10,2 %")
S(2, "Bei den unglücklichsten", "Schraffur-Balken (`motion` bars)", "Der zweite Balken DIE UNGLÜCKLICHSTEN 28,3 % wächst deutlich höher", ("zahl", "vergleich"), "exakt", num="28,3 %")
t = S(2, "Und Gespräche mit", "Handgezeichnetes Diagramm", "Kamera fährt: handgezeichnetes Diagramm TIEFGANG – zwei Balken wachsen: 46 % und 22 %", ("zahl", "vergleich"), "exakt", num="46 %")
X, Y = pan(2, 3, t)
label(b, t, "Anteil Gespräche mit Tiefgang", X, Y - 420, 60, INK)
bars(b, X, Y + 300, [(A(2, "Glücklichsten", 1), 0.46, RED, "glücklich: 46 %"), (A(2, "Unglücklichsten", 1), 0.22, INK, "unglücklich: 22 %")], h=520, bw=220, gap=260)
S(2, "Bei den Unglücklichsten", "Handgezeichnetes Diagramm", "Der zweite Balken UNGLÜCKLICH: 22 % wächst, nur halb so hoch", ("zahl", "vergleich"), "exakt", num="22 %", nth=1)
t = S(2, "Klingt eindeutig", "Mythos durchstreichen", "Daneben: EINDEUTIG? – ein Fragezeichen dahinter", ("erklaerung",), "schema", "frage:eindeutig")
label(b, t, "eindeutig?", X + 650, Y - 200, 70, INK)
t = S(2, "Ist es aber", "Live-Strich", "Rot darunter: NICHT GANZ", ("erklaerung",), "schema")
label(b, t, "nicht ganz", X + 650, Y - 90, 64, RED)
motion(2, "Acht Jahre später", "stack", {"label": "FORSCHUNGSLAGE", "cards": [["Mehl u. a.", "2010 · 79 Pers."], ["Milek u. a.", "2018 · 486 Pers."]], "symbol": "?", "question": "Macht Smalltalk unglücklich?"}, 5.4,
       "Studien-Stapel: MEHL U. A. 2010 (79) und MILEK U. A. 2018 (486), Frage MACHT SMALLTALK UNGLÜCKLICH?", ("erklaerung", "zahl"), "exakt", num="486")
S(2, "darunter die Studierenden", "Studien-Stapel (`motion` stack)", "Die zweite Karte MILEK 2018 legt sich auf die erste", ("erklaerung",), "exakt")
t = S(2, "Wer mehr tiefe", "Handgezeichnetes Diagramm", "Kamera fährt: Kurve TIEFE GESPRÄCHE – ZUFRIEDENHEIT steigt leicht an", ("vergleich",), "schema")
X, Y = pan(2, 4, t)
b.many(t, 0.5, [line(X - 800, Y + 100, X - 800, Y - 350, n=10), line(X - 800, Y + 100, X - 200, Y + 100, n=10)], INK, 7)
b.s(t + 0.5, 0.6, line(X - 780, Y + 40, X - 220, Y - 250, n=12), RED, 8); label(b, t + 0.6, "tiefe Gespräche", X - 500, Y + 170, 46, INK)
t = S(2, "Aber Smalltalk hing", "Handgezeichnetes Diagramm", "Zweites Diagramm SMALLTALK: die Linie bleibt flach – KEIN ZUSAMMENHANG", ("vergleich",), "schema")
b.many(t, 0.5, [line(X + 200, Y + 100, X + 200, Y - 350, n=10), line(X + 200, Y + 100, X + 800, Y + 100, n=10)], INK, 7)
b.s(t + 0.5, 0.6, line(X + 220, Y - 120, X + 780, Y - 120, n=12), INK, 8); label(b, t + 0.6, "Smalltalk", X + 500, Y + 170, 46, INK)
label(b, A(2, "Weder"), "kein Zusammenhang", X + 500, Y - 400, 50, RED)
t = S(2, "Und wichtig", "Schlüsselwort erscheint", "Darunter groß: ZUSAMMENHANG ≠ BEWEIS – das Wort BEWEIS rot durchgestrichen", ("erklaerung",), "schema")
label(b, t + 0.3, "Zusammenhang", X - 350, Y + 330, 70, INK); streich(A(2, "kein Beweis"), X + 300, Y + 330, "Beweis", 80)
t = S(2, "Vielleicht führen", "Ursache-Wirkungs-Kette", "Pfeil in umgekehrter Richtung: GLÜCKLICH → MEHR TIEFE GESPRÄCHE?", ("erklaerung",), "schema")
label(b, t, "glücklich", X - 500, Y + 470, 54, INK); arrow(b, t + 0.3, X - 330, Y + 450, X + 150, Y + 450, RED, 7); label(b, t + 0.6, "mehr Tiefgang?", X + 380, Y + 470, 54, INK)
t = S(2, "Trotzdem bleibt", "Board-Panorama", "Kamera fährt: das Hook-Bild kehrt zurück – Kaffeeküche, darüber WARUM NICHT MEHR DAVON?", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(2, 5, t)
hero(t, X - 300, Y + 450, 0.9, face="worried"); fig(t + 0.1, X + 300, Y + 450, 0.9, face="neutral"); wetter(t + 0.3, X, Y - 80, 0.8)
label(b, A(2, "warum führen"), "Warum nicht mehr davon?", X, Y - 330, 80, RED)

# ===================== K3 Zehn Minuten mit Fremden =====================
t = S(3, "Genau das wollten", "Studien-Karteikarte", "Karteikarte: 2022 · USA · Kardas, Kumar & Epley", ("zeit", "ort", "person"), "exakt", num="2022")
X, Y = pan(3, 0, t)
karteikarte(b, t + 0.2, X - 450, Y - 150, "2022", "USA", "Kardas, Kumar, Epley")
motion(3, "Zwölf Experimente", "counter", {"label": "KARDAS U. A. 2022", "value": 1800, "suffix": "+ Menschen", "caption": "IN 12 EXPERIMENTEN"}, 4.6,
       "Zahl zählt in Handschrift hoch: 1.800+ MENSCHEN, rot eingekreist, IN 12 EXPERIMENTEN", ("zahl",), "exakt", num="1.800")
t = S(3, "Das erste Experiment", "Live-Strich", "Rednerpult und Schild KONFERENZ", ("ort",), "exakt")
pult(t, X + 450, Y + 400, 0.9); label(b, t + 0.4, "Konferenz", X + 450, Y - 120, 70, INK)
t = S(3, "Fünfzig Führungskräfte", "100 Figuren", "Kamera fährt: 50 kleine Figuren (Finanzbranche), sie stellen sich zu Paaren auf", ("zahl", "person"), "exakt", num="50")
X, Y = pan(3, 1, t)
figuren(t, X - 250, Y + 80, 50, cols=10, dx=80, dy=110); label(b, t + 0.6, "50 Führungskräfte", X - 250, Y - 330, 64, INK)
tt = A(3, "Paaren"); label(b, tt, "= 25 Paare", X + 550, Y - 330, 60, RED)
for i in range(5): b.s(tt + i * 0.08, 0.15, line(X - 610 + i * 160, Y + 330, X - 530 + i * 160, Y + 330, n=3), RED, 6)
t = S(3, "Jedes Paar bekommt", "Live-Strich", "Rechts vier Fragekarten werden gestapelt: 4 FRAGEN", ("zahl",), "exakt", num="4 Fragen")
for i in range(4): b.s(t + i * 0.15, 0.25, rect(X + 380 + i * 30, Y - 150 + i * 30, 300, 180), INK, 6)
label(b, t + 0.7, "4 Fragen", X + 560, Y + 200, 60, INK)
t = S(3, "Und die haben", "Live-Strich", "Ein rotes Ausrufezeichen auf dem Kartenstapel", ("gefuehl",), "schema")
b.txt(t, 0.3, "!", X + 680, Y + 0, 160, RED)
t = S(3, "Zum Beispiel", "Studien-Karteikarte", "Kamera fährt: Karte 1: WOFÜR BIST DU AM DANKBARSTEN?", ("geschehen",), "exakt")
X, Y = pan(3, 2, t)
karte_frage(A(3, "Wofür"), X - 300, Y - 300, "Wofür bist du am dankbarsten?", 760, 150)
t = S(3, "Oder: Beschreib", "Studien-Karteikarte", "Karte 2: WANN HAST DU VOR JEMANDEM GEWEINT? – daneben eine Träne", ("geschehen",), "exakt")
karte_frage(t, X + 150, Y - 80, "Wann hast du vor jemandem geweint?", 860, 150, RED); traene(t + 0.5, X + 650, Y - 250, 1.2, RED)
t = S(3, "Zehn Minuten Zeit", "Zahl in Handschrift", "Eine Stoppuhr wird gezeichnet: 10 MIN.", ("zeit", "zahl"), "exakt", num="10 Min.")
stoppuhr(t, X - 600, Y + 250, 110, "10 Min.")
t = S(3, "Vorher sollen alle", "Innerer Regler", "Zwei Figuren mit Denkblasen: UNANGENEHM? und VERBUNDEN?", ("gefuehl",), "schema", "frage:vorhersage")
fig(t, X + 100, Y + 470, 0.7, face="worried"); fig(t + 0.1, X + 450, Y + 470, 0.7, face="worried")
gedanke(t + 0.3, X + 100, Y + 150, 300, 110, "unangenehm?", 42, INK)
gedanke(A(3, "Wie verbunden"), X + 520, Y + 150, 300, 110, "verbunden?", 42, INK)
S(3, "Wie verbunden", "Blick in den Kopf", "Zweite Denkblase VERBUNDEN? erscheint", ("gefuehl",), "schema")
t = S(3, "Jetzt du", "Mitmach-Test", "Kamera fährt: die Hauptfigur vor einer großen Skala 0–10, Frage WIE UNANGENEHM WÄRE DAS FÜR DICH?", ("geschehen",), "exakt", "frage:deinezahl")
X, Y = pan(3, 3, t)
hero(t, X - 700, Y + 450, 1.0, face="worried"); label(b, t + 0.2, "Wie unangenehm wäre das für dich?", X + 100, Y - 380, 62, INK)
skala(b, A(3, "auf einer Skala"), X + 150, Y - 50, 1200, [])
label(b, A(3, "Halte deine"), "deine Zahl?", X + 150, Y + 170, 70, RED)
S(3, "Halte deine", "Mitmach-Test", "Unter der Skala rot: DEINE ZAHL?", ("geschehen",), "exakt")
t = S(3, "Drei", "Mitmach-Test", "Countdown in Handschrift: 3 – 2 – 1", ("zahl",), "exakt", num="3-2-1")
for i, ph in enumerate(["Drei", "Zwei", "Eins"]):
    b.txt(A(3, ph), 0.3, str(3 - i), X + 400 + i * 160, Y + 400, 130, RED)
t = S(3, "Das Ergebnis", "Pose wechselt", "Kamera fährt: dieselben zwei Figuren, jetzt lächelnd: WENIGER UNANGENEHM ALS ERWARTET", ("geschehen",), "exakt", "antwort:vorhersage")
X, Y = pan(3, 4, t)
fig(t, X - 300, Y + 450, 0.9, face="happy"); fig(t + 0.1, X + 50, Y + 450, 0.9, face="happy")
label(b, t + 0.3, "weniger unangenehm", X + 550, Y - 330, 60, RED); label(b, t + 0.5, "als erwartet", X + 550, Y - 250, 56, INK)
t = S(3, "Und sie fühlten", "Live-Strich", "Eine dicke Linie verbindet beide, darüber ein Herz: VERBUNDENER ALS GEDACHT", ("gefuehl",), "schema")
b.s(t, 0.4, line(X - 270, Y + 150, X + 20, Y + 150, n=8), RED, 12); heart(b, t + 0.3, X - 125, Y + 60, 0.5)
label(b, t + 0.5, "verbundener als gedacht", X + 550, Y - 130, 54, INK)
t = S(3, "Erfahrene Manager", "Mythos durchstreichen", "Eine Figur mit Krawatte, Denkblase DAS WIRD PEINLICH – rot durchgestrichen", ("erklaerung",), "schema")
fig(t, X + 550, Y + 450, 0.8, face="neutral"); kravatte(t + 0.5, X + 550, Y + 250, 0.8)
streich(t + 0.4, X + 550, Y + 90, "Das wird peinlich.", 54, A(3, "daneben"))
t = S(3, "Aber vielleicht ist", "Mitmach-Test", "Neben der Figur ein Wetter-Symbol mit Fragezeichen: AUCH DAS WETTER-GESPRÄCH?", ("erklaerung",), "schema", "frage:flach")
wetter(t, X - 650, Y - 250, 0.8); frage_rot(A(3, "Auch das"), X - 450, Y - 200, 130)

# ===================== K4 Wetter gegen Tränen =====================
t = S(4, "Genau das prüft", "Studien-Karteikarte", "Karteikarte: 2022 · Experiment 2 · 178 Masterstudierende", ("zeit", "zahl"), "exakt", num="178")
X, Y = pan(4, 0, t)
karteikarte(b, t + 0.2, X - 450, Y - 150, "2022", "Experiment 2", "178 Studierende")
stoppuhr(A(4, "wieder zehn"), X + 300, Y - 200, 90, "10 Min.")
S(4, "wieder zehn", "Zahl in Handschrift", "Stoppuhr: wieder 10 MIN.", ("zeit", "zahl"), "exakt", num="10 Min.")
t = S(4, "Die Hälfte der", "Zwei Wege", "Kamera fährt: das Board teilt sich: links FLACH, rechts TIEF", ("erklaerung",), "schema")
X, Y = pan(4, 1, t)
zwei_wege(b, t, X, Y, "flach", "tief", 820, 90)
t = S(4, "Über Halloween", "Live-Strich", "Links: ein Kürbis, ein ZZZ, ein Fernseher", ("geschehen",), "exakt")
kuerbis(t, X - 650, Y - 100); zzz(b, A(4, "Schlafgewohnheiten"), X - 420, Y - 120, INK); fernseher(A(4, "Fernsehserien"), X - 220, Y - 80)
t = S(4, "Die andere Hälfte", "Live-Strich", "Rechts: eine Träne und ein Herz", ("geschehen",), "exakt")
traene(t, X + 350, Y - 100, 1.5, INK); heart(b, t + 0.3, X + 600, Y - 90, 0.6)
t = S(4, "Und wieder schätzen", "Innerer Regler", "Auf beiden Seiten eine Figur mit Denkblase VORHERSAGE?", ("gefuehl",), "schema")
fig(t, X - 450, Y + 420, 0.7, face="worried"); fig(t + 0.1, X + 450, Y + 420, 0.7, face="worried")
label(b, t + 0.3, "Vorhersage?", X - 450, Y + 120, 50, GREY); label(b, t + 0.4, "Vorhersage?", X + 450, Y + 120, 50, GREY)
t = S(4, "In beiden Gruppen", "Pose wechselt", "Auf beiden Seiten ein roter Haken: BESSER ALS ERWARTET", ("geschehen",), "exakt")
haekchen(t, X - 250, Y + 250, 1.5); haekchen(t + 0.2, X + 650, Y + 250, 1.5)
motion(4, "Aber bei den tiefen", "flip", {"teaser": "Tiefe Fragen mit Fremden …", "front": {"icon": "sad", "title": "total peinlich?"}, "back": {"title": "viel weniger peinlich", "sub": "als erwartet – Kardas u. a. 2022"}, "at": 2.0}, 5.4,
       "Notizzettel TOTAL PEINLICH? dreht sich um: Rückseite rot VIEL WENIGER PEINLICH ALS ERWARTET", ("erklaerung",), "schema")
t = S(4, "Dann ein noch", "Studien-Karteikarte", "Kamera fährt: neue Karteikarte: Experiment 6b · 120 Menschen", ("zahl",), "exakt", num="120")
X, Y = pan(4, 2, t)
karteikarte(b, t + 0.2, X - 450, Y - 200, "120 Menschen", "2 Gespräche", "je Person")
t = S(4, "Eins flach", "Experiment nachgespielt", "Die Hauptfigur in der Mitte, links ein Fremder mit Wetter-Symbol, rechts einer mit Herz", ("geschehen",), "exakt")
hero(t, X + 300, Y + 450, 0.9, face="neutral"); fig(t + 0.1, X - 100, Y + 450, 0.8, face="neutral"); fig(t + 0.2, X + 700, Y + 450, 0.8, face="neutral")
wetter(t + 0.3, X - 100, Y + 60, 0.5); heart(b, A(4, "eins tief"), X + 700, Y + 80, 0.5)
motion(4, "Vorher fragt das", "flow", {"label": "ZWEI GESPRÄCHE", "nodes": [{"icon": "think", "label": "vorher: lieber flach"}, {"icon": "person", "label": "2 Gespräche"}, {"icon": "happy", "label": "nachher: lieber tief"}], "packet": "doc"}, 6.0,
       "Gedankenwolken-Ablauf: VORHER LIEBER FLACH → 2 GESPRÄCHE → NACHHER LIEBER TIEF", ("erklaerung",), "schema", "frage:welches")
S(4, "Im Schnitt tippen", "Gedankenwolken-Ablauf (`motion` flow)", "Das Paket wandert zur zweiten Wolke 2 GESPRÄCHE", ("erklaerung",), "schema")
t = S(4, "Nach den Gesprächen", "Metapher verwandelt sich", "Kamera fährt: eine Waage, erst schwer auf FLACH, dann kippt sie zu TIEF", ("vergleich",), "schema", "antwort:welches")
X, Y = pan(4, 3, t)
waage(t - 0.5, X, Y - 150, [(t - 0.4, -0.25), (A(4, "Jetzt gefällt"), 0.28)], "flach", "tief")
S(4, "Jetzt gefällt", "Metapher verwandelt sich", "Die Waage kippt deutlich auf die Seite TIEF", ("vergleich",), "schema")
t = S(4, "Die Leute wollten", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur lächelt, über ihr ein Herz", ("gefuehl",), "schema")
X, Y = pan(4, 4, t)
hero(t, X - 550, Y + 450, 1.0, face="happy"); heart(b, t + 0.4, X - 550, Y - 60, 0.6)
t = S(4, "Sie haben es nur", "Mythos durchstreichen", "Daneben: DAS WIRD SCHÖN – mit grauem Fragezeichen: vorher nicht geglaubt", ("gefuehl",), "schema")
label(b, t, "vorher nicht geglaubt", X - 550, Y - 300, 56, GREY)
t = S(4, "Und das bringt", "Blick in den Kopf", "Kopf im Profil, eine rote Lupe sucht darin: WO SITZT DER FEHLER?", ("erklaerung",), "schema", "frage:fehler")
head_profile(b, t, X + 300, Y + 150, 260, INK, 10, 0.6)
b.many(A(4, "Wo genau"), 0.4, [circle(X + 330, Y + 60, 70, n=24), line(X + 380, Y + 110, X + 460, Y + 200, n=4)], RED, 9)
label(b, A(4, "Wo genau"), "Wo sitzt der Fehler?", X + 300, Y - 250, 64, RED)

# ===================== K5 Der Fehler im Kopf =====================
t = S(5, "Die Antwort steckt", "Mitmach-Test", "Die abgedeckte Karte aus dem Hook: DENKFEHLER: ??? – darunter EINE SCHÄTZUNG", ("erklaerung",), "schema")
X, Y = pan(5, 0, t)
deckkarte(t, X - 400, Y - 250, "Denkfehler: ???", 680, 230); label(b, A(5, "Schätzung"), "eine Schätzung", X - 400, Y + 0, 60, RED)
t = S(5, "In einem weiteren", "Studien-Karteikarte", "Karteikarte: 2022 · Einführung Master · Experiment 4a", ("zeit", "ort"), "exakt", num="2022")
karteikarte(b, t + 0.2, X + 450, Y - 180, "2022", "Master-Einführung", "Experiment 4a")
t = S(5, "Erstens: Wie wichtig", "Blick in den Kopf", "Kamera fährt: Hauptfigur mit Denkblase MEINE ANTWORTEN: WICHTIG!", ("gefuehl",), "schema")
X, Y = pan(5, 1, t)
hero(t, X - 550, Y + 450, 1.0, face="happy"); gedanke(t + 0.2, X - 500, Y - 200, 480, 170, "meine Antworten: wichtig!", 44, INK, X - 540, Y + 40)
t = S(5, "Zweitens: Wie sehr", "Blick in den Kopf", "Gegenüber eine zweite Figur, Denkblase: UND SIE? INTERESSIERT?", ("gefuehl",), "schema")
fig(t, X + 500, Y + 450, 1.0, face="neutral"); gedanke(t + 0.2, X + 450, Y - 200, 480, 170, "interessiert sie das?", 44, INK, X + 500, Y + 40)
motion(5, "Bei den tiefen Fragen lagen", "bars", {"label": "KARDAS U. A. 2022", "title": "Erwartung auf Skala 0–10", "unit": "", "bars": [["eigene Antworten wichtig", 7.53, False], ["Interesse des Gegenübers", 6.07, True]]}, 6.0,
       "Schraffur-Balken: EIGENE ANTWORTEN WICHTIG 7,53 vs. INTERESSE DES GEGENÜBERS 6,07", ("zahl", "vergleich"), "exakt", num="7,53")
S(5, "Beim Gegenüber nur", "Schraffur-Balken (`motion` bars)", "Der zweite Balken INTERESSE DES GEGENÜBERS 6,07 bleibt niedriger, rot", ("zahl", "vergleich"), "exakt", num="6,07")
t = S(5, "Was mich bewegt", "Blick in den Kopf", "Kamera fährt: Zoom in eine Gedankenblase: DEN LANGWEILE ICH BESTIMMT.", ("gefuehl",), "schema")
X, Y = pan(5, 2, t, z=1.0)
hero(t - 0.3, X - 650, Y + 450, 0.9, face="worried"); gedanke(t, X + 50, Y - 120, 1000, 380, None, hx=X - 640, hy=Y + 80)
b.txt(t + 0.3, 0.8, "Den langweile ich bestimmt.", X + 50, Y - 100, 72, INK)
t = S(5, "Und genau das", "Mythos durchstreichen", "Der Satz in der Blase wird rot durchgestrichen", ("erklaerung",), "exakt", "antwort:langweile")
L = len("Den langweile ich bestimmt.") * 72 * 0.25
b.s(t + 0.2, 0.3, line(X + 50 - L, Y - 115, X + 50 + L, Y - 135, n=10), RED, 11); b.snd("gs_paper.wav", t + 0.2, 0.35)
t = S(5, "Das Gegenüber interessierte", "Pose wechselt", "Unter der Blase eine zweite Figur beugt sich interessiert vor, rotes Herz: INTERESSIERT", ("geschehen",), "exakt")
fig(t, X + 500, Y + 450, 0.9, face="happy"); heart(b, t + 0.4, X + 500, Y + 200, 0.5); label(b, t + 0.5, "mehr Interesse als vermutet", X + 50, Y + 300, 50, RED)
t = S(5, "Das ist der Denkfehler", "Schlüsselwort erscheint", "Kamera fährt: die abgedeckte Karte wird aufgedeckt: DER DENKFEHLER – groß, rot unterstrichen", ("erklaerung",), "exakt", "antwort:denkfehler")
X, Y = pan(5, 3, t)
schluesselwort(b, t + 0.1, X, Y - 250, "Der Denkfehler", 150); treffer(t + 0.9, 0.55)
motion(5, "Wir unterschätzen", "flow", {"label": "DER DENKFEHLER", "nodes": [{"icon": "think", "label": "Den langweile ich"}, {"icon": "sad", "label": "lieber nichts Tiefes"}, {"icon": "person", "label": "Wetter-Gespräch"}], "packet": "doc"}, 6.0,
       "Gedankenwolken-Ablauf: DEN LANGWEILE ICH → LIEBER NICHTS TIEFES → WETTER-GESPRÄCH", ("erklaerung",), "schema")
t = S(5, "Und wer glaubt", "Ursache-Wirkungs-Kette", "Unter dem Schlüsselwort: Figur bleibt an einer Wetter-Wolke stehen: BLEIBT BEIM WETTER", ("erklaerung",), "schema")
hero(t, X - 300, Y + 450, 0.9, face="worried"); wetter(t + 0.3, X + 150, Y + 150, 0.8); label(b, t + 0.5, "bleibt beim Wetter", X + 550, Y + 330, 54, INK)
t = S(5, "Das Team konnte", "Zwei Wege", "Kamera fährt: Board teilt sich: FÜRSORGLICH | GLEICHGÜLTIG", ("erklaerung",), "schema", "frage:umdrehen")
X, Y = pan(5, 4, t)
zwei_wege(b, t, X, Y, "fürsorglich", "gleichgültig", 820, 80)
t = S(5, "Wer sich ein Gespräch", "Experiment nachgespielt", "Links: Figur mit Herz, davor wachsen drei tiefe Fragekarten; rechts nur zwei", ("vergleich",), "schema")
fig(t, X - 700, Y + 420, 0.7, face="happy"); heart(b, t + 0.2, X - 700, Y + 150, 0.4)
for i in range(3): b.s(A(5, "mehr tiefe") + i * 0.2, 0.25, rect(X - 480 + i * 30, Y - 80 + i * 70, 260, 120), RED, 6)
fig(t + 0.2, X + 700, Y + 420, 0.7, face="neutral")
for i in range(2): b.s(A(5, "mehr tiefe") + 0.6 + i * 0.2, 0.25, rect(X + 230 + i * 30, Y - 80 + i * 70, 260, 120), INK, 6)
t = S(5, "Und wer erfuhr", "Studien-Karteikarte", "Darunter Zettel: MENSCHEN UNTERSCHÄTZEN DAS INTERESSE ANDERER – Pfeil zu MEHR TIEFE FRAGEN", ("erklaerung",), "schema")
karte_frage(t, X - 420, Y + 330, "Info: Menschen unterschätzen andere", 780, 120, RED, 42)
t = S(5, "Dieser Fehler zeigt", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur öffnet den Mund, leere Sprechblase ÄHM … HALLO?", ("geschehen",), "schema", "frage:ersterSatz")
X, Y = pan(5, 5, t)
hero(t, X - 400, Y + 450, 1.0, face="worried")
bubble(b, A(5, "Beim allerersten"), X + 50, Y - 150, 460, 150, "Ähm … hallo?", 56, INK, tail=(-1, 1))
label(b, A(5, "Beim allerersten"), "der allererste Satz", X + 400, Y + 200, 60, RED)

# ===================== K6 Die Angst vor dem ersten Satz =====================
t = S(6, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2014 · Bahnhof bei Chicago · Epley & Schroeder", ("zeit", "ort", "person"), "exakt", num="2014")
X, Y = pan(6, 0, t)
karteikarte(b, t + 0.2, X - 450, Y - 230, "2014", "bei Chicago", "Epley & Schroeder")
t = S(6, "Nicholas Epley", "Live-Strich", "Ein Bahnsteig mit Schild BAHNHOF, Pendler warten", ("ort",), "exakt")
bahnsteig(t, X + 250, Y + 450, 1300); fig(t + 0.6, X + 100, Y + 450, 0.6); fig(t + 0.7, X + 400, Y + 450, 0.6); pin(b, t + 0.8, X + 750, Y - 250, "Chicago", RED, 50)
t = S(6, "Einige sollen", "Experiment nachgespielt", "Kamera fährt: im Zugwagen zwei Figuren im Gespräch, Sprechblasen", ("geschehen",), "exakt")
X, Y = pan(6, 1, t)
zug(t - 0.3, X, Y + 400, 1.0, 5); zug_ton(t - 0.3)
fig(t, X - 480, Y + 330, 0.55, hero=True, face="happy"); fig(t + 0.1, X - 330, Y + 330, 0.55, face="happy"); sprechblasen(t + 0.3, X - 470, Y - 30, 2, 150)
label(b, t + 0.4, "reden", X - 400, Y - 250, 56, RED)
t = S(6, "Andere sollen", "Experiment nachgespielt", "Mitte: eine Figur sitzt allein: FÜR SICH", ("geschehen",), "exakt")
fig(t, X, Y + 330, 0.55, face="neutral"); label(b, t + 0.3, "für sich", X, Y - 250, 56, INK)
t = S(6, "Eine dritte Gruppe", "Experiment nachgespielt", "Rechts: eine Figur fährt wie immer: WIE IMMER", ("geschehen",), "exakt")
fig(t, X + 420, Y + 330, 0.55, face="neutral"); label(b, t + 0.3, "wie immer", X + 420, Y - 250, 56, GREY)
t = S(6, "Andere Pendler", "Blick in den Kopf", "Kamera fährt: Pendler mit Denkblase: GESPRÄCH = UNANGENEHMER", ("gefuehl",), "schema", "frage:vorhersage")
X, Y = pan(6, 2, t)
fig(t, X - 600, Y + 450, 0.9, face="worried"); gedanke(t + 0.3, X - 250, Y - 200, 640, 220, "Reden? Unangenehm!", 52, INK, X - 590, Y + 50)
S(6, "Ihre Vorhersage", "Schlüsselwort erscheint", "Rot über der Blase: VORHERSAGE", ("erklaerung",), "schema")
label(b, A(6, "Ihre Vorhersage"), "Vorhersage", X - 250, Y - 400, 60, RED)
t = S(6, "Das Ergebnis war", "Pose wechselt", "Rechts dieselben Pendler lächelnd im Gespräch: GENAU UMGEKEHRT", ("geschehen",), "exakt", "antwort:vorhersage")
fig(t, X + 350, Y + 450, 0.9, hero=True, face="happy"); fig(t + 0.1, X + 650, Y + 450, 0.9, face="happy"); label(b, t + 0.3, "genau umgekehrt", X + 500, Y - 250, 66, RED)
t = S(6, "Wer redete", "Live-Strich", "Darunter ein roter Haken: ANGENEHMERE FAHRT", ("vergleich",), "schema")
haekchen(t, X + 500, Y - 80, 1.5); label(b, t + 0.3, "angenehmere Fahrt", X + 500, Y + 40, 50, INK)
t = S(6, "Und warum die", "Mitmach-Test", "Großes rotes Fragezeichen zwischen Vorhersage und Ergebnis", ("erklaerung",), "schema", "frage:warum")
frage_rot(t, X - 50, Y + 250, 180)
motion(6, "Die Pendler schätzten", "grid", {"label": "EPLEY & SCHROEDER 2014", "n": 60, "icon": "person", "hotN": 28, "value": 46, "suffix": " %", "caption": "GESCHÄTZT: SO VIELE WOLLEN REDEN"}, 5.4,
       "Strichmännchen-Raster: 28 von 60 Figuren markiert – GESCHÄTZT: NUR 46 % WOLLEN REDEN", ("zahl",), "exakt", num="46 %")
t = S(6, "Und im echten", "Experiment nachgespielt", "Kamera fährt: fünf Paare im Zug, alle mit Sprechblasen, jeder bekommt einen Haken", ("geschehen",), "exakt", "antwort:warum")
X, Y = pan(6, 3, t)
for i in range(5):
    fig(t + i * 0.1, X - 800 + i * 380, Y + 400, 0.5, face="happy"); fig(t + 0.05 + i * 0.1, X - 680 + i * 380, Y + 400, 0.5, face="happy")
    haekchen(A(6, "kamen ins") + i * 0.12, X - 740 + i * 380, Y + 120, 0.8)
t = S(6, "Niemand berichtete", "Zahl in Handschrift", "Eine große rote 0, eingekreist: ABGEWIESEN", ("zahl",), "exakt", num="0")
zahl2(t, X - 200, Y - 230, "0", 200); label(b, t + 0.5, "abgewiesen", X + 200, Y - 230, 80, INK)
t = S(6, "Jahre später", "Live-Strich", "Kamera fährt: Ortsmarke LONDON, darunter 383 PENDLER", ("ort", "zahl"), "exakt", num="383")
X, Y = pan(6, 4, t)
pin(b, t, X - 500, Y - 200, "London", RED, 70); label(b, A(6, "dreihundertachtzig"), "über 380 Pendler", X - 500, Y + 40, 60, INK)
t = S(6, "Und in einer Befragung", "100 Figuren", "Vier Figuren, eine davon rot: GESCHÄTZT NUR 1 VON 4", ("zahl",), "exakt", num="1 von 4")
figuren(t, X + 400, Y - 150, 4, cols=4, dx=140, dy=95, n_rot=1, t_rot=A(6, "Viertel")); label(b, A(6, "Viertel"), "geschätzt: nur 1 von 4", X + 400, Y + 40, 56, RED)
t = S(6, "Das Schwerste war", "Metapher verwandelt sich", "Eine hohe Stufe wird gezeichnet: DER ANFANG; die Hauptfigur steht davor", ("erklaerung",), "schema")
hero(t, X - 400, Y + 450, 0.8, face="worried"); b.s(t + 0.3, 0.5, poly((X - 200, Y + 450), (X - 200, Y + 200), (X + 400, Y + 200), (X + 400, Y + 450), n=5), INK, 9)
label(b, A(6, "der Anfang"), "der Anfang", X + 100, Y + 340, 64, RED)
t = S(6, "Kann man diese", "Mitmach-Test", "Kamera fährt: rotes Fragezeichen über der Hauptfigur: VERLERNEN?", ("erklaerung",), "schema", "frage:verlernen")
X, Y = pan(6, 5, t)
hero(t, X - 650, Y + 450, 1.0, face="worried"); label(b, t + 0.3, "verlernen?", X - 650, Y - 200, 70, RED)
t = S(6, "Gillian Sandstrom", "Studien-Karteikarte", "Karteikarte: 2022 · USA + Großbritannien · 286 Studierende", ("zeit", "ort", "zahl"), "exakt", num="286")
karteikarte(b, t + 0.2, X + 300, Y - 230, "2022", "USA + Großbritannien", "286 Studierende")
motion(6, "eine Art Schnitzeljagd", "phone", {"label": "SCHNITZELJAGD-APP", "app": "MISSION DES TAGES", "messages": [["Finde jemanden mit Kaffee in der Hand.", False], ["Oder mit auffälligen Schuhen.", False], ["Sprich ihn an!", False], ["Erledigt!", True]]}, 6.4,
       "Gezeichnetes Handy: Missionen FINDE JEMANDEN MIT KAFFEE – AUFFÄLLIGE SCHUHE – SPRICH IHN AN! – ERLEDIGT!", ("geschehen",), "exakt")
S(6, "Oder mit auffälligen", "Gezeichnetes Handy (`motion` phone)", "Im Handy erscheint die nächste Mission: ODER MIT AUFFÄLLIGEN SCHUHEN", ("geschehen",), "exakt")
t = S(6, "Am Ende rechneten", "Gewicht auf den Schultern", "Auf der Hauptfigur liegt ein Stein ERWARTE ABLEHNUNG – er schrumpft", ("gefuehl",), "exakt")
gewicht(b, X - 650, Y + 150, [(t, 1.0), (t + 2.5, 0.35)], t, label_txt="erwarte Ablehnung")
label(b, A(6, "trauten sich"), "mehr Zutrauen", X + 300, Y + 150, 60, RED)
t = S(6, "Und das hielt", "Tagesuhr", "Kalenderblatt: + 1 WOCHE", ("zeit",), "exakt", num="1 Woche")
kalender(t, X + 300, Y + 350, 320, 200, "+ 1 Woche")
t = S(6, "Aber Moment", "Mitmach-Test", "Ein Wetter-Symbol mit rotem Fragezeichen: SMALLTALK GAR NICHT SO SCHLECHT?", ("erklaerung",), "schema", "frage:smalltalk")
wetter(t, X + 750, Y - 350, 0.7); frage_rot(A(6, "gar nicht"), X + 880, Y - 250, 120)

# ===================== K7 Die Ehrenrettung des Smalltalks =====================
t = S(7, "Richtig", "Schlüsselwort erscheint", "Groß: DIE WENDUNG, rot unterstrichen", ("erklaerung",), "exakt")
X, Y = pan(7, 0, t)
schluesselwort(b, A(7, "Wendung"), X, Y - 300, "Die Wendung", 140)
t = S(7, "Smalltalk ist nicht", "Mythos durchstreichen", "Darunter: SMALLTALK = FEIND – rot durchgestrichen", ("erklaerung",), "exakt", "antwort:smalltalk")
streich(t, X, Y, "Smalltalk = Feind", 100, A(7, "Feind") + 0.3)
t = S(7, "Erinnerst du dich", "Live-Strich", "Kamera fährt: das kleine Aufnahmegerät aus Kapitel 2 kehrt zurück", ("erklaerung",), "schema")
X, Y = pan(7, 1, t)
rekorder(t, X - 500, Y - 100, 1.2)
motion(7, "Wer mehr Smalltalk", "flip", {"teaser": "Mehr Smalltalk …", "front": {"icon": "sad", "title": "weniger zufrieden?"}, "back": {"title": "kein Zusammenhang", "sub": "Milek u. a. 2018"}, "at": 1.8}, 5.0,
       "Notizzettel WENIGER ZUFRIEDEN? dreht sich um: Rückseite rot KEIN ZUSAMMENHANG", ("erklaerung",), "exakt")
t = S(7, "Und Gillian Sandstrom", "Studien-Karteikarte", "Karteikarte: 2014 · ein Café · Sandstrom & Dunn", ("zeit", "ort", "person"), "exakt", num="2014")
X, Y = pan(7, 2, t)
karteikarte(b, A(7, "Im Jahr"), X - 450, Y - 250, "2014", "ein Café", "Sandstrom & Dunn")
becher(A(7, "Café"), X + 450, Y - 150, 1.5)
S(7, "Im Jahr", "Studien-Karteikarte", "Die Karteikarte 2014 wird angeheftet, daneben ein Kaffeebecher", ("zeit",), "exakt", num="2014")
t = S(7, "Die einen sollten", "Zwei Wege", "Kamera fährt: links eine Figur hetzt an der Theke vorbei: EFFIZIENT", ("geschehen",), "exakt")
X, Y = pan(7, 3, t)
zwei_wege(b, t, X, Y, "effizient", "plaudern", 820, 80)
walker(b, t + 0.3, t + 2.0, X - 800, X - 350, Y + 400, 0.8, hide=t + 2.0); fig(t + 2.0, X - 350, Y + 400, 0.8, face="neutral")
t = S(7, "Die anderen sollten", "Experiment nachgespielt", "Rechts: Figur lächelt, ein Auge (Blickkontakt), kleine Sprechblasen mit der Bedienung", ("geschehen",), "exakt")
fig(t, X + 300, Y + 400, 0.8, face="happy"); fig(t + 0.1, X + 650, Y + 400, 0.8, face="happy")
eye(b, A(7, "Blickkontakt"), X + 470, Y - 80, 0.8, INK); sprechblasen(A(7, "plaudern", 1) if False else A(7, "kurz mit"), X + 330, Y + 20, 2, 280)
t = S(7, "Die Plaudernden", "Pose wechselt", "Über der rechten Figur: rote Sonne, BESSERE LAUNE", ("gefuehl",), "exakt")
label(b, t, "bessere Laune", X + 470, Y - 250, 62, RED)
t = S(7, "Und sie fühlten", "Live-Strich", "Unter BESSERE LAUNE erscheinen ein rotes Herz und das Wort ZUGEHÖRIG", ("gefuehl",), "schema")
heart(b, t, X + 300, Y - 160, 0.45)
label(b, t + 0.3, "zugehörig", X + 640, Y - 150, 54, INK)
t = S(7, "Ein paar Sätze", "Live-Strich", "Links unten kleine Sprechblasen: EIN PAAR SÄTZE = UNTERSCHIED", ("erklaerung",), "schema")
label(b, t, "ein paar Sätze machen", X - 450, Y - 250, 50, INK); label(b, t + 0.5, "einen Unterschied", X - 450, Y - 180, 54, RED)
t = S(7, "Und in den Experimenten", "Ursache-Wirkungs-Kette", "Kamera fährt: eine Wetter-Sprechblase, ein Pfeil führt treppab zu einem Herz: VON SELBST TIEFER", ("erklaerung",), "schema")
X, Y = pan(7, 4, t)
wetter(t, X - 600, Y - 250, 0.7); arrow(b, t + 0.6, X - 450, Y - 150, X - 150, Y + 50, RED, 7); heart(b, t + 1.0, X - 50, Y + 100, 0.5)
label(b, A(7, "von selbst"), "von selbst tiefer", X - 300, Y + 300, 58, INK)
motion(7, "Smalltalk ist also nicht", "flow", {"label": "SMALLTALK IST DIE TÜR", "nodes": [{"icon": "person", "label": "Wetter"}, {"icon": "heart", "label": "kurzer Draht"}, {"icon": "happy", "label": "echtes Gespräch"}], "packet": "doc"}, 5.6,
       "Gedankenwolken-Ablauf: WETTER → KURZER DRAHT → ECHTES GESPRÄCH", ("erklaerung",), "schema")
t = S(7, "Er ist die Tür", "Metapher verwandelt sich", "Eine gezeichnete Tür, darauf SMALLTALK", ("erklaerung",), "schema")
door(b, t, X + 450, Y + 450, "Smalltalk")
t = S(7, "Das Problem ist nicht", "Live-Strich", "Die Tür geht auf: ein schräger Spalt wird gezeichnet", ("geschehen",), "schema")
b.s(t, 0.4, poly((X + 340, Y + 450), (X + 250, Y + 400), (X + 250, Y + 70), (X + 340, Y + 120), n=4), INK, 7)
t = S(7, "Das Problem ist, dass", "Hauptfigur (blaue Locke, oranger Schal)", "Die Hauptfigur bleibt im Türrahmen stehen: STEHEN BLEIBEN", ("geschehen",), "exakt")
hero(t, X + 450, Y + 450, 0.75, face="worried"); label(b, A(7, "Türrahmen"), "im Türrahmen stehen bleiben", X + 300, Y - 330, 50, RED)
t = S(7, "Eine Grenze nennen", "Studien-Karteikarte", "Kamera fährt: Schild GRENZE DER STUDIEN", ("erklaerung",), "schema")
X, Y = pan(7, 5, t)
label(b, t, "Grenze der Studien", X, Y - 400, 70, RED)
t = S(7, "In ihren Versuchen", "Experiment nachgespielt", "Zwei Figuren halten dieselbe Fragekarte: ÜBUNG", ("geschehen",), "schema")
fig(t, X - 700, Y + 300, 0.6, face="happy"); fig(t + 0.1, X - 450, Y + 300, 0.6, face="happy")
karte_frage(A(7, "dieselben"), X - 575, Y - 120, "dieselben Fragen", 380, 110, INK, 40); label(b, t + 0.3, "Übung", X - 575, Y - 250, 54, GREY)
t = S(7, "Eine tiefe Frage", "Experiment nachgespielt", "Rechts eine Supermarkt-Schlange: ein Fremder fragt WANN HAST DU ZULETZT GEWEINT? – die Hauptfigur erschrickt", ("geschehen",), "exakt")
for i in range(3): fig(t + i * 0.1, X + 200 + i * 220, Y + 450, 0.7, hero=(i == 1), face="worried" if i == 1 else "neutral")
bubble(b, t + 0.4, X + 450, Y - 150, 600, 150, "Wann hast du zuletzt geweint?", 42, RED, tail=(1, 1))
label(b, A(7, "Supermarkt"), "Supermarkt", X + 420, Y + 520, 44, GREY)
t = S(7, "Wie kommt man", "Mitmach-Test", "Kleine Tür mit rotem Fragezeichen: OHNE ZU ÜBERRUMPELN?", ("erklaerung",), "schema", "frage:wie")
door(b, t, X - 150, Y + 450, None); frage_rot(A(7, "überrumpeln"), X - 150, Y + 200, 120)

# ===================== K8 Eine Stufe tiefer =====================
t = S(8, "Drei Schritte", "Ursache-Wirkungs-Kette", "Eine Treppe mit drei Stufen 1 – 2 – 3", ("zahl",), "exakt", num="3")
X, Y = pan(8, 0, t)
treppe(t, X - 650, Y + 450, 3, 420, 170, ["1", "2", "3"])
t = S(8, "Erstens: Fang", "Hauptfigur (blaue Locke, oranger Schal)", "Auf Stufe 1: Hauptfigur und ein Wetter-Symbol: SMALLTALK", ("geschehen",), "schema")
hero(t, X - 440, Y + 280, 0.6, face="happy"); wetter(t + 0.3, X - 440, Y - 50, 0.5)
t = S(8, "Das Wetter ist", "Live-Strich", "Grüner bzw. roter Haken: GUTER ANFANG", ("erklaerung",), "schema")
haekchen(t, X - 650, Y - 300, 1.2); label(b, t + 0.3, "guter Anfang", X - 420, Y - 300, 52, INK)
t = S(8, "Nur kein gutes", "Mythos durchstreichen", "Daneben: GUTES ENDE – rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 200, Y - 300, "gutes Ende", 60, t + 0.6)
t = S(8, "Zweitens: Geh", "Ursache-Wirkungs-Kette", "Pfeil von Stufe 1 auf Stufe 2: EINE STUFE TIEFER", ("erklaerung",), "schema")
arrow(b, t, X - 380, Y + 120, X - 60, Y - 30, RED, 7); label(b, t + 0.3, "eine Stufe", X + 300, Y - 150, 54, RED)
t = S(8, "nicht gleich zehn", "Mythos durchstreichen", "Rechts eine riesige 10-Stufen-Treppe, rot durchgestrichen", ("erklaerung",), "schema")
treppe(t, X + 550, Y + 450, 6, 60, 80); kreuz(t + 1.2, X + 730, Y + 230, 3.0)
motion(8, "Statt: Wie war", "phone", {"label": "EINE STUFE TIEFER", "app": "CHAT", "messages": [["Wie war dein Wochenende?", True], ["Gut.", False], ["Was war das Schönste daran?", True], ["Oh! Ich war endlich am See …", False]]}, 6.4,
       "Gezeichnetes Handy: WIE WAR DEIN WOCHENENDE? – GUT. – WAS WAR DAS SCHÖNSTE DARAN? – OH! ICH WAR ENDLICH AM SEE …", ("geschehen",), "exakt")
S(8, "frag lieber", "Gezeichnetes Handy (`motion` phone)", "Im Handy erscheint die tiefere Frage: WAS WAR DAS SCHÖNSTE DARAN?", ("geschehen",), "exakt")
t = S(8, "Statt: Was machst", "Zwei Wege", "Kamera fährt: WAS MACHST DU BERUFLICH? durchgestrichen, darunter rot WAS MAGST DU AN DEINER ARBEIT?", ("geschehen",), "exakt")
X, Y = pan(8, 1, t)
streich(t, X, Y - 300, "Was machst du beruflich?", 64, A(8, "frag", 1) + 0.2)
karte_frage(A(8, "Was magst"), X, Y - 80, "Was magst du an deiner Arbeit am meisten?", 1100, 140, RED, 50)
t = S(8, "Kleine Änderung", "Pose wechselt", "Zwei Figuren, die vorher steif standen, lachen jetzt: GANZ ANDERES GESPRÄCH", ("geschehen",), "schema")
fig(t, X - 250, Y + 450, 0.8, face="happy"); fig(t + 0.1, X + 250, Y + 450, 0.8, face="happy"); label(b, t + 0.4, "ganz anderes Gespräch", X, Y + 150, 60, INK)
motion(8, "So funktionieren auch", "stack", {"label": "ARON U. A. 1997", "cards": [["Fragen-Set 1", "leicht"], ["Fragen-Set 2", "persönlicher"], ["Fragen-Set 3", "tief"]], "symbol": "?", "question": "Näher als nach Smalltalk?"}, 5.6,
       "Studien-Stapel: ARON U. A. 1997 – drei Fragen-Sets, leicht → persönlicher → tief; Frage NÄHER ALS NACH SMALLTALK?", ("erklaerung", "zeit"), "exakt", num="1997")
S(8, "Die Fragen werden", "Studien-Stapel (`motion` stack)", "Die dritte Karte FRAGEN-SET 3: TIEF legt sich oben auf", ("erklaerung",), "exakt")
t = S(8, "Fremde, die sie", "Experiment nachgespielt", "Kamera fährt: links zwei Figuren eng beieinander mit Herz (36 FRAGEN), rechts zwei weit auseinander mit Wetter (SMALLTALK)", ("vergleich",), "exakt", "antwort:aron")
X, Y = pan(8, 2, t)
fig(t, X - 600, Y + 450, 0.8, face="happy"); fig(t + 0.1, X - 420, Y + 450, 0.8, face="happy"); heart(b, t + 0.3, X - 510, Y + 50, 0.5); label(b, t + 0.4, "36 Fragen", X - 510, Y - 120, 56, RED)
tt = A(8, "nur Smalltalk"); fig(tt, X + 250, Y + 450, 0.8); fig(tt + 0.1, X + 750, Y + 450, 0.8); wetter(tt + 0.3, X + 500, Y + 50, 0.5); label(b, tt + 0.4, "nur Smalltalk", X + 500, Y - 120, 56, INK)
t = S(8, "Drittens: Erzähl", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur erzählt selbst etwas, Sprechblase mit einem Buch", ("geschehen",), "schema")
X, Y = pan(8, 3, t)
hero(t, X - 600, Y + 450, 1.0, face="happy"); bubble(b, t + 0.2, X - 300, Y - 200, 400, 200, None, 50, INK, tail=(-1, 1)); buch_klein(t + 0.6, X - 300, Y - 200, 0.35)
t = S(8, "Nicholas Epley sagt", "Studien-Karteikarte", "Zitat-Karte in Handschrift: MENSCHEN ERWIDERN, WAS SIE BEKOMMEN. – Epley (sinngemäß)", ("person",), "exakt")
karte_frage(t, X + 350, Y - 250, "Menschen erwidern, was sie bekommen.", 900, 150, INK, 46); label(b, t + 0.8, "Nicholas Epley (sinngemäß)", X + 550, Y - 120, 40, GREY)
t = S(8, "Wer etwas Echtes", "Ursache-Wirkungs-Kette", "Zwei Pfeile hin und zurück zwischen zwei Figuren, auf jedem ein kleines Herz", ("erklaerung",), "schema")
fig(t, X + 600, Y + 450, 0.9, face="happy")
arrow(b, t + 0.2, X - 350, Y + 150, X + 450, Y + 150, RED, 7); arrow(b, A(8, "zurück"), X + 450, Y + 250, X - 350, Y + 250, INK, 7)
heart(b, t + 0.5, X + 50, Y + 80, 0.35); heart(b, A(8, "zurück") + 0.3, X + 50, Y + 320, 0.35)
t = S(8, "Und wenn du dich", "Pose wechselt", "Kamera fährt: die Hauptfigur zögert, Denkblase ZU PERSÖNLICH?", ("gefuehl",), "schema", "frage:heikel")
X, Y = pan(8, 4, t)
hero(t, X - 600, Y + 450, 1.0, face="worried"); gedanke(t + 0.3, X - 550, Y - 220, 480, 170, "zu persönlich?", 52, INK, X - 590, Y + 40)
t = S(8, "Im Jahr zweitausendeinundzwanzig", "Studien-Karteikarte", "Karteikarte: 2021 · Hart u. a. · heikle Fragen", ("zeit", "person"), "exakt", num="2021")
karteikarte(b, t + 0.2, X + 350, Y - 250, "2021", "Hart u. a.", "heikle Fragen")
t = S(8, "Wer heikle Fragen", "Zwei Wege", "Darunter: Fragende schwitzt (ERWARTET: GANZ SCHLIMM), Antwortende entspannt (ERLEBT: HALB SO WILD)", ("vergleich",), "schema", "antwort:heikel")
fig(t, X + 100, Y + 450, 0.7, face="worried"); fig(t + 0.1, X + 600, Y + 450, 0.7, face="happy")
traene(t + 0.3, X + 170, Y + 120, 0.5, GREY); label(b, t + 0.4, "erwartet: schlimm", X + 100, Y + 30, 44, INK); label(b, A(8, "unangenehm"), "erlebt: halb so wild", X + 600, Y + 30, 44, RED)
t = S(8, "Und noch ein", "Gewicht auf den Schultern", "Kamera fährt: die Hauptfigur sitzt auf dem Sofa, leerer Akku: EIN HALLO GENÜGT", ("gefuehl",), "schema")
X, Y = pan(8, 5, t)
sofa(t, X - 300, Y + 450, 0.9); sitzende(t + 0.4, X - 300, Y + 380, 0.8, True, "neutral")
battery(b, A(8, "Kraft"), X + 450, Y - 150); battery_fill(b, X + 450, Y - 150, A(8, "Kraft"), A(8, "Kraft") + 1.0, 0.6, 0.15)
bubble(b, A(8, "freundliches"), X + 300, Y + 150, 420, 140, "Hallo!", 60, INK)

# ===================== K9 Schluss =====================
t = S(9, "Montagmorgen", "Board-Panorama", "Kamera fährt: die Kaffeeküche aus dem Hook kehrt zurück, die Kollegin kommt herein", ("ort", "zeit"), "exakt")
X, Y = pan(9, 0, t)
kueche(t - 0.2, X, Y + 450); hero(t + 0.2, X - 150, Y + 450, 1.0, face="happy"); kalender(t + 0.4, X + 80, Y - 400, 240, 200, "Montag")
walker(b, A(9, "Deine Kollegin"), A(9, "Deine Kollegin") + 1.4, X + 1000, X + 420, Y + 450, 1.0, hide=A(9, "Deine Kollegin") + 1.4); fig(A(9, "Deine Kollegin") + 1.4, X + 420, Y + 450, 1.0, face="happy")
S(9, "Deine Kollegin", "Figur bewegt sich", "Die Kollegin läuft herein", ("geschehen",), "exakt")
t = S(9, "Und, wie war", "Live-Strich", "Sprechblase der Kollegin: WIE WAR DEIN WOCHENENDE?", ("geschehen",), "exakt")
bubble(b, t, X + 560, Y - 300, 560, 150, "Wie war dein Wochenende?", 46, INK, tail=(-1, 1))
t = S(9, "Diesmal sagst", "Pose wechselt", "Sprechblase der Hauptfigur: RUHIG. ABER ICH HABE ENDLICH WIEDER GELESEN. – daneben ein Buch", ("geschehen",), "exakt")
bubble(b, A(9, "Ruhig"), X - 150, Y - 90, 500, 150, "Endlich wieder gelesen!", 44, INK, tail=(1, 1)); buch_klein(A(9, "Buch"), X + 190, Y - 110, 0.3)
t = S(9, "Und was war", "Live-Strich", "Zweite Sprechblase, rot: UND WAS WAR DAS SCHÖNSTE AN DEINEM?", ("geschehen",), "exakt", "antwort:frage")
bubble(b, t, X + 590, Y - 470, 700, 120, "Und was war das Schönste an deinem?", 36, RED, tail=(-1, 1))
t = S(9, "Vielleicht bleibt", "Live-Strich", "Kleines Wetter-Symbol erscheint …", ("gefuehl",), "stimmung")
wetter(t, X + 720, Y - 110, 0.5)
t = S(9, "Vielleicht aber", "Metapher verwandelt sich", "… und daneben ein rotes Herz", ("gefuehl",), "schema")
heart(b, t, X + 880, Y - 100, 0.4)
t = S(9, "Jetzt kennst du", "Schlüsselwort erscheint", "Kamera fährt: beide Karten aus dem Hook sind aufgedeckt: DENKFEHLER = WIR UNTERSCHÄTZEN DAS INTERESSE ANDERER", ("erklaerung",), "exakt")
X, Y = pan(9, 1, t)
karte_frage(t, X, Y - 250, "Denkfehler: Wir unterschätzen das Interesse anderer.", 1300, 160, INK, 50)
t = S(9, "Und du kennst", "Schlüsselwort erscheint", "Zweite Karte: 1 FRAGE: WAS WAR DAS SCHÖNSTE DARAN?", ("erklaerung",), "exakt")
karte_frage(t, X, Y + 50, "1 Frage: Was war das Schönste daran?", 1100, 160, RED, 52)
t = S(9, "Jetzt bist du", "Mitmach-Test", "Kamera fährt: ein großes Kommentarfeld wird gezeichnet, darin die Frage", ("geschehen",), "schema")
X, Y = pan(9, 2, t)
comment_box(b, t, X, Y - 80)
label(b, A(9, "Welche Frage"), "Welche Frage hat dich lange", X, Y - 120, 42, INK)
t = S(9, "über die du", "Live-Strich", "Im Kommentarfeld rot: NACHDENKEN LASSEN?", ("geschehen",), "schema")
label(b, t, "nachdenken lassen?", X, Y - 40, 46, RED)
t = S(9, "Schreib sie", "Pose wechselt", "Die Hauptfigur tippt auf einem Handy: IN DIE KOMMENTARE", ("geschehen",), "schema")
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


# ---------- Zusätzliche Bild-Ereignisse (Bild-Drehbuch: max. 6 s ohne neues Ereignis) ----------
MS, MB, MG = "Studien-Stapel (`motion` stack)", "Schraffur-Balken (`motion` bars)", "Strichmännchen-Raster (`motion` grid)"
t = S(2, "Matthias Mehl", "Live-Strich", "Unter der Karteikarte grau: MATTHIAS MEHL U. A., University of Arizona", ("person",), "exakt")
t = S(2, "ein kleines Aufnahmegerät", "Live-Strich", "Das Aufnahmegerät landet in der Hand der Hauptfigur, roter Punkt blinkt", ("geschehen",), "exakt")
S(2, "Diesmal mit", MS, "Die zweite Karte MILEK U. A. 2018 · 486 PERS. erscheint im Stapel", ("zahl",), "exakt", num="486")
t = S(2, "warum führen", "Schlüsselwort erscheint", "Über der Kaffeeküche rot: WARUM NICHT MEHR DAVON?", ("erklaerung",), "schema")
t = S(3, "Ihre Studie erschien", "Live-Strich", "Auf der Karteikarte wird das Jahr 2022 rot unterstrichen", ("zeit",), "exakt")
X, Y = v.P(3, 0); b.s(t, 0.3, line(X - 560, Y - 190, X - 340, Y - 195, n=8), RED, 6)
t = S(3, "Wie unangenehm wäre", "Mitmach-Test", "Die Skala 0–10 wird unter der Frage gezogen", ("geschehen",), "exakt")
t = S(4, "Hundertzwanzig Menschen", "Studien-Karteikarte", "Die Karte 120 MENSCHEN · 2 GESPRÄCHE wird angeheftet", ("zahl",), "exakt", num="120")
t = S(4, "Wo genau", "Blick in den Kopf", "Eine rote Lupe gleitet über den Kopf: WO SITZT DER FEHLER?", ("erklaerung",), "schema")
t = S(5, "sollten die Teilnehmenden", "Live-Strich", "Unter der Karteikarte: 2 VORHERSAGEN – zwei Kästchen werden gezeichnet", ("erklaerung",), "schema")
X, Y = v.P(5, 0); label(b, t, "2 Vorhersagen", X + 450, Y + 120, 56, INK); kaestchen(t + 0.3, X + 450, Y + 230, 2, 140, 90)
S(5, "auf einer Skala", MB, "Unter den Balken erscheint die Skala 0–10", ("zahl",), "exakt")
S(5, "wählte mehr tiefe", "Experiment nachgespielt", "Vor der fürsorglichen Seite stapeln sich drei rote Fragekarten", ("vergleich",), "schema")
S(5, "wählte tiefere", "Experiment nachgespielt", "Neben dem Zettel MENSCHEN UNTERSCHÄTZEN ANDERE wird ein Haken gesetzt", ("vergleich",), "schema")
X, Y = v.P(5, 4); haekchen(A(5, "wählte tiefere"), X - 420, Y + 450, 1.0)
S(5, "Er zeigt sich schon", "Live-Strich", "Neben dem Kopf der Hauptfigur kleine Atem-Striche: sie holt Luft", ("geschehen",), "schema")
X, Y = v.P(5, 5); b.many(A(5, "Er zeigt sich schon"), 0.3, [line(X - 320, Y + 150 + i * 30, X - 270, Y + 140 + i * 35, n=3) for i in range(3)], GREY, 5)
S(6, "Und ihren Fragebogen", "Live-Strich", "Haken erscheinen nacheinander über allen fünf Paaren", ("geschehen",), "exakt")
S(6, "dasselbe Muster", "Live-Strich", "Neben LONDON: gleiches Muster – ein Gleichheitszeichen", ("vergleich",), "schema")
X, Y = v.P(6, 4); gleich(A(6, "dasselbe Muster"), X - 150, Y - 200, RED)
S(6, "Mit einem Spiel", "Live-Strich", "Neben der Hauptfigur wird ein Handy gezeichnet: SPIEL", ("geschehen",), "schema")
X, Y = v.P(6, 5); phone(b, A(6, "Mit einem Spiel"), X - 300, Y + 260, 0.6); label(b, A(6, "Mit einem Spiel") + 0.3, "Spiel", X - 300, Y + 60, 50, RED)
S(6, "und trauten sich", "Gewicht auf den Schultern", "Der Stein ist klein geworden, daneben rot: MEHR ZUTRAUEN", ("gefuehl",), "exakt")
S(6, "Wenn schon ein", "Live-Strich", "Kleine Sprechblase KURZES GESPRÄCH neben dem Wetter-Symbol", ("erklaerung",), "schema")
X, Y = v.P(6, 5); bubble(b, A(6, "Wenn schon ein"), X + 720, Y + 10, 340, 110, "kurzes Gespräch", 40, INK)
S(7, "Viele flache", "Ursache-Wirkungs-Kette", "Der rote Pfeil zieht von der Wetter-Wolke nach unten zum Herz", ("erklaerung",), "schema")
S(7, "Beide hatten", "Experiment nachgespielt", "Beide Figuren halten dieselbe Karte DIESELBEN FRAGEN hoch", ("geschehen",), "schema")
S(7, "im Supermarkt", "Live-Strich", "Unter der Schlange grau: SUPERMARKT", ("ort",), "exakt")
S(8, "aus dem Jahr", MS, "Unter dem Stapel erscheint ARON U. A. 1997", ("zeit",), "exakt", num="1997")
S(8, "näher als Fremde", "Experiment nachgespielt", "Links rückt das Paar mit dem Herz zusammen: NÄHER", ("vergleich",), "exakt")
S(8, "Niemand muss", "Live-Strich", "Die Hauptfigur lehnt sich auf dem Sofa zurück", ("gefuehl",), "schema")
S(8, "Wenn dir gerade", "Gewicht auf den Schultern", "Der Akku neben dem Sofa leert sich auf rot", ("gefuehl",), "schema")
S(9, "Aber ich habe", "Live-Strich", "Neben der Sprechblase wird ein Buch gezeichnet", ("geschehen",), "exakt")
S(9, "Wir unterschätzen", "Schlüsselwort erscheint", "In der ersten Karte wird WIR UNTERSCHÄTZEN rot unterstrichen", ("erklaerung",), "exakt")
X, Y = v.P(9, 1); b.s(A(9, "Wir unterschätzen") + 0.3, 0.4, line(X - 380, Y - 200, X + 120, Y - 205, n=8), RED, 7)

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
    if "--zug" in sys.argv:
        print(ZUG_T[0]); sys.exit(0)
    if "--drehbuch" in sys.argv:
        drehbuch(); sys.exit(0)
    MO.build(v.dir)
    v.render()

