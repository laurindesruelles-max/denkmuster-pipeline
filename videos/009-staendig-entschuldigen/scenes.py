"""Denkmuster 009 – Die Psychologie von Menschen, die sich ständig entschuldigen.
Szenen mit engine/kit.py + engine/bausteine.py (ein Satz = ein Bild, Wortzeiten aus vo/k*.json).
Jede Einstellung wird mit S(...) gesetzt – daraus entsteht bilddrehbuch.json (python3 scenes.py --drehbuch).
Sounds: assets/sfx + Laurins Goldsmith-Sounds als gs_*.wav + dm_regen.wav (DM_SFX=/home/claude/dm_sfx, siehe INFO.md)."""
import os, sys, math, json
import cairo
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_, "..", "..", "engine"))
from kit import *
from bausteine import *

TITLES = [None, "Sorry wegen des Regens", "Die unsichtbare Schwelle", "Sumimasen", "Was dein Sorry verrät",
          "Vom Satz zum Reflex", "Die Macht des Nein", "Danke statt Sorry", "Die gute Entschuldigung", None]
v = Video(__file__, titles=TITLES, music_plan=[1, 2, 3, 4, 2, 1, 3, 4, 2, 5], hook_music_from=7.0)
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
def kuehltheke(t, x, y, w=900, h=520):
    """Kühltheke im Supermarkt (Unterkante y): Rahmen, Regalböden, kleine Packungen."""
    b.s(t, 0.6, rect(x - w / 2, y - h, w, h), INK, 8)
    for r in range(3):
        yy = y - h + 40 + (r + 1) * (h - 80) / 3
        b.s(t + 0.3 + r * 0.05, 0.2, line(x - w / 2, yy, x + w / 2, yy, n=12), GREY, 5)
        for c in range(6):
            b.s(t + 0.5 + r * 0.06 + c * 0.02, 0.08, rect(x - w / 2 + 40 + c * (w - 80) / 6, yy - 70, (w - 80) / 6 - 30, 60), GREY, 4)
    b.txt(t + 0.6, 0.3, "Kühlregal", x, y - h - 30, 52, GREY)

def wagen(t, x, y, s=1.0):
    """Einkaufswagen von der Seite (Räder auf y), Griff rechts."""
    b.many(t, 0.5, [poly((x - 160 * s, y - 230 * s), (x + 150 * s, y - 230 * s), (x + 110 * s, y - 80 * s), (x - 130 * s, y - 80 * s), closed=True, n=5),
                    line(x + 150 * s, y - 230 * s, x + 210 * s, y - 280 * s, n=3), line(x - 130 * s, y - 80 * s, x - 140 * s, y - 30 * s, n=3),
                    line(x + 110 * s, y - 80 * s, x + 100 * s, y - 30 * s, n=3), line(x - 150 * s, y - 30 * s, x + 110 * s, y - 30 * s, n=6)], INK, 7)
    b.many(t + 0.4, 0.2, [circle(x - 120 * s, y - 10 * s, 20 * s, n=10), circle(x + 90 * s, y - 10 * s, 20 * s, n=10)], INK, 6)
    for i in range(4): b.s(t + 0.45 + i * 0.03, 0.06, line(x - 100 * s + i * 65 * s, y - 220 * s, x - 90 * s + i * 60 * s, y - 90 * s, n=3), GREY, 4)

def wolke_regen(t, x, y, s=1.0, n=7):
    cloud(b, t, x, y, s, INK)
    for i in range(n):
        xx = x - 150 * s + i * 50 * s
        b.s(t + 0.4 + i * 0.05, 0.1, line(xx, y + 90 * s, xx - 15 * s, y + 150 * s, n=3), GREY, 5)
        b.s(t + 0.6 + i * 0.05, 0.1, line(xx + 20 * s, y + 180 * s, xx + 5 * s, y + 240 * s, n=3), GREY, 5)

def bahnsteig(t, x, y, w=1500):
    """Bahnsteig mit Dach und Schild BAHNHOF (Boden y)."""
    gleis(t, x, y, w)
    b.many(t + 0.3, 0.5, [line(x - w / 2 + 100, y - 520, x + w / 2 - 100, y - 520, n=16), line(x - w / 2 + 160, y - 520, x - w / 2 + 160, y, n=6),
                          line(x + w / 2 - 160, y - 520, x + w / 2 - 160, y, n=6)], INK, 8)
    b.s(t + 0.7, 0.3, rect(x - 150, y - 480, 300, 80), INK, 6); b.txt(t + 0.9, 0.3, "Bahnhof", x, y - 422, 54, INK)

def laptop(t, x, y, s=1.0):
    b.many(t, 0.5, [rect(x - 220 * s, y - 300 * s, 440 * s, 280 * s), poly((x - 280 * s, y), (x - 220 * s, y - 20 * s), (x + 220 * s, y - 20 * s), (x + 280 * s, y), closed=True, n=4)], INK, 8)

def kaestchen(t, x, y, n, dx=110, sz=80, col=INK):
    for i in range(n): b.s(t + i * 0.05, 0.12, rect(x - (n - 1) * dx / 2 + i * dx - sz / 2, y - sz / 2, sz, sz), col, 6)

def haekchen(t, x, y, s=1.0, col=RED):
    b.s(t, 0.25, poly((x - 30 * s, y), (x - 8 * s, y + 25 * s), (x + 35 * s, y - 35 * s), n=5), col, 10)

def kreuz(t, x, y, s=1.0, col=RED):
    b.many(t, 0.25, [line(x - 25 * s, y - 25 * s, x + 25 * s, y + 25 * s, n=3), line(x + 25 * s, y - 25 * s, x - 25 * s, y + 25 * s, n=3)], col, 9)

def schild(t, x, y, s=1.0):
    """Schutzschild (Sicherheitsverhalten)."""
    b.s(t, 0.5, poly((x, y - 150 * s), (x + 120 * s, y - 100 * s), (x + 100 * s, y + 60 * s), (x, y + 150 * s), (x - 100 * s, y + 60 * s), (x - 120 * s, y - 100 * s), closed=True, n=5), INK, 8)

def baustein(t, x, y, txt, w=560, h=86, col=INK, size=46):
    b.s(t, 0.3, rect(x - w / 2, y - h / 2, w, h), col, 7); b.txt(t + 0.2, 0.3, txt, x, y + size * 0.32, size, col)

def becher(t, x, y, s=1.0):
    b.many(t, 0.4, [poly((x - 50 * s, y - 120 * s), (x - 40 * s, y), (x + 40 * s, y), (x + 50 * s, y - 120 * s), n=4), arc(x + 55 * s, y - 70 * s, 30 * s, -1.4, 1.4, n=10)], INK, 7)
    for i in range(3): b.s(t + 0.4 + i * 0.1, 0.2, bez((x - 20 * s + i * 20 * s, y - 140 * s), (x - 35 * s + i * 20 * s, y - 170 * s), (x - 5 * s + i * 20 * s, y - 190 * s), (x - 20 * s + i * 20 * s, y - 220 * s), n=8), GREY, 4)

def gleich(t, x, y, col=INK):
    b.many(t, 0.2, [line(x - 40, y - 15, x + 40, y - 15, n=3), line(x - 40, y + 15, x + 40, y + 15, n=3)], col, 9)

REGEN_T = []
def regen_ton(t):
    """Leiser Regen unter der Bahnhofs-Szene: wird erst in master.py eingemischt (nach Gemini-Casting)."""
    REGEN_T.append(t)

# ===================== K0 Hook =====================
X, Y = v.P(0, 0)
t = S(0, "Jemand rempelt", "Hauptfigur (blaue Locke, oranger Schal)", "Die Hauptfigur steht im Supermarkt, ein Mann rempelt sie von rechts an", ("geschehen",), "exakt")
hero(t, X - 250, Y + 450, 1.0, face="worried"); fig(t + 0.3, X + 350, Y + 450, 1.0, face="neutral", pose="walk")
b.many(t + 0.8, 0.2, [line(X - 120, Y - 40, X - 60, Y - 70, n=2), line(X - 110, Y + 10, X - 40, Y + 0, n=2), line(X - 120, Y + 60, X - 60, Y + 80, n=2)], RED, 6)
t = S(0, "Und du sagst", "Schlüsselwort erscheint", "Über der Hauptfigur eine rote Sprechblase: ENTSCHULDIGUNG!", ("geschehen",), "exakt", "frage:warum")
bubble(b, t, X - 450, Y - 300, 560, 170, "Entschuldigung!", 66, RED)
t = S(0, "Du stehst im", "Live-Strich", "Kamera fährt: ein Kühlregal im Supermarkt, die Hauptfigur davor", ("ort",), "exakt")
X, Y = pan(0, 1, t)
kuehltheke(t, X - 500, Y + 300, 760, 520); hero(t + 0.4, X + 100, Y + 450, 0.9, face="neutral")
t = S(0, "Ein Mann schiebt", "Figur bewegt sich", "Ein Mann schiebt einen Einkaufswagen von rechts gegen ihre Ferse", ("geschehen",), "exakt")
walker(b, t, t + 2.2, X + 1000, X + 700, Y + 470, 0.9)
wagen(t + 0.2, X + 420, Y + 470, 0.8)
t = S(0, "gegen deine Ferse", "Live-Strich", "Roter Aufprall-Strich an der Ferse: AUTSCH", ("geschehen",), "exakt")
b.many(t, 0.2, [line(X + 200, Y + 420, X + 160, Y + 380, n=2), line(X + 200, Y + 450, X + 150, Y + 450, n=2), line(X + 200, Y + 480, X + 160, Y + 510, n=2)], RED, 7)
label(b, t + 0.2, "autsch", X + 190, Y + 300, 50, RED)
t = S(0, "Und bevor du", "Blick in den Kopf", "Die Hauptfigur dreht sich um, Sprechblase: OH, ENTSCHULDIGUNG!", ("geschehen",), "exakt")
bubble(b, A(0, "Oh"), X + 250, Y - 330, 560, 170, "Oh, Entschuldigung!", 60, RED, tail=(-1, 1))
t = S(0, "Du. Nicht er", "Ursache-Wirkungs-Kette", "Rote Pfeile: DU zeigt auf die Hauptfigur, NICHT ER auf den Mann", ("erklaerung",), "exakt")
arrow(b, t, X - 50, Y - 90, X + 60, Y + 100, RED, 7); label(b, t, "du", X - 80, Y - 110, 70, RED)
arrow(b, A(0, "Nicht er"), X + 720, Y - 90, X + 710, Y + 100, INK, 7); label(b, A(0, "Nicht er"), "nicht er", X + 720, Y - 110, 60, INK)
motion(0, "Später schreibst", "phone", {"label": "SPÄTER, PER MAIL", "app": "POSTAUSGANG", "messages": [["Sorry, kurze Frage …", True], ["Sorry für die späte Antwort!", True], ["Sorry, falls das blöd klingt.", True]]}, 6.0,
       "Gezeichnetes Handy: drei eigene Nachrichten SORRY, KURZE FRAGE – SORRY FÜR DIE SPÄTE ANTWORT – SORRY, FALLS DAS BLÖD KLINGT", ("geschehen",), "exakt")
t = S(0, "Kennst du das", "Pose wechselt", "Kamera fährt: die Hauptfigur am Laptop, um sie herum viele kleine SORRY", ("gefuehl",), "schema")
X, Y = pan(0, 2, t)
laptop(t, X - 300, Y + 300, 1.0); hero(t + 0.3, X - 750, Y + 470, 0.9, face="worried")
for i, (dx, dy) in enumerate([(200, -350), (500, -200), (300, -50), (650, -420), (700, 50), (150, 120)]):
    b.txt(t + 0.5 + i * 0.25, 0.3, "sorry", X + dx, Y + dy, 48 + i * 6, GREY if i % 2 else INK)
t = S(0, "Warum entschuldigen", "Blick in den Kopf", "Kamera fährt: ein Kopf im Profil, darin ein großes rotes Fragezeichen: WARUM FÜR ALLES?", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(0, 3, t)
head_profile(b, t - 0.2, X - 450, Y + 120, 300, INK, 10, 0.6); frage_rot(t + 0.4, X - 430, Y + 40, 260)
label(b, t + 0.6, "Warum für alles?", X + 350, Y - 250, 80, INK)
t = S(0, "Sogar für Dinge", "Schlüsselwort erscheint", "Darunter rot: SOGAR OHNE SCHULD", ("erklaerung",), "schema")
label(b, t + 0.2, "sogar ohne eigene Schuld", X + 350, Y - 120, 64, RED)
t = S(0, "Ist das Höflichkeit", "Mitmach-Test", "Drei Kästchen nebeneinander: HÖFLICHKEIT? – UNSICHERHEIT? – ???", ("erklaerung",), "schema")
for i, (ph, tx) in enumerate([("Ist das Höflichkeit", "Höflichkeit?"), ("Unsicherheit", "Unsicherheit?"), ("Oder steckt", "etwas anderes?")]):
    tt = A(0, ph); b.s(tt, 0.3, rect(X - 50 + i * 330 - 150, Y + 80, 300, 160), INK, 7); b.txt(tt + 0.2, 0.3, tx, X - 50 + i * 330, Y + 175, 44, RED if i == 2 else INK)
t = S(0, "Forscher haben", "Studien-Karteikarte", "Kamera fährt: drei leere Studien-Karteikarten werden angeheftet: UNTERSUCHT", ("erklaerung",), "schema")
X, Y = pan(0, 4, t)
for i in range(3): b.s(t + i * 0.2, 0.3, rect(X - 750 + i * 260, Y - 300 + i * 30, 300, 190), INK, 6)
label(b, t + 0.6, "untersucht", X - 450, Y + 50, 70, INK)
t = S(0, "Und am Ende", "Mitmach-Test", "Rechts eine abgedeckte Karte: 1 WORT, DAS BESSER WIRKT: ???", ("zahl",), "exakt", "frage:wort", num="1 Wort")
deckkarte(t + 0.2, X + 380, Y - 50, "1 Wort: ???", 620, 220)
label(b, t + 0.8, "manchmal besser als Sorry", X + 380, Y + 200, 56, INK)

# ===================== K1 Sorry wegen des Regens =====================
t = S(1, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2014 · Bahnhof, Regentag · Brooks u. a.", ("zeit", "ort", "person"), "exakt", num="2014")
X, Y = pan(1, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 150, "2014", "Bahnhof, Regentag", "Brooks u. a.")
t = S(1, "Ein regnerischer", "Live-Strich", "Rechts zieht eine Regenwolke auf, Regenstriche fallen", ("ort", "zeit"), "exakt")
wolke_regen(t, X + 450, Y - 250, 1.2); regen_ton(t + 0.2)
t = S(1, "Ein Mann, der", "Figur bewegt sich", "Kamera fährt: Bahnsteig mit Dach und Schild BAHNHOF, ein Mann geht von links herein", ("geschehen", "ort"), "exakt")
X, Y = pan(1, 1, t)
bahnsteig(t, X - 350, Y + 470, 1000); walker(b, t + 0.5, t + 2.5, X - 700, X - 450, Y + 470, 0.8)
t = S(1, "spricht fünfundsechzig", "Zahl in Handschrift", "Rechts 65 kleine Figuren, darüber rot eingekreist: 65 FREMDE", ("zahl",), "exakt", num="65")
figuren(t, X + 520, Y + 270, 65, cols=13, dx=40, dy=66); zahl2(t + 0.3, X + 450, Y - 120, "65", 130); label(b, t + 0.6, "Fremde", X + 700, Y - 100, 60, INK)
t = S(1, "Er bittet jedes", "Live-Strich", "Sprechblase des Mannes: KANN ICH KURZ DEIN HANDY LEIHEN? – ein Handy", ("geschehen",), "exakt")
bubble(b, t, X - 300, Y - 300, 640, 160, "Kann ich kurz dein Handy leihen?", 42)
phone(b, t + 0.4, X - 150, Y + 200, 0.5)
t = S(1, "Bei einem Teil", "Zwei Wege", "Kamera fährt: das Board teilt sich: OHNE SATZ | MIT SATZ", ("vergleich",), "schema")
X, Y = pan(1, 2, t)
zwei_wege(b, t, X, Y, "ohne Satz", "mit Satz", 900, 80)
fig(t + 0.4, X - 600, Y + 430, 0.75); fig(t + 0.5, X + 300, Y + 430, 0.75)
t = S(1, "Es tut mir leid", "Live-Strich", "Rechts die Sprechblase in Rot: ES TUT MIR LEID WEGEN DES REGENS!", ("geschehen",), "exakt")
bubble(b, t, X + 450, Y - 150, 640, 170, "Es tut mir leid wegen des Regens!", 40, RED)
t = S(1, "Eine Entschuldigung für", "Metapher verwandelt sich", "Über der Blase eine kleine Regenwolke: NICHT SEINE SCHULD", ("erklaerung",), "schema")
cloud(b, t, X + 700, Y - 330, 0.6, GREY); label(b, t + 0.3, "nicht seine Schuld", X + 420, Y + 80, 50, GREY)
t = S(1, "Jetzt du", "Mitmach-Test", "Kamera fährt: Mitmach-Frage RATE MAL: WIE VIELE MEHR? – Countdown 3 2 1 in Handschrift", ("geschehen",), "schema", "frage:quote")
X, Y = pan(1, 3, t)
label(b, t, "Rate mal: Wie viele mehr?", X, Y - 330, 80, INK)
for i, w_ in enumerate(["Drei", "Zwei", "Eins"]):
    tt = A(1, w_); b.txt(tt, 0.2, str(3 - i), X - 250 + i * 250, Y - 140, 120, RED)
t = S(1, "Ohne den Satz", "Zahl in Handschrift", "Links groß 9 %, eingekreist: OHNE SATZ", ("zahl",), "exakt", num="9 %")
zahl2(t + 0.2, X - 400, Y + 150, "9 %", 170, INK); label(b, t + 0.6, "ohne Satz", X - 400, Y + 380, 60, INK)
t = S(1, "Mit der Entschuldigung", "Zahl in Handschrift", "Musik setzt aus – rechts groß 47 %, rot eingekreist: MIT ENTSCHULDIGUNG", ("zahl",), "exakt", "antwort:quote", num="47 %")
tz = A(1, "siebenundvierzig"); zahl2(tz, X + 400, Y + 150, "47 %", 200); label(b, tz + 0.6, "mit Entschuldigung", X + 400, Y + 400, 60, RED)
t = S(1, "Die Forschenden um", "Schlüsselwort erscheint", "Kamera fährt: ÜBERFLÜSSIGE ENTSCHULDIGUNG wird groß geschrieben und unterstrichen", ("erklaerung",), "schema")
X, Y = pan(1, 4, t)
schluesselwort(b, t + 0.6, X, Y - 280, "überflüssige Entschuldigung", 110, INK)
t = S(1, "Sie sagt nicht", "Mythos durchstreichen", "Links: ICH BIN SCHULD – wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t + 0.3, X - 400, Y - 20, "Ich bin schuld.", 80, A(1, "Ich bin schuld", end=True) + 0.2)
t = S(1, "Sie sagt: Ich sehe", "Pose wechselt", "Rechts ein rotes Herz: ICH SEHE, WIE ES DIR GEHT", ("gefuehl",), "schema", nth=0)
heart(b, t, X + 400, Y - 40, 1.2); label(b, t + 0.4, "Ich sehe, wie es dir geht.", X + 400, Y + 150, 54, RED)
t = S(1, "Und das schafft", "Experiment nachgespielt", "Unten zwei Figuren, die eine reicht der anderen das Handy: VERTRAUEN", ("geschehen",), "schema")
fig(t, X - 250, Y + 470, 0.6, face="happy"); fig(t + 0.2, X + 250, Y + 470, 0.6, face="happy"); phone(b, t + 0.5, X, Y + 260, 0.35)
label(b, t + 0.6, "Vertrauen", X, Y + 120, 60, RED)
motion(1, "In drei Versuchen", "stack", {"label": "BROOKS U. A. 2014", "cards": [["Studie 1", "178 Pers."], ["Studie 2", "177 Pers."], ["Studie 3", "310 Pers."], ["Bahnhof", "65 Pers."]], "symbol": "?", "question": "Hilft ein überflüssiges Sorry?"}, 5.0,
       "Studien-Stapel: STUDIE 1 178 · STUDIE 2 177 · STUDIE 3 310 · BAHNHOF 65 – Frage: HILFT EIN ÜBERFLÜSSIGES SORRY?", ("erklaerung", "zahl"), "exakt", num="178, 177, 310, 65")
t = S(1, "Wer sich so entschuldigte", "Handgezeichnetes Diagramm", "Kamera fährt: zwei rote Haken: VERTRAUENSWÜRDIGER, MITFÜHLENDER", ("vergleich",), "schema")
X, Y = pan(1, 5, t)
haekchen(A(1, "vertrauenswürdiger"), X - 600, Y - 250); label(b, A(1, "vertrauenswürdiger"), "vertrauenswürdiger", X - 250, Y - 230, 64, INK)
haekchen(A(1, "mitfühlender"), X - 600, Y - 110); label(b, A(1, "mitfühlender"), "mitfühlender", X - 300, Y - 90, 64, INK)
t = S(1, "Ein kleiner Haken", "Live-Strich", "Rechts: HAKEN: AM BAHNHOF KEIN VERGLEICHSSATZ", ("erklaerung",), "schema")
label(b, t, "Haken:", X + 450, Y - 300, 70, RED); label(b, t + 0.5, "am Bahnhof kein", X + 450, Y - 200, 54, INK); label(b, t + 0.8, "Vergleichssatz", X + 450, Y - 130, 54, INK)
t = S(1, "Im Labor aber", "Zwei Wege", "Unten zwei Sprechblasen: HALLO! gegen SORRY WEGEN DES REGENS", ("vergleich",), "schema")
bubble(b, t, X - 400, Y + 200, 360, 140, "Hallo!", 56)
bubble(b, t + 0.6, X + 300, Y + 200, 600, 140, "Sorry wegen des Regens", 46, RED, tail=(1, 1))
t = S(1, "Und die Entschuldigung wirkte", "Zahl in Handschrift", "Roter Haken neben der Sorry-Blase: TROTZDEM BESSER", ("vergleich",), "schema")
haekchen(t + 0.3, X + 700, Y + 330); label(b, t + 0.5, "trotzdem besser", X + 300, Y + 400, 54, RED)
t = S(1, "Ist ständiges", "Pose wechselt", "Kamera fährt: die Hauptfigur mit vielen Sorry-Blasen, Fragezeichen: GUTE SACHE?", ("gefuehl",), "schema", "frage:oefter")
X, Y = pan(1, 6, t)
hero(t, X - 500, Y + 450, 0.9, face="happy")
for i in range(5): b.s(t + 0.3 + i * 0.12, 0.2, circle(X - 740 + i * 120, Y - 100 - (i % 2) * 70, 55, ry=38, n=18), GREY, 5)
label(b, t + 0.8, "eine gute Sache?", X - 500, Y - 330, 80, INK)
t = S(1, "Denn zuerst", "Zwei Wege", "Rechts zwei Figuren: eine mit vielen Sprechblasen, eine mit einer: WARUM MANCHE ÖFTER?", ("vergleich",), "schema")
fig(t, X + 250, Y + 450, 0.6); fig(t + 0.2, X + 650, Y + 450, 0.6)
for i in range(4): b.s(t + 0.4 + i * 0.1, 0.15, circle(X + 150 + i * 60, Y + 50 - i * 30, 30, ry=20, n=14), RED, 4)
b.s(t + 0.5, 0.15, circle(X + 650, Y + 50, 30, ry=20, n=14), INK, 4)
label(b, t + 0.6, "Warum manche öfter?", X + 450, Y - 200, 60, RED)

# ===================== K2 Die unsichtbare Schwelle =====================
t = S(2, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2010 · University of Waterloo, Kanada · 66 Studierende", ("zeit", "ort", "zahl"), "exakt", num="2010, 66")
X, Y = pan(2, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 150, "2010", "Univ. of Waterloo", "66 Studierende")
pin(b, A(2, "in Kanada"), X + 450, Y - 50, "Kanada", RED, 60)
t = S(2, "Karina Schumann", "Live-Strich", "Unten die Namen: SCHUMANN & ROSS", ("person",), "exakt")
label(b, t, "Schumann & Ross", X - 400, Y + 220, 60, GREY)
t = S(2, "zwölf Abende", "Tagesuhr", "Rechts unten ein Kalender: 12 ABENDE, Mond", ("zeit", "zahl"), "exakt", num="12 Abende")
kalender(t, X + 400, Y + 300, 380, 300, "12 Abende")
t = S(2, "Jeden Abend schreiben", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur sitzt und schreibt in ein Tagebuch", ("geschehen",), "schema")
X, Y = pan(2, 1, t)
sitzende(t, X - 600, Y + 450, 0.9, True, "neutral"); blatt(t + 0.3, X - 200, Y + 150, 320, 420)
t = S(2, "Wann habe ich", "Blick in den Kopf", "Gedankenblase: WEM HABE ICH HEUTE ETWAS GETAN?", ("gefuehl",), "schema")
gedanke(t, X + 400, Y - 250, 760, 240, "Wem habe ich etwas getan?", 54, INK, X - 580, Y + 50)
t = S(2, "Und habe ich mich", "Live-Strich", "Darunter zwei Kästchen: ENTSCHULDIGT? JA / NEIN", ("erklaerung",), "schema")
label(b, t, "entschuldigt?", X + 300, Y + 80, 64, INK); kaestchen(t + 0.3, X + 300, Y + 200, 2, 200, 80)
b.txt(t + 0.5, 0.2, "ja", X + 200, Y + 320, 46, GREY); b.txt(t + 0.6, 0.2, "nein", X + 400, Y + 320, 46, GREY)
t = S(2, "Die Frauen berichteten deutlich", "Handgezeichnetes Diagramm", "Kamera fährt: Balken wachsen: FRAUEN 217 – MÄNNER 158 Entschuldigungen", ("zahl", "vergleich"), "exakt", num="217 und 158")
X, Y = pan(2, 2, t)
bars(b, X - 250, Y + 300, [(t + 0.3, 217 / 240, RED, "Frauen: 217"), (A(2, "hundertachtundfünfzig"), 158 / 240, INK, "Männer: 158")], h=520, bw=200, gap=160)
label(b, t + 0.2, "Entschuldigungen", X - 250, Y - 330, 60, INK)
t = S(2, "Das klingt nach", "Mythos durchstreichen", "Rechts: KLISCHEE BESTÄTIGT? mit Fragezeichen", ("erklaerung",), "schema", "frage:klischee")
label(b, t, "Klischee bestätigt?", X + 500, Y - 150, 70, INK); frage_rot(t + 0.4, X + 500, Y + 30, 160)
t = S(2, "Doch dann kommt", "Schlüsselwort erscheint", "Kamera fährt: WENDUNG wird rot geschrieben und unterstrichen", ("erklaerung",), "schema")
X, Y = pan(2, 3, t)
schluesselwort(b, t + 0.2, X, Y - 330, "Die Wendung", 120, RED, INK)
t = S(2, "Die Frauen berichteten auch", "Handgezeichnetes Diagramm", "Zwei Stapel FEHLTRITTE: der Stapel der Frauen höher als der der Männer", ("vergleich",), "schema")
for i in range(6): b.s(t + 0.2 + i * 0.08, 0.12, rect(X - 500, Y + 360 - i * 70, 260, 60), RED, 6)
for i in range(4): b.s(t + 0.5 + i * 0.08, 0.12, rect(X + 240, Y + 360 - i * 70, 260, 60), INK, 6)
label(b, t + 0.4, "mehr Fehltritte gemeldet", X - 370, Y - 120, 50, RED); label(b, t + 0.8, "Männer", X + 370, Y + 500, 50, INK); label(b, t + 0.6, "Frauen", X - 370, Y + 500, 50, RED)
t = S(2, "Und rechnet man", "Live-Strich", "In der Mitte ein Gleichheitszeichen: UNTERSCHIED WEG", ("erklaerung",), "schema", "antwort:klischee")
gleich(t + 0.3, X, Y + 200, RED); label(b, t + 0.5, "Unterschied weg", X, Y + 50, 60, RED)
motion(2, "Frauen entschuldigten sich", "bars", {"label": "SCHUMANN & ROSS 2010", "title": "Anteil entschuldigter Fehltritte", "unit": " %", "bars": [["Frauen", 81.3, True], ["Männer", 80.6, False]]}, 5.2,
       "Schraffur-Balken: FRAUEN 81,3 % – MÄNNER 80,6 % der eigenen Fehltritte entschuldigt", ("vergleich", "zahl"), "exakt", num="81,3 % und 80,6 %")
t = S(2, "Der Unterschied liegt also", "Pose wechselt", "Kamera fährt: zwei gleich große Figuren: BEREITSCHAFT GLEICH", ("vergleich",), "schema")
X, Y = pan(2, 4, t)
fig(t, X - 550, Y + 450, 0.8, face="neutral"); fig(t + 0.2, X - 150, Y + 450, 0.8, face="neutral"); gleich(t + 0.5, X - 350, Y + 150)
label(b, t + 0.6, "Bereitschaft: gleich", X - 350, Y - 300, 60, INK)
t = S(2, "Er liegt davor", "Blick in den Kopf", "Rechts groß: WAS ZÄHLT ALS FEHLTRITT?", ("erklaerung",), "schema")
label(b, t + 0.3, "Was zählt als Fehltritt?", X + 450, Y - 250, 70, RED)
t = S(2, "In einer zweiten Studie", "Handgezeichnetes Diagramm", "Darunter eine Linie HARMLOS bis SCHLIMM: Marker MÄNNER weiter links als Marker FRAUEN", ("vergleich",), "schema")
b.s(t, 0.4, line(X + 50, Y + 150, X + 850, Y + 150, n=16), INK, 8)
b.txt(t + 0.3, 0.2, "harmlos", X + 50, Y + 230, 44, GREY); b.txt(t + 0.3, 0.2, "schlimm", X + 850, Y + 230, 44, GREY)
arrow(b, A(2, "weniger schlimm"), X + 330, Y + 20, X + 330, Y + 130, INK, 7); label(b, A(2, "weniger schlimm"), "Männer", X + 330, Y - 10, 48, INK)
arrow(b, A(2, "weniger schlimm") + 0.5, X + 620, Y + 20, X + 620, Y + 130, RED, 7); label(b, A(2, "weniger schlimm") + 0.5, "Frauen", X + 620, Y - 10, 48, RED)
motion(2, "Die Forschenden sprechen", "flow", {"label": "DIE SCHWELLE", "nodes": [{"icon": "eye", "label": "kleine Situation"}, {"icon": "brain", "label": "über der Schwelle?"}, {"icon": "heart", "label": "Sorry!"}], "packet": "doc"}, 5.0,
       "Gedankenwolken-Ablauf: KLEINE SITUATION – ÜBER DER SCHWELLE? – SORRY!", ("erklaerung",), "schema")
t = S(2, "Bei Menschen, die", "Handgezeichnetes Diagramm", "Kamera fährt: eine rote Schwellen-Linie liegt sehr tief, fast jeder Punkt springt darüber: SORRY", ("erklaerung",), "schema", "antwort:oefter")
X, Y = pan(2, 5, t)
b.s(t, 0.5, line(X - 800, Y + 250, X + 800, Y + 250, n=24), RED, 7); label(b, t + 0.3, "Schwelle: sehr niedrig", X - 450, Y + 330, 54, RED)
for i in range(7):
    yy = Y + 150 - (i * 53 % 200); b.s(t + 0.6 + i * 0.15, 0.1, circle(X - 600 + i * 200, yy, 22, n=12), INK, 7)
    b.txt(t + 0.8 + i * 0.15, 0.15, "Sorry", X - 600 + i * 200, yy - 50, 36, RED)
t = S(2, "Schon eine Frage", "Live-Strich", "Oben Beispiele: EINE FRAGE · KURZ WARTEN = ZUMUTUNG?", ("erklaerung",), "schema")
label(b, t, "eine Frage", X - 400, Y - 300, 60, INK); label(b, A(2, "Moment Wartezeit"), "kurz warten", X + 50, Y - 300, 60, INK)
label(b, A(2, "Zumutung"), "= Zumutung?", X + 500, Y - 300, 60, RED)
t = S(2, "Woher so eine", "Blick in den Kopf", "Kamera fährt: großes rotes Fragezeichen: WOHER KOMMT DIE SCHWELLE?", ("erklaerung",), "schema", "frage:woher")
X, Y = pan(2, 6, t)
frage_rot(t, X - 500, Y, 300); label(b, t + 0.4, "Woher kommt die Schwelle?", X + 250, Y - 200, 70, INK)
t = S(2, "Ein Hinweis aber", "Live-Strich", "Zwei Ortsmarken: USA und JAPAN", ("ort",), "schema", "antwort:woher")
pin(b, t + 0.2, X + 0, Y + 250, "USA", RED, 56); pin(b, t + 0.6, X + 500, Y + 250, "Japan", RED, 56)

# ===================== K3 Sumimasen =====================
t = S(3, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2011 · USA und Japan · Maddux u. a.", ("zeit", "ort", "person"), "exakt", num="2011")
X, Y = pan(3, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2011", "USA und Japan", "Maddux u. a.")
t = S(3, "Es ist eine kleine", "Zahl in Handschrift", "Rechts zwei kleine Gruppen: 38 USA und 40 JAPAN", ("zahl",), "exakt", num="38 und 40")
figuren(A(3, "achtunddreißig"), X + 200, Y - 100, 38, cols=8, dx=40, dy=66); label(b, A(3, "achtunddreißig") + 0.4, "38 USA", X + 200, Y + 200, 54, INK)
figuren(A(3, "vierzig"), X + 650, Y - 100, 40, cols=8, dx=40, dy=66); label(b, A(3, "vierzig") + 0.4, "40 Japan", X + 650, Y + 200, 54, INK)
label(b, t + 0.2, "kleine Umfrage", X - 400, Y + 80, 50, GREY)
t = S(3, "Eine der Fragen", "Live-Strich", "Kamera fährt: Fragebogen mit der Frage WIE OFT LETZTE WOCHE ENTSCHULDIGT?", ("erklaerung",), "schema")
X, Y = pan(3, 1, t)
blatt(t, X - 600, Y + 50, 320, 420); label(b, t + 0.3, "Wie oft letzte Woche", X + 200, Y - 180, 64, INK); label(b, t + 0.6, "entschuldigt?", X + 200, Y - 100, 64, INK)
motion(3, "Die Japanerinnen kamen", "bars", {"label": "MADDUX U. A. 2011", "title": "Entschuldigungen in einer Woche", "unit": "", "bars": [["Japan", 11.05, True], ["USA", 4.51, False]]}, 5.4,
       "Schraffur-Balken: JAPAN 11,05 – USA 4,51 Entschuldigungen pro Woche", ("vergleich", "zahl"), "exakt", num="11 und 4,5")
t = S(3, "Noch spannender", "Zwei Wege", "Kamera fährt: das Board teilt sich: USA | JAPAN – WAS BEDEUTET SORRY?", ("vergleich",), "schema", "frage:bedeutung")
X, Y = pan(3, 2, t)
zwei_wege(b, t, X, Y, "USA", "Japan", 900, 80)
t = S(3, "Für die Amerikanerinnen", "Schlüsselwort erscheint", "Links: SORRY = SCHULD, Figur zeigt auf sich", ("erklaerung",), "schema", "antwort:bedeutung")
label(b, t + 0.3, "Sorry = Schuld", X - 450, Y - 150, 70, INK); fig(t + 0.4, X - 450, Y + 430, 0.7, face="sad")
label(b, A(3, "Ich habe etwas"), "Ich habe etwas falsch gemacht.", X - 450, Y - 40, 44, GREY)
t = S(3, "In Japan dagegen", "Netz der Menschen", "Rechts zwei Figuren, eine Linie zwischen ihnen wird geglättet: BEZIEHUNG GLÄTTEN", ("erklaerung",), "schema")
label(b, t + 0.3, "Beziehung glätten", X + 450, Y - 150, 70, RED)
fig(t + 0.4, X + 250, Y + 430, 0.6, face="happy"); fig(t + 0.5, X + 650, Y + 430, 0.6, face="happy")
b.s(t + 0.8, 0.5, line(X + 300, Y + 220, X + 600, Y + 220, n=14), RED, 7)
t = S(3, "Die Japanerinnen waren eher", "Experiment nachgespielt", "Kamera fährt: ein Kollege mit rotem FEHLER, die Figur daneben sagt SORRY!", ("geschehen",), "schema")
X, Y = pan(3, 3, t)
fig(t, X - 300, Y + 450, 0.8, face="worried"); label(b, A(3, "Fehler"), "Fehler", X - 300, Y - 100, 60, RED)
fig(t + 0.3, X + 300, Y + 450, 0.8, face="neutral"); bubble(b, A(3, "Kollege"), X + 500, Y - 150, 300, 130, "Sorry!", 56, INK, tail=(-1, 1))
label(b, A(3, "Kollege"), "Kollege", X - 300, Y + 520, 48, GREY)
t = S(3, "Das japanische Wort", "Schlüsselwort erscheint", "Kamera fährt: SUMIMASEN wird groß geschrieben und unterstrichen", ("erklaerung",), "schema")
X, Y = pan(3, 4, t)
schluesselwort(b, t + 0.6, X, Y - 250, "Sumimasen", 150, INK)
t = S(3, "kann Entschuldigung", "Zwei Wege", "Darunter links = ENTSCHULDIGUNG, rechts rot = DANKE", ("erklaerung",), "schema")
label(b, t + 0.3, "= Entschuldigung", X - 380, Y + 0, 70, INK); label(b, A(3, "aber auch Danke"), "= Danke", X + 420, Y + 0, 80, RED)
t = S(3, "Dieses Wort wird", "Zahl in Handschrift", "DANKE wird rot eingekreist: MERKEN", ("erklaerung",), "schema", "frage:sumimasen")
b.s(t + 0.2, 0.4, circle(X + 420, Y - 25, 190, ry=80, turns=1.08), RED, 7); label(b, t + 0.5, "merken!", X + 420, Y + 160, 56, RED)
t = S(3, "Und in Kanada", "Live-Strich", "Kamera fährt: Ortsmarke KANADA, daneben ein gezeichnetes Gesetzbuch", ("ort",), "exakt")
X, Y = pan(3, 5, t)
pin(b, t, X - 650, Y + 50, "Kanada", RED, 60)
b.many(t + 0.4, 0.5, [rect(X - 450, Y + 100, 260, 340), line(X - 420, Y + 100, X - 420, Y + 440, n=6)], INK, 8); b.txt(t + 0.8, 0.3, "Gesetz", X - 310, Y + 290, 52, INK)
t = S(3, "Im Jahr zweitausendneun", "Studien-Karteikarte", "Karteikarte: 2009 · Ontario, Kanada · Apology Act", ("zeit", "ort"), "exakt", num="2009")
karteikarte(b, t + 0.2, X + 350, Y - 150, "2009", "Ontario, Kanada", "Apology Act")
motion(3, "Er besagt", "flip", {"teaser": "Wer sich entschuldigt …", "front": {"icon": "doc", "title": "gibt Schuld zu?"}, "back": {"title": "kein Schuldbeweis", "sub": "Apology Act, Ontario 2009"}, "at": 2.0}, 5.2,
       "Notizzettel dreht sich: GIBT SCHULD ZU? – Rückseite rot: KEIN SCHULDBEWEIS (Apology Act, Ontario 2009)", ("erklaerung",), "exakt")
t = S(3, "Die Idee", "Experiment nachgespielt", "Kamera fährt: zwei Figuren, die eine sagt ES TUT MIR LEID, das Sorry zählt nicht als Schuldbeweis: ZÄHLT NICHT ALS SCHULDBEWEIS", ("geschehen",), "schema")
X, Y = pan(3, 6, t)
fig(t, X - 400, Y + 450, 0.8, face="happy"); fig(t + 0.2, X + 100, Y + 450, 0.8, face="happy")
bubble(b, t + 0.4, X - 300, Y - 150, 480, 140, "Es tut mir leid.", 52, INK)
label(b, t + 0.8, "zählt nicht als Schuldbeweis", X + 450, Y - 250, 60, RED)
t = S(3, "Eine Entschuldigung ist also", "Zwei Wege", "Kamera fährt: das Board teilt sich: ICH BIN SCHULD. | MIR LIEGT ETWAS AN DIR.", ("vergleich",), "schema")
X, Y = pan(3, 7, t)
zwei_wege(b, t, X, Y, "", "", 640, 80)
label(b, A(3, "Ich bin schuld"), "Ich bin schuld.", X - 450, Y - 200, 70, INK); label(b, A(3, "Mir liegt"), "Mir liegt etwas an dir.", X + 450, Y - 200, 64, RED)
heart(b, A(3, "Mir liegt") + 0.4, X + 450, Y + 50, 1.0); kreuz(A(3, "Ich bin schuld") + 0.4, X - 450, Y + 50, 1.6, INK)
t = S(3, "Und genau diese", "Live-Strich", "Unten in Rot: VERWECHSLUNG KOSTET?", ("erklaerung",), "schema", "frage:kosten")
label(b, t + 0.3, "Verwechslung kostet?", X, Y + 420, 70, RED)

# ===================== K4 Was dein Sorry verrät =====================
t = S(4, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2023 · University of Pittsburgh · Schumann u. a.", ("zeit", "ort", "person"), "exakt", num="2023")
X, Y = pan(4, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2023", "Univ. of Pittsburgh", "Schumann u. a.")
t = S(4, "Rund vierhundert", "Zahl in Handschrift", "Rechts: RUND 400 LESEN EINE GESCHICHTE, ein Blatt", ("zahl",), "exakt", num="400")
zahl2(t + 0.2, X + 300, Y - 250, "~400", 120); blatt(t + 0.5, X + 600, Y - 120, 220, 300, 5)
label(b, A(4, "eine kurze Geschichte"), "eine Woche, eine Person", X + 400, Y + 90, 50, INK)
t = S(4, "Zwölfmal gibt", "Zahl in Handschrift", "Unten 12 Kästchen: 12 GELEGENHEITEN", ("zahl",), "exakt", num="12")
kaestchen(t, X, Y + 260, 12, 120, 80); label(b, t + 0.6, "12 Gelegenheiten", X, Y + 160, 54, INK)
t = S(4, "In der einen Version", "Live-Strich", "In allen 12 Kästchen ein roter Haken: JEDES MAL SORRY", ("vergleich",), "schema")
for i in range(12): haekchen(t + 0.2 + i * 0.08, X - 660 + i * 120, Y + 260, 0.8)
label(b, t + 0.6, "jedes Mal Sorry", X + 560, Y + 160, 50, RED)
t = S(4, "In der anderen nie", "Live-Strich", "Darunter eine zweite Reihe, alle leer: NIE", ("vergleich",), "schema")
kaestchen(t, X, Y + 430, 12, 120, 80); label(b, t + 0.6, "nie", X - 760, Y + 445, 54, INK)
t = S(4, "Wie wirkt die Person", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur, über ihr: WIE WIRKT SIE?", ("gefuehl",), "schema", "frage:wirkung")
X, Y = pan(4, 1, t)
hero(t, X - 550, Y + 450, 1.0, face="neutral"); label(b, t + 0.4, "Wie wirkt sie?", X - 550, Y - 330, 70, INK)
t = S(4, "Die gute Nachricht", "Pose wechselt", "Rechts oben ein rotes Herz: WÄRMER, ZUGEWANDTER", ("gefuehl",), "schema", "antwort:wirkung")
heart(b, t + 0.3, X + 50, Y - 200, 1.0); label(b, t + 0.6, "wärmer, zugewandter", X + 450, Y - 180, 64, RED)
t = S(4, "Die schlechte", "Innerer Regler", "Darunter ein Regler SELBSTBEWUSST, die Nadel rutscht ein Stück nach unten", ("gefuehl",), "schema", "antwort:kosten")
dial(b, t, X + 250, Y + 300, None); label(b, t + 0.3, "selbstbewusst", X + 650, Y + 330, 54, INK)
dial_needle(b, X + 250, Y + 300, [(t + 0.2, 0.75), (A(4, "weniger selbstbewusst"), 0.55)], t + 0.2)
t = S(4, "In einer zweiten Studie", "Studien-Karteikarte", "Kamera fährt: Karteikarte STUDIE 2 · 300 Menschen · echte Partner", ("zahl",), "exakt", num="300")
X, Y = pan(4, 2, t)
karteikarte(b, t + 0.2, X - 450, Y - 180, "Studie 2", "300 Menschen", "echte Partner")
t = S(4, "Auch hier wirkte", "Pose wechselt", "Rechts ein Paar, über ihm ein Herz: WARMHERZIGER", ("gefuehl",), "schema")
fig(t, X + 250, Y + 300, 0.55, face="happy"); fig(t + 0.2, X + 550, Y + 300, 0.55, face="happy"); heart(b, t + 0.5, X + 400, Y - 100, 0.7)
label(b, t + 0.7, "warmherziger", X + 400, Y - 250, 56, RED)
t = S(4, "Weniger selbstbewusst wirkte", "Zwei Wege", "Kamera fährt: das Board teilt sich: GUTE ENTSCHULDIGUNG | HALBHERZIGES SORRY – nur rechts sinkt der Regler", ("vergleich",), "schema")
X, Y = pan(4, 3, t)
zwei_wege(b, t, X, Y, "gute Entschuldigung", "halbherziges Sorry", 900, 64)
dial(b, t + 0.3, X - 450, Y + 200, None); dial_needle(b, X - 450, Y + 200, [(t + 0.4, 0.75)], t + 0.4)
dial(b, t + 0.5, X + 450, Y + 200, None); dial_needle(b, X + 450, Y + 200, [(t + 0.6, 0.75), (A(4, "schlecht waren"), 0.4)], t + 0.6)
t = S(4, "Halbherzig", "Live-Strich", "Rechts oben grau: SCHNELL DAHINGESAGT", ("erklaerung",), "schema")
label(b, t, "schnell dahingesagt", X + 450, Y - 220, 52, GREY)
t = S(4, "Ob ein Mann", "Live-Strich", "Unten ein Mann und eine Frau mit Gleichheitszeichen: KEIN UNTERSCHIED", ("vergleich",), "schema")
fig(t, X - 700, Y + 520, 0.4); fig(t + 0.2, X - 300, Y + 520, 0.4); gleich(t + 0.4, X - 500, Y + 430)
motion(4, "Das ist ein wichtiger", "flip", {"teaser": "Wer sich oft entschuldigt …", "front": {"icon": "sad", "title": "wirkt schwach?"}, "back": {"title": "wirkt wärmer", "sub": "schwächer nur bei halbherzigem Sorry"}, "at": 2.0}, 5.2,
       "Notizzettel dreht sich: WIRKT SCHWACH? – Rückseite rot: WIRKT WÄRMER, SCHWÄCHER NUR BEI HALBHERZIGEM SORRY", ("erklaerung",), "schema")
t = S(4, "Sondern das reflexhafte", "Schlüsselwort erscheint", "Kamera fährt: REFLEX-SORRY wird groß geschrieben und rot unterstrichen", ("erklaerung",), "schema")
X, Y = pan(4, 4, t)
schluesselwort(b, t + 0.3, X, Y - 220, "das Reflex-Sorry", 130, INK)
t = S(4, "Aber wie wird", "Blick in den Kopf", "Darunter ein Kopf mit Fragezeichen: WIE WIRD ES ZUM REFLEX?", ("erklaerung",), "schema", "frage:reflex")
head_profile(b, t, X - 300, Y + 300, 200, INK, 9, 0.6); frage_rot(t + 0.4, X - 290, Y + 240, 180)
label(b, t + 0.6, "Wie wird es zum Reflex?", X + 300, Y + 200, 64, RED)

# ===================== K5 Vom Satz zum Reflex =====================
t = S(5, "Stell dir vor", "Hauptfigur (blaue Locke, oranger Schal)", "Büro: die Hauptfigur geht zur Kollegin am Schreibtisch", ("geschehen",), "exakt")
X, Y = pan(5, 0, t)
tisch(t, X + 350, Y + 450, 520); fig(t + 0.2, X + 450, Y + 450, 0.85, pose="sit", face="neutral"); hero(t + 0.4, X - 400, Y + 450, 0.9)
label(b, t + 0.5, "Kollegin", X + 450, Y + 530, 44, GREY)
t = S(5, "Kurz davor meldet", "Blick in den Kopf", "Gedankenblase der Hauptfigur, rot: ICH STÖRE BESTIMMT.", ("gefuehl",), "exakt")
gedanke(t, X - 550, Y - 300, 640, 200, "Ich störe bestimmt.", 58, RED, X - 400, Y + 0)
t = S(5, "Also sagst du", "Live-Strich", "Sprechblase: SORRY, KURZE FRAGE!", ("geschehen",), "exakt")
bubble(b, t, X - 50, Y - 120, 480, 140, "Sorry, kurze Frage!", 48, INK, tail=(-1, 1))
t = S(5, "Sie lächelt", "Pose wechselt", "Die Kollegin lächelt: KEIN PROBLEM.", ("geschehen",), "exakt")
bubble(b, t + 0.3, X + 550, Y - 300, 420, 140, "Kein Problem.", 52, INK, tail=(-1, 1))
t = S(5, "Und du spürst", "Gewicht auf den Schultern", "Über der Hauptfigur schrumpft ein grauer Stein: ERLEICHTERUNG", ("gefuehl",), "schema")
gewicht(b, X - 400, Y + 195, [(t, 0.8), (t + 0.3, 0.8), (A(5, "Erleichterung"), 0.0)], t, A(5, "Genau dieses") + 0.2, "Anspannung")
label(b, A(5, "Erleichterung") + 0.4, "Erleichterung", X - 700, Y + 300, 50, RED)
t = S(5, "Genau dieses", "Schlüsselwort erscheint", "Kamera fährt: DER HAKEN: ERLEICHTERUNG wirkt wie eine Belohnung", ("erklaerung",), "schema", "frage:haken")
X, Y = pan(5, 1, t)
label(b, t + 0.2, "Der Haken:", X - 450, Y - 300, 80, RED); label(b, t + 0.6, "Erleichterung belohnt", X + 250, Y - 300, 64, INK)
t = S(5, "Eine mögliche Erklärung", "Schlüsselwort erscheint", "Unter DER HAKEN wird das Wort LERNPSYCHOLOGIE groß geschrieben und rot unterstrichen", ("erklaerung",), "schema")
schluesselwort(b, A(5, "Lernpsychologie"), X, Y - 120, "Lernpsychologie", 100, INK)
t = S(5, "Ein Verhalten, das", "Ursache-Wirkungs-Kette", "Kette: ANSPANNUNG – SORRY – ERLEICHTERUNG, Pfeile zwischen den Begriffen", ("erklaerung",), "schema", "antwort:haken")
for i, w_ in enumerate(["Anspannung", "Sorry", "Erleichterung"]):
    b.txt(t + 0.3 + i * 0.6, 0.3, w_, X - 600 + i * 600, Y + 150, 60, RED if i == 1 else INK)
kette(b, t + 0.5, [(X - 600, Y + 150), (X, Y + 150), (X + 600, Y + 150)], INK, 100, -20)
t = S(5, "Man nennt das", "Schlüsselwort erscheint", "Unten rot: NEGATIVE VERSTÄRKUNG", ("erklaerung",), "schema")
schluesselwort(b, A(5, "negative Verstärkung"), X, Y + 380, "negative Verstärkung", 90, RED, INK)
motion(5, "Wenn das Sorry die", "flow", {"label": "VOM SATZ ZUM REFLEX", "nodes": [{"icon": "think", "label": "Ich störe?"}, {"icon": "doc", "label": "Sorry!"}, {"icon": "happy", "label": "Erleichterung"}], "packet": "doc", "branch": {"after": 1, "label": "nächstes Mal schneller"}}, 5.4,
       "Gedankenwolken-Ablauf: ICH STÖRE? – SORRY! – ERLEICHTERUNG, Abzweig: NÄCHSTES MAL SCHNELLER", ("erklaerung",), "schema")
t = S(5, "Und noch schneller", "Gedankenschleife", "Kamera fährt: Pfeile kreisen immer schneller um den Kopf der Hauptfigur", ("gefuehl",), "schema")
X, Y = pan(5, 2, t)
hero(t, X - 450, Y + 450, 0.9, face="worried"); schleife(b, t + 0.2, t + 8.0, X - 450, Y + 80, 190, RED)
t = S(5, "Bis es kein", "Schlüsselwort erscheint", "Rechts groß: REFLEX, rot unterstrichen", ("erklaerung",), "schema", "antwort:reflex")
schluesselwort(b, A(5, "Reflex"), X + 350, Y - 200, "Reflex", 150, INK)
t = S(5, "In der Verhaltenstherapie", "Metapher verwandelt sich", "Darunter ein Schild: SICHERHEITSVERHALTEN", ("erklaerung",), "schema")
schild(t + 0.2, X + 150, Y + 250, 1.0); label(b, A(5, "Sicherheitsverhalten"), "Sicherheitsverhalten", X + 550, Y + 260, 56, RED)
t = S(5, "Das Tückische", "Mitmach-Test", "Kamera fährt: abgedeckte Karte: OHNE SORRY: ??? – nie ausprobiert", ("erklaerung",), "schema", "frage:ohne")
X, Y = pan(5, 3, t)
deckkarte(t + 0.2, X - 300, Y - 150, "ohne Sorry: ???", 640, 220); label(b, t + 0.8, "nie ausprobiert", X - 300, Y + 50, 56, INK)
t = S(5, "Du erfährst nie", "Pose wechselt", "Rechts die Kollegin lächelt: WÄRE AUCH OHNE SORRY OK GEWESEN", ("gefuehl",), "schema", "antwort:ohne")
fig(t, X + 500, Y + 450, 0.8, face="happy"); label(b, t + 0.5, "wäre auch so ok gewesen", X + 400, Y - 100, 54, RED)
t = S(5, "Das heißt nicht", "Mythos durchstreichen", "Kamera fährt: OFT SORRY = ÄNGSTLICH – wird rot durchgestrichen", ("erklaerung",), "schema")
X, Y = pan(5, 4, t)
streich(t + 0.2, X, Y - 250, "oft Sorry = ängstlich", 80, A(5, "ängstlich") + 0.3)
t = S(5, "Oft ist es einfach", "Live-Strich", "Darunter: GEWOHNHEIT · HÖFLICHKEIT", ("erklaerung",), "schema")
label(b, A(5, "Gewohnheit"), "Gewohnheit", X - 350, Y - 60, 70, INK); label(b, A(5, "Höflichkeit"), "Höflichkeit", X + 350, Y - 60, 70, INK)
t = S(5, "Aber wenn hinter", "Gewicht auf den Schultern", "Die Hauptfigur mit einem großen Stein auf den Schultern: ZUR LAST FALLEN?", ("gefuehl",), "schema")
hero(t, X, Y + 480, 0.8, face="sad"); gewicht(b, X, Y + 255, [(t, 0.0), (t + 1.0, 0.9)], t, 1e9, None)
label(b, A(5, "zur Last") + 0.2, "zur Last fallen?", X + 500, Y + 250, 60, RED)
t = S(5, "Bleibt eine", "Blick in den Kopf", "Kamera fährt: großes Fragezeichen: UND WENN MAN SICH BEWUSST NICHT ENTSCHULDIGT?", ("erklaerung",), "schema", "frage:nein")
X, Y = pan(5, 5, t)
frage_rot(t, X - 600, Y, 300); label(b, A(5, "Was passiert"), "Und wenn man sich", X + 200, Y - 150, 70, INK); label(b, A(5, "bewusst nicht"), "bewusst NICHT entschuldigt?", X + 200, Y - 50, 70, RED)

# ===================== K6 Die Macht des Nein =====================
t = S(6, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2013 · Okimoto u. a. (Australien) · über 200 aus den USA", ("zeit", "person", "zahl"), "exakt", num="2013, über 200")
X, Y = pan(6, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2013", "Okimoto u. a.", "über 200, USA")
t = S(6, "Tyler Okimoto", "Live-Strich", "Rechts zwei Ortsmarken: Team AUSTRALIEN, Befragte USA", ("ort",), "exakt")
pin(b, t + 0.3, X + 250, Y - 50, "Team: Australien", RED, 50); pin(b, A(6, "aus den USA"), X + 650, Y - 50, "Befragte: USA", RED, 50)
t = S(6, "Sie bitten sie", "Blick in den Kopf", "Unten ein Kopf, Gedankenblase: MEIN FEHLER", ("gefuehl",), "schema")
head_profile(b, t, X - 400, Y + 350, 170, INK, 9, 0.6); gedanke(t + 0.3, X + 200, Y + 300, 520, 170, "mein Fehler …", 56, INK, X - 380, Y + 250)
t = S(6, "Dann gibt es drei", "Experiment nachgespielt", "Kamera fährt: drei Gruppen: ENTSCHULDIGT – VERWEIGERT – TUT NICHTS", ("vergleich",), "exakt", num="3 Gruppen")
X, Y = pan(6, 1, t)
for i, (ph, tx) in enumerate([("Die einen", "entschuldigt sich"), ("Die anderen", "verweigert"), ("Die dritten", "tut nichts")]):
    tt = A(6, ph); fig(tt, X - 600 + i * 600, Y + 430, 0.7, face="neutral"); label(b, tt + 0.3, tx, X - 600 + i * 600, Y - 30, 56, RED if i == 1 else INK)
t = S(6, "Das Ergebnis klingt", "Mitmach-Test", "Oben abgedeckte Karte: WER FÜHLT SICH BESSER?", ("erklaerung",), "schema", "frage:besser")
deckkarte(t, X, Y - 330, "Wer fühlt sich besser?", 760, 180)
t = S(6, "Wer die Entschuldigung verweigerte", "Pose wechselt", "Die mittlere Figur hebt die Arme, roter Haken: BESSER ALS NICHTS TUN", ("vergleich",), "schema", "antwort:besser")
fig(t, X, Y + 430, 0.7, face="happy", pose="arms_up", col=RED); haekchen(t + 0.4, X + 150, Y + 60)
t = S(6, "Mehr Selbstwert", "Innerer Regler", "Kamera fährt: zwei Regler schlagen nach oben aus: SELBSTWERT, MACHT UND KONTROLLE", ("gefuehl",), "schema")
X, Y = pan(6, 2, t)
dial(b, t, X - 450, Y + 50, None); dial_needle(b, X - 450, Y + 50, [(t + 0.2, 0.4), (t + 0.8, 0.85)], t + 0.2); label(b, t + 0.3, "Selbstwert", X - 450, Y + 230, 60, INK)
tt = A(6, "Mehr Gefühl"); dial(b, tt, X + 350, Y + 50, None); dial_needle(b, X + 350, Y + 50, [(tt + 0.2, 0.4), (tt + 0.8, 0.85)], tt + 0.2); label(b, tt + 0.3, "Macht & Kontrolle", X + 350, Y + 230, 60, INK)
t = S(6, "Ist Nicht-Entschuldigen", "Mythos durchstreichen", "Kamera fährt: GEHEIMREZEPT? – wird bei NEIN rot durchgestrichen", ("erklaerung",), "schema")
X, Y = pan(6, 3, t)
streich(t + 0.2, X - 300, Y - 250, "das Geheimrezept?", 90, A(6, "Nein") + 0.1)
t = S(6, "Die Forschenden warnen", "Netz der Menschen", "Darunter zwei Figuren, die Linie zwischen ihnen reißt: VERSÖHNUNG SCHWERER", ("erklaerung",), "schema")
fig(t, X - 600, Y + 450, 0.7, face="happy"); fig(t + 0.2, X, Y + 450, 0.7, face="sad")
b.s(t + 0.5, 0.2, line(X - 520, Y + 200, X - 320, Y + 200, n=4), RED, 7); b.s(t + 0.7, 0.2, line(X - 280, Y + 200, X - 80, Y + 200, n=4), RED, 7)
label(b, t + 0.8, "Versöhnung schwerer", X - 300, Y + 80, 54, RED)
motion(6, "Und eine weitere", "stack", {"label": "FORSCHUNGSLAGE", "cards": [["Okimoto u. a.", "2013"], ["Leunissen u. a.", "2014"]], "symbol": "?", "question": "Entschuldigen oder nicht?"}, 4.6,
       "Studien-Stapel: OKIMOTO U. A. 2013 · LEUNISSEN U. A. 2014 – Frage: ENTSCHULDIGEN ODER NICHT?", ("erklaerung",), "exakt", num="2013, 2014")
t = S(6, "Im Jahr zweitausendvierzehn", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2014 · Leunissen u. a. · 3 Studien", ("zeit", "person"), "exakt", num="2014")
X, Y = pan(6, 4, t)
karteikarte(b, t + 0.2, X - 450, Y - 180, "2014", "Leunissen u. a.", "3 Studien")
t = S(6, "Wer sich eine Entschuldigung", "Handgezeichnetes Diagramm", "Rechts Balken WIE UNANGENEHM? (1–7): VORGESTELLT 4,2 höher als ERLEBT 3,5", ("vergleich", "zahl"), "exakt", num="4,2 und 3,5")
bars(b, X + 350, Y + 350, [(t + 0.3, 4.2 / 7, INK, "vorgestellt: 4,2"), (A(6, "wirklich entschuldigen"), 3.49 / 7, RED, "erlebt: 3,5")], h=520, bw=180, gap=180)
label(b, t + 0.2, "Wie unangenehm? (1 bis 7)", X + 350, Y - 280, 54, INK)
t = S(6, "Was heißt das", "Zwei Wege", "Kamera fährt: das Board teilt sich: ECHTE SCHULD | KEINE SCHULD", ("vergleich",), "schema")
X, Y = pan(6, 5, t)
zwei_wege(b, t, X, Y, "echte Schuld", "keine Schuld", 900, 76)
t = S(6, "Bei echter Schuld", "Pose wechselt", "Links: ENTSCHULDIGEN – LEICHTER ALS GEDACHT, eine Figur mit gesenktem Kopf richtet sich auf", ("gefuehl",), "schema")
fig(t, X - 450, Y + 430, 0.7, face="happy"); label(b, t + 0.3, "entschuldigen:", X - 450, Y - 150, 60, INK); label(b, t + 0.6, "leichter als gedacht", X - 450, Y - 70, 60, RED)
t = S(6, "Und beim Dauer-Sorry", "Mythos durchstreichen", "Rechts: SORRY wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t + 0.3, X + 450, Y - 80, "Sorry", 110, A(6, "weglassen") + 0.1)
t = S(6, "Doch was sagst", "Mitmach-Test", "Die abgedeckte Karte aus dem Anfang kehrt zurück: 1 WORT: ???", ("erklaerung",), "schema", "frage:statt")
deckkarte(t, X + 450, Y + 250, "1 Wort: ???", 560, 200)

# ===================== K7 Danke statt Sorry =====================
t = S(7, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2020 · Journal of Marketing · You u. a.", ("zeit", "person"), "exakt", num="2020")
X, Y = pan(7, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2020", "Journal of Marketing", "You u. a.")
t = S(7, "Im Service läuft", "Tagesuhr", "Rechts ein Tresen, eine Kundin wartet, eine Stoppuhr läuft", ("geschehen", "zeit"), "exakt")
tisch(t, X + 400, Y + 450, 520); fig(t + 0.2, X + 300, Y + 450, 0.7, face="worried"); stoppuhr(t + 0.4, X + 650, Y - 150, 100, "lange warten")
b.snd("uhr_ticken.wav", t + 0.8, 0.12)
t = S(7, "Die Mitarbeiterin sagt", "Zwei Wege", "Kamera fährt: das Board teilt sich: ENTSCHULDIGEN SIE DIE WARTEZEIT. | DANKE FÜR IHRE GEDULD.", ("vergleich",), "exakt", "antwort:wort")
X, Y = pan(7, 1, t)
zwei_wege(b, t, X, Y, "", "", 900, 70)
bubble(b, A(7, "Entschuldigen Sie"), X - 450, Y - 250, 700, 150, "Entschuldigen Sie die Wartezeit.", 42, INK)
bubble(b, A(7, "Danke für Ihre"), X + 450, Y - 250, 600, 150, "Danke für Ihre Geduld.", 48, RED, tail=(1, 1))
t = S(7, "In mehreren Experimenten", "Zahl in Handschrift", "Rechts ein großer roter Haken: DANKE WIRKTE BESSER", ("vergleich",), "schema")
haekchen(t + 0.3, X + 450, Y + 20, 2.0); label(b, t + 0.6, "wirkte besser", X + 450, Y + 180, 60, RED)
t = S(7, "Die Kunden waren", "Pose wechselt", "Unten rechts eine zufriedene Kundin: ZUFRIEDENER, KOMMT EHER WIEDER", ("gefuehl",), "schema")
fig(t, X + 250, Y + 470, 0.5, face="happy"); label(b, t + 0.3, "zufriedener", X + 600, Y + 330, 48, INK); label(b, A(7, "wiederzukommen"), "kommt eher wieder", X + 600, Y + 410, 48, INK)
t = S(7, "Warum", "Blick in den Kopf", "Kamera fährt: WARUM? groß in Rot", ("erklaerung",), "schema", "frage:warumdanke")
X, Y = pan(7, 2, t)
label(b, t, "Warum?", X, Y - 380, 90, RED)
t = S(7, "Ein Sorry lenkt", "Ursache-Wirkungs-Kette", "Links: SORRY, Pfeil zum roten Kreuz: DER FEHLER", ("erklaerung",), "schema")
label(b, t, "Sorry", X - 600, Y - 150, 80, INK); arrow(b, t + 0.4, X - 450, Y - 130, X - 200, Y - 130, INK, 7); kreuz(t + 0.8, X - 100, Y - 150, 1.4); label(b, t + 0.9, "der Fehler", X - 100, Y - 30, 48, INK)
t = S(7, "Ein Danke lenkt", "Ursache-Wirkungs-Kette", "Rechts: DANKE, Pfeil zur Figur mit Herz: DER ANDERE", ("erklaerung",), "schema", "antwort:warumdanke")
label(b, t, "Danke", X + 150, Y - 150, 80, RED); arrow(b, t + 0.4, X + 300, Y - 130, X + 520, Y - 130, RED, 7); fig(t + 0.6, X + 650, Y + 100, 0.6, face="happy"); heart(b, t + 1.0, X + 650, Y - 300, 0.5)
t = S(7, "Das hebt sein", "Innerer Regler", "Unten ein Regler SELBSTWERT, die Nadel steigt", ("gefuehl",), "schema")
dial(b, t, X + 100, Y + 380, None); dial_needle(b, X + 100, Y + 380, [(t + 0.2, 0.4), (t + 1.0, 0.85)], t + 0.2); label(b, t + 0.3, "Selbstwert", X + 500, Y + 400, 54, INK)
t = S(7, "Am stärksten", "Live-Strich", "Links unten grau: AM STÄRKSTEN BEI MENSCHEN, DIE VIEL WERT AUF ANERKENNUNG LEGEN", ("erklaerung",), "schema")
label(b, t, "am stärksten bei:", X - 500, Y + 250, 50, GREY); label(b, t + 0.5, "viel Wert auf Anerkennung (Narzissmus)", X - 500, Y + 330, 50, GREY)
t = S(7, "Erinnerst du dich an Sumimasen", "Schlüsselwort erscheint", "Kamera fährt: SUMIMASEN kehrt zurück: = SORRY + DANKE", ("erklaerung",), "schema", "antwort:sumimasen")
X, Y = pan(7, 3, t)
schluesselwort(b, t + 0.3, X, Y - 200, "Sumimasen", 140, INK); label(b, A(7, "Entschuldigung und Danke"), "= Sorry + Danke", X, Y + 50, 90, RED)
t = S(7, "Aber Vorsicht", "Live-Strich", "Kamera fährt: GRENZEN in Rot, darunter eine Liste mit drei Punkten", ("erklaerung",), "schema")
X, Y = pan(7, 4, t)
label(b, t + 0.2, "Grenzen", X - 550, Y - 350, 90, RED)
t = S(7, "Sie stammt aus", "Live-Strich", "Unter GRENZEN erscheint Punkt 1: NUR KUNDENSERVICE, nicht Freundschaft", ("erklaerung",), "schema")
label(b, t, "1. nur Kundenservice", X - 250, Y - 180, 62, INK)
t = S(7, "Bei ernsten Fehlern", "Live-Strich", "2. ERNSTER FEHLER: AUCH ENTSCHÄDIGUNG – ein dampfender Becher", ("erklaerung",), "schema")
label(b, t, "2. ernster Fehler: auch Entschädigung", X - 50, Y - 40, 62, INK); becher(A(7, "Gratisgetränk"), X + 700, Y + 120, 1.0)
t = S(7, "Und wenn ein Problem", "Live-Strich", "3. VORHER ANGEKÜNDIGT: KEIN VORTEIL", ("erklaerung",), "schema")
label(b, t, "3. vorher angekündigt: kein Vorteil", X - 100, Y + 100, 62, INK)
motion(7, "Für den Alltag", "phone", {"label": "DANKE STATT SORRY", "app": "CHAT", "messages": [["Sorry, dass ich so viel rede …", True], ["Danke, dass du mir zuhörst!", True], ["Gern, hat Spaß gemacht.", False]]}, 6.0,
       "Gezeichnetes Handy: SORRY, DASS ICH SO VIEL REDE – DANKE, DASS DU MIR ZUHÖRST! – GERN, HAT SPASS GEMACHT", ("geschehen",), "schema")
t = S(7, "Statt Sorry für die späte", "Mythos durchstreichen", "Kamera fährt: SORRY FÜR DIE SPÄTE ANTWORT wird durchgestrichen, darunter rot: DANKE FÜR DEINE GEDULD", ("erklaerung",), "schema")
X, Y = pan(7, 5, t)
streich(t + 0.1, X, Y - 200, "Sorry für die späte Antwort", 76, A(7, "Danke für deine") - 0.1)
label(b, A(7, "Danke für deine"), "Danke für deine Geduld!", X, Y + 0, 90, RED)
t = S(7, "Und wenn du jemandem", "Pose wechselt", "Kamera fährt: eine traurige Figur, eine Tasse ist zerbrochen: WIRKLICH GESCHADET?", ("geschehen",), "schema", "frage:aufbau")
X, Y = pan(7, 6, t)
fig(t, X - 500, Y + 450, 0.8, face="sad"); hero(t + 0.2, X - 100, Y + 450, 0.8, face="worried")
label(b, t + 0.5, "wirklich geschadet?", X + 450, Y - 300, 64, RED)
t = S(7, "Dann reicht ein", "Mythos durchstreichen", "NUR DANKE wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t + 0.1, X + 450, Y - 150, "nur Danke", 80, A(7, "Danke nicht", end=True) + 0.1)
t = S(7, "Und die hat", "Mitmach-Test", "Rechts unten sechs leere Bausteine, gestapelt: DER AUFBAU", ("erklaerung",), "schema")
for i in range(6): b.s(t + i * 0.12, 0.15, rect(X + 250 + (i % 3) * 170, Y + 380 - (i // 3) * 110, 150, 90), INK, 6)
label(b, t + 0.6, "der Aufbau?", X + 420, Y + 80, 56, INK)

# ===================== K8 Die gute Entschuldigung =====================
t = S(8, "Eine Studie aus", "Studien-Karteikarte", "Karteikarte: 2016 · Ohio State University · Lewicki u. a.", ("zeit", "ort", "person"), "exakt", num="2016")
X, Y = pan(8, 0, t)
karteikarte(b, t + 0.2, X - 400, Y - 180, "2016", "Ohio State University", "Lewicki u. a.")
motion(8, "lassen siebenhundertfünfundfünfzig", "counter", {"label": "LEWICKI U. A. 2016", "value": 755, "suffix": " Menschen", "caption": "BEWERTETEN ENTSCHULDIGUNGEN"}, 4.2,
       "Zahl rot eingekreist: 755 MENSCHEN – BEWERTETEN ENTSCHULDIGUNGEN", ("zahl",), "exakt", num="755")
t = S(8, "Sie testen sechs", "Zahl in Handschrift", "Kamera fährt: SECHS BAUSTEINE – sie stapeln sich einer nach dem anderen", ("zahl", "erklaerung"), "exakt", "antwort:aufbau", num="6 Bausteine")
X, Y = pan(8, 1, t)
label(b, t, "6 Bausteine", X + 500, Y - 400, 70, RED)
BS = [("Bedauern", "Bedauern zeigen"), ("Erklären", "Erklären, was schiefging"), ("Verantwortung übernehmen", "Verantwortung übernehmen"),
      ("Versprechen", "Versprechen: nie wieder"), ("Wiedergutmachung anbieten", "Wiedergutmachung anbieten"), ("um Vergebung", "um Vergebung bitten")]
BY = {}
for i, (ph, tx) in enumerate(BS):
    tt = A(8, ph); yy = Y + 400 - i * 120; BY[i] = yy; baustein(tt, X - 250, yy, tx, 620, 92, INK, 44)
t = S(8, "Der wichtigste Baustein", "Zahl in Handschrift", "VERANTWORTUNG wird rot eingekreist: PLATZ 1", ("erklaerung",), "exakt", num="Platz 1")
b.s(t + 0.3, 0.4, circle(X - 250, BY[2], 360, ry=70, turns=1.08), RED, 7); b.txt(t + 0.5, 0.3, "1", X + 200, BY[2] + 30, 90, RED); treffer(t + 0.6, 0.35)
t = S(8, "Also klar sagen", "Live-Strich", "Rechts unten eine Sprechblase: DAS WAR MEIN FEHLER.", ("geschehen",), "exakt")
bubble(b, t + 0.3, X + 550, Y + 330, 480, 140, "Das war mein Fehler.", 48, RED, tail=(-1, 1))
t = S(8, "Auf Platz zwei", "Zahl in Handschrift", "WIEDERGUTMACHUNG bekommt eine rote 2", ("erklaerung",), "exakt", num="Platz 2")
b.txt(t + 0.3, 0.3, "2", X + 200, BY[4] + 30, 90, RED)
t = S(8, "Am wenigsten wichtig", "Live-Strich", "UM VERGEBUNG BITTEN wird grau: PLATZ 6", ("erklaerung",), "exakt")
b.txt(t + 0.3, 0.3, "6", X + 200, BY[5] + 30, 70, GREY); label(b, t + 0.5, "am unwichtigsten", X + 600, BY[5] + 20, 44, GREY)
t = S(8, "Und je mehr Bausteine", "Handgezeichnetes Diagramm", "Kamera fährt: Treppe aus 1, 3, 6 Bausteinen, Pfeil nach oben: JE MEHR, DESTO BESSER", ("vergleich",), "schema")
X, Y = pan(8, 2, t)
for j, n_ in enumerate([1, 3, 6]):
    for i in range(n_): b.s(t + 0.2 + j * 0.4 + i * 0.05, 0.1, rect(X - 600 + j * 400, Y + 380 - i * 90, 220, 80), INK, 6)
arrow(b, t + 1.6, X - 700, Y + 450, X + 500, Y - 250, RED, 8); label(b, t + 1.8, "je mehr, desto besser", X + 350, Y - 350, 60, RED)
t = S(8, "Fällt dir etwas", "Mitmach-Test", "Kamera fährt: ein kleines SORRY! ganz allein, daneben 0 VON 6 BAUSTEINEN", ("erklaerung",), "exakt", num="0 von 6")
X, Y = pan(8, 3, t)
bubble(b, t, X - 400, Y - 50, 300, 130, "Sorry!", 56, INK)
zahl2(A(8, "keinen einzigen"), X + 350, Y - 50, "0 von 6", 120); label(b, A(8, "keinen einzigen") + 0.6, "Bausteinen", X + 350, Y + 150, 56, INK)
t = S(8, "Was heißt das für dich", "Zahl in Handschrift", "Kamera fährt: drei leere Kästchen 1 2 3: DREI SCHRITTE", ("zahl",), "exakt", num="3 Schritte")
X, Y = pan(8, 4, t)
for i in range(3):
    b.s(t + 0.2 + i * 0.15, 0.3, rect(X - 600 + i * 600 - 60, Y - 300, 120, 120), INK, 8); b.txt(t + 0.3 + i * 0.15, 0.2, str(i + 1), X - 600 + i * 600, Y - 110, 64, GREY)
for i, (ph, tx) in enumerate([("Erstens", "Schwelle prüfen"), ("Zweitens", "sonst: Danke"), ("Drittens", "wenn ja: richtig entschuldigen")]):
    tt = A(8, ph); haekchen(tt + 0.1, X - 600 + i * 600, Y - 240, 1.1); b.snd("pop_klein.wav", tt + 0.2, 0.3)
    label(b, tt + 0.3, tx, X - 600 + i * 600, Y + 0, 54 if i < 2 else 46, RED)
S(8, "Erstens", "Live-Strich", "Kästchen 1 wird abgehakt: SCHWELLE PRÜFEN", ("erklaerung",), "schema")
t = S(8, "Habe ich wirklich", "Blick in den Kopf", "Darunter eine Gedankenblase: HABE ICH JEMANDEM GESCHADET?", ("gefuehl",), "schema")
gedanke(t, X - 600, Y + 300, 520, 170, "Wirklich geschadet?", 50, INK)
S(8, "Zweitens", "Live-Strich", "Kästchen 2 wird abgehakt: SONST DANKE", ("erklaerung",), "schema")
t = S(8, "Danke fürs Warten", "Live-Strich", "Unter Kästchen 2: DANKE FÜRS WARTEN · DANKE FÜRS ZUHÖREN", ("erklaerung",), "schema")
label(b, t, "danke fürs Warten", X, Y + 200, 50, INK); label(b, A(8, "Danke fürs Zuhören"), "danke fürs Zuhören", X, Y + 280, 50, INK)
S(8, "Drittens", "Live-Strich", "Kästchen 3 wird abgehakt: WENN JA, RICHTIG ENTSCHULDIGEN", ("erklaerung",), "schema")
t = S(8, "Mit Verantwortung", "Live-Strich", "Unter Kästchen 3 zwei kleine Bausteine: VERANTWORTUNG + WIEDERGUTMACHUNG", ("erklaerung",), "schema")
baustein(t, X + 600, Y + 200, "Verantwortung", 380, 76, INK, 40); baustein(A(8, "Angebot"), X + 600, Y + 300, "Wiedergutmachung", 380, 76, INK, 40)
t = S(8, "Ein ehrliches Sorry", "Zahl in Handschrift", "Kamera fährt: ein großes rotes SORRY gegen 20 kleine graue sorry", ("vergleich",), "schema", num="1 gegen 20")
X, Y = pan(8, 5, t)
b.txt(t + 0.2, 0.4, "Sorry.", X - 450, Y + 50, 180, RED)
for i in range(20): b.txt(t + 0.6 + i * 0.05, 0.1, "sorry", X + 150 + (i % 5) * 150, Y - 250 + (i // 5) * 130, 40, GREY)
t = S(8, "Und noch ein", "Live-Strich", "Kamera fährt: ein Herz und ein Telefon: HILFE HOLEN IST STÄRKE", ("erklaerung",), "schema")
X, Y = pan(8, 6, t)
heart(b, t, X - 450, Y - 50, 1.6); phone(b, t + 0.4, X - 100, Y, 0.9)
t = S(8, "sprich mit einer", "Live-Strich", "Daneben: ÄRZTIN, ARZT ODER PSYCHOTHERAPEUTIN", ("erklaerung",), "schema")
label(b, t, "Ärztin, Arzt oder", X + 450, Y - 100, 64, INK); label(b, t + 0.6, "Psychotherapeutin", X + 450, Y - 10, 64, INK)
t = S(8, "Das ist kein", "Mythos durchstreichen", "SCHWÄCHE wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 450, Y + 250, "Schwäche", 90, t + 1.0)

# ===================== K9 Schluss =====================
t = S(9, "Erinnerst du dich", "Hauptfigur (blaue Locke, oranger Schal)", "Rückkehr zum Hook: Kühlregal, Einkaufswagen, die Hauptfigur mit ENTSCHULDIGUNG!", ("geschehen",), "schema")
X, Y = pan(9, 0, t)
kuehltheke(t, X - 450, Y + 300, 700, 480); hero(t + 0.3, X + 200, Y + 450, 0.9, face="worried"); wagen(t + 0.5, X + 450, Y + 470, 0.7)
bubble(b, A(9, "Und dein"), X + 250, Y - 300, 520, 150, "Entschuldigung!", 56, RED)
t = S(9, "Jetzt weißt du", "Ursache-Wirkungs-Kette", "Kamera fährt: drei Gründe erscheinen: NIEDRIGE SCHWELLE · GELERNTER REFLEX · MITGEFÜHL", ("erklaerung",), "schema", "antwort:warum")
X, Y = pan(9, 1, t)
for i, (ph, tx) in enumerate([("Eine niedrige", "niedrige Schwelle"), ("Ein gelernter", "gelernter Reflex"), ("Und manchmal", "Mitgefühl")]):
    tt = A(9, ph); label(b, tt, tx, X - 550 + i * 550, Y - 250, 64, RED if i == 2 else INK); b.s(tt + 0.3, 0.3, line(X - 750 + i * 550, Y - 200, X - 350 + i * 550, Y - 200, n=8), RED, 6)
t = S(9, "Beim nächsten Mal", "Pose wechselt", "Die Hauptfigur lächelt entspannt", ("gefuehl",), "schema")
hero(t, X - 300, Y + 470, 0.9, face="happy")
t = S(9, "Und wenn er sich", "Experiment nachgespielt", "Der Mann sagt SORRY!, die Hauptfigur antwortet: KEIN PROBLEM.", ("geschehen",), "schema")
fig(t, X + 400, Y + 470, 0.9, face="worried"); bubble(b, t + 0.3, X + 550, Y + 0, 300, 120, "Sorry!", 50, INK)
bubble(b, A(9, "Kein Problem"), X - 150, Y + 0, 420, 130, "Kein Problem.", 52, RED, tail=(-1, 1))
t = S(9, "Jetzt bist du", "Mitmach-Test", "Kamera fährt: ein großes Kommentarfeld wird gezeichnet, darin die Frage", ("geschehen",), "schema")
X, Y = pan(9, 2, t)
comment_box(b, t, X, Y - 80)
label(b, A(9, "Wofür hast"), "Wofür hast du dich zuletzt entschuldigt,", X, Y - 120, 42, INK)
t = S(9, "obwohl es gar", "Live-Strich", "Im Kommentarfeld rot: OBWOHL ES NICHT DEINE SCHULD WAR?", ("geschehen",), "schema")
label(b, t, "obwohl es nicht deine Schuld war?", X, Y - 40, 44, RED)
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


# ---------- Zusätzliche Bild-Ereignisse (Bild-Drehbuch: max. 6 s ohne neues Ereignis) ----------
MP, MB, MF = "Gezeichnetes Handy (`motion` phone)", "Schraffur-Balken (`motion` bars)", "Mythos dreht sich um (`motion` flip)"
S(0, "Sorry für die späte", MP, "Im gezeichneten Handy erscheint die nächste eigene Nachricht: SORRY FÜR DIE SPÄTE ANTWORT", ("geschehen",), "exakt")
t = S(1, "wie viel mehr", "Mitmach-Test", "Unter RATE MAL ein rotes Fragezeichen und ein gezeichnetes Handy", ("geschehen",), "schema")
X, Y = v.P(1, 3); frage_rot(t, X + 550, Y - 220, 140); phone(b, t + 0.3, X + 750, Y - 260, 0.4)
S(1, "Drei", "Mitmach-Test", "Countdown in Handschrift: 3 – 2 – 1 erscheinen nacheinander in Rot", ("geschehen",), "exakt")
S(2, "hundertachtundfünfzig", "Handgezeichnetes Diagramm", "Der zweite Balken MÄNNER: 158 wächst, niedriger als FRAUEN: 217", ("zahl", "vergleich"), "exakt", num="158")
S(2, "Männer ebenfalls", MB, "Der zweite schraffierte Balken MÄNNER 80,6 % wächst fast gleich hoch", ("zahl", "vergleich"), "exakt", num="80,6 %")
t = S(3, "in den USA", "Live-Strich", "Rechts zwei Ortsmarken: USA und JAPAN", ("ort",), "exakt")
X, Y = v.P(3, 0); pin(b, t, X + 150, Y + 450, "USA", RED, 46); pin(b, A(3, "Japan"), X + 650, Y + 450, "Japan", RED, 46)
S(3, "zum Beispiel wenn", MF, "Der Notizzettel dreht sich um: Rückseite rot KEIN SCHULDBEWEIS", ("erklaerung",), "exakt")
S(3, "Manchmal heißt sie nur", "Zwei Wege", "Rechts erscheint rot MIR LIEGT ETWAS AN DIR., darunter ein Herz", ("erklaerung",), "schema")
t = S(4, "University of Pittsburgh", "Live-Strich", "Unter der Karteikarte grau: PITTSBURGH, USA", ("ort",), "exakt")
X, Y = v.P(4, 0); label(b, t, "Pittsburgh, USA", X - 400, Y + 60, 50, GREY)
t = S(5, "lohnt sich", "Live-Strich", "Neben der Figur ein gezeichnetes Auge: GENAUER HINSCHAUEN", ("erklaerung",), "schema")
X, Y = v.P(5, 4); eye(b, t, X - 550, Y + 200, 1.0, INK); label(b, t + 0.3, "genauer hinschauen", X - 550, Y + 330, 46, INK)
S(5, "Was passiert", "Schlüsselwort erscheint", "Neben dem Fragezeichen erscheint: UND WENN MAN SICH – darunter rot BEWUSST NICHT ENTSCHULDIGT?", ("erklaerung",), "schema")
S(6, "Die anderen verweigern", "Experiment nachgespielt", "Zweite Figur erscheint, darüber rot: VERWEIGERT", ("geschehen",), "exakt", "antwort:nein")
S(6, "Die dritten", "Experiment nachgespielt", "Dritte Figur erscheint, darüber: TUT NICHTS", ("geschehen",), "exakt")
S(6, "wirklich entschuldigen", "Handgezeichnetes Diagramm", "Der zweite Balken ERLEBT 3,5 wächst rot, niedriger als VORGESTELLT 4,2", ("zahl", "vergleich"), "exakt", num="3,5")
t = S(7, "untersuchen eine", "Live-Strich", "Unter der Karteikarte grau: EINE ALLTAGSSITUATION", ("erklaerung",), "schema")
X, Y = v.P(7, 0); label(b, t + 0.2, "eine Alltagssituation", X - 400, Y + 120, 54, GREY)
S(7, "Oder: Danke", "Zwei Wege", "Rechts erscheint die rote Sprechblase DANKE FÜR IHRE GEDULD. – das Wort aus dem Hook ist aufgedeckt", ("erklaerung",), "exakt")
S(7, "Entschuldigung und Danke", "Schlüsselwort erscheint", "Unter SUMIMASEN erscheint rot: = SORRY + DANKE", ("erklaerung",), "schema", "antwort:statt")
S(7, "sag lieber", MP, "Im gezeichneten Handy erscheint die neue Nachricht: DANKE, DASS DU MIR ZUHÖRST!", ("geschehen",), "exakt")
S(8, "Verantwortung übernehmen", "Live-Strich", "Der dritte Baustein VERANTWORTUNG ÜBERNEHMEN legt sich auf den Stapel", ("erklaerung",), "exakt")
S(8, "Wiedergutmachung anbieten", "Live-Strich", "Der fünfte Baustein WIEDERGUTMACHUNG ANBIETEN legt sich auf den Stapel", ("erklaerung",), "exakt")
S(9, "Und dein", "Live-Strich", "Über der Hauptfigur die rote Sprechblase ENTSCHULDIGUNG!", ("geschehen",), "schema")
S(9, "Ein gelernter", "Schlüsselwort erscheint", "Zweiter Grund erscheint, unterstrichen: GELERNTER REFLEX", ("erklaerung",), "schema")
S(9, "Und manchmal", "Schlüsselwort erscheint", "Dritter Grund erscheint rot, unterstrichen: MITGEFÜHL", ("gefuehl",), "schema")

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
    if "--regen" in sys.argv:
        print(REGEN_T[0]); sys.exit(0)
    if "--drehbuch" in sys.argv:
        drehbuch(); sys.exit(0)
    MO.build(v.dir)
    v.render()

