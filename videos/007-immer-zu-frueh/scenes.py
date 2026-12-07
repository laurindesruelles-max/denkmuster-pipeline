"""Denkmuster 007 – Die Psychologie von Menschen, die immer zu früh kommen.
Szenen mit engine/kit.py + engine/bausteine.py (ein Satz = ein Bild, Wortzeiten aus vo/k*.json).
Jede Einstellung wird mit S(...) gesetzt – daraus entsteht bilddrehbuch.json (python3 scenes.py --drehbuch).
Sounds: assets/sfx + Laurins Goldsmith-Sounds sub_drop/slap/paper als gs_*.wav (DM_SFX=/home/claude/dm_sfx, siehe INFO.md)."""
import os, sys, math, json
import cairo
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_, "..", "..", "engine"))
from kit import *
from bausteine import *

TITLES = [None, "Was ist zu früh?", "Das Eimer-Experiment", "Der volle Kopf", "Die Uhr am Handgelenk",
          "Die Sorge als Puffer", "Lerchen und Eulen", "Warum andere zu spät kommen", "Der Preis des Puffers", None]
v = Video(__file__, titles=TITLES, music_plan=[1, 2, 3, 4, 2, 4, 3, 1, 2, 5], hook_music_from=8.0)
b = v.b
A = v.at
SHOTS = []
# Farbregel (EFFEKTE.md): Schwarz auf Weiß, Blau/Orange nur an der Hauptfigur, Rot = Betonung
_check, _bell, _bulb, _building = check, bell, bulb, building
def building(b_, t, x, y, txt=None):
    _building(b_, t, x, y, None)
    if txt: b_.txt(t + 0.8, 0.4, txt, x, y + 70, 56, INK)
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

# ---------- Sound-Plan (EFFEKTE.md, Version 2) ----------
def treffer(t, v_=0.5):
    """Zahl wird eingekreist: tiefer trockener Treffer (sub_drop + leiser slap), kein aha_funkeln."""
    b.snd("gs_sub_drop.wav", t, v_); b.snd("gs_slap.wav", t, v_ * 0.35)

def zahl2(t, x, y, s, size=200, col=RED):
    """Zahl in Handschrift: erscheint, dann rot eingekreist mit tiefem Treffer."""
    zahl(b, t, x, y, s, size, col, kreis=True, sound=False); treffer(t + 0.6)
    return t + 1.0

def streich(t, x, y, s, size=90, t_strike=None):
    """Mythos durchstreichen mit trockenem Papier-Wisch (statt Stift-Klick / Knüllen)."""
    b.txt(t, max(0.4, 0.04 * len(s)), s, x, y, size, INK)
    ts = t_strike if t_strike is not None else t + 1.0
    L = len(s) * size * 0.25
    b.s(ts, 0.3, line(x - L, y - size * 0.2, x + L, y - size * 0.35, n=10), RED, 11)
    b.snd("gs_paper.wav", ts, 0.35)
    return ts + 0.3

def blatt(t, x, y, w=300, h=400, n=6, foto=None, col=INK):
    """Blatt Papier mit Textzeilen; foto=(haar, mund) setzt ein kleines Passfoto oben rechts."""
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), col, 7)
    for i in range(n):
        ww = w * (0.7 if foto and i < 2 else 0.8) * (0.75 if i == n - 1 else 1)
        b.s(t + 0.3 + i * 0.06, 0.08, line(x - w * 0.4, y - h * 0.3 + i * h * 0.12, x - w * 0.4 + ww * (0.7 if foto and i < 2 else 1), y - h * 0.3 + i * h * 0.12, n=5), GREY, 5)
    if foto:
        fx, fy = x + w * 0.27, y - h * 0.3
        b.s(t + 0.5, 0.2, rect(fx - 50, fy - 60, 100, 120), col, 5)
        gesicht(t + 0.6, fx, fy, 0.38, foto[0], foto[1], dur=0.4, w=4)

def note(t, x, y, txt, col=RED, size=90):
    b.txt(t, 0.3, txt, x, y + size * 0.3, size, col)
    b.s(t + 0.3, 0.3, circle(x, y, max(size * 0.7, len(txt) * size * 0.32), ry=size * 0.7), col, 6)

def deckkarte(t, x, y, txt="???", w=640, h=220):
    """Neugier-Lücke: abgedeckte Karte (schraffiert), Auflösung später."""
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), INK, 7)
    for i in range(int(w / 46)):
        b.s(t + 0.3 + i * 0.02, 0.05, line(x - w / 2 + 20 + i * 44, y + h / 2 - 15, x - w / 2 + 60 + i * 44, y - h / 2 + 15, n=3), GREY, 5)
    b.txt(t + 0.6, 0.3, txt, x, y + 30, 100, RED)

def figuren(t, x, y, n, cols=12, dx=50, dy=95, n_rot=0, t_rot=None):
    """n Mini-Strichmännchen im Raster (wie hundert(), aber mit beliebiger Anzahl)."""
    rows = math.ceil(n / cols); x0 = x - (cols - 1) * dx / 2; y0 = y - (rows - 1) * dy / 2
    tr = t_rot if t_rot is not None else t + 1.6
    def fn(ctx, tt):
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


# ---------- 2D-Motion-Graphics (engine/motion_dm.py, Erweiterung 23.11.2026) ----------
import motion_dm as MO
import numpy as np
MCLIPS = []
MANIM = {"flow": "Gedankenwolken-Ablauf (`motion` flow)", "flip": "Mythos dreht sich um (`motion` flip)", "counter": "Zahl rot eingekreist (`motion` counter)",
         "grid": "Strichmännchen-Raster (`motion` grid)", "bars": "Schraffur-Balken (`motion` bars)", "stack": "Studien-Stapel (`motion` stack)", "phone": "Gezeichnetes Handy (`motion` phone)"}
SNDMAP = {"pop": ("pop_klein.wav", 0.8), "pop_klein": ("pop_klein.wav", 1.0)}
def motion(k, phrase, comp, props, ln, zeigt, inhalt=("erklaerung",), gen="schema", neu="", num="", sound=True):
    """Motion-Clip als Vollbild über dem Board (weiche Blende 0,25 s); das Board läuft darunter weiter."""
    t = S(k, phrase, MANIM[comp], zeigt, inhalt, gen, neu, num)
    key = MO.clip(comp, props, len=ln); MCLIPS.append((t, key, ln))
    if sound:
        for tt, n, g, d in MO.sounds(key, t):
            f, m = SNDMAP.get(n, (n + ".wav", 1.0)); b.snd(f, tt, g * m)
    return t

def _motion_overlay(ctx, t):
    for t0, key, ln in MCLIPS:
        if t0 <= t < t0 + ln:
            a = min(1.0, (t - t0) / 0.25, (t0 + ln - t) / 0.25)
            fr = np.array(MO.frame(key, t - t0))           # RGBA
            bgra = np.ascontiguousarray(fr[:, :, [2, 1, 0, 3]])
            surf = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, 1920, 1080)
            ctx.save(); ctx.identity_matrix(); ctx.set_source_surface(surf, 0, 0); ctx.paint_with_alpha(max(0.0, a)); ctx.restore()
b.overlay.append(_motion_overlay)

STAT = ["Eindruck", "schön = gut", "Noten", "Gesichter", "Gericht", "unbewusst", "Dinge"]
def stationen(n, t, X, Y):
    """Rückkehr zum Hook: Weg mit 7 Stationen, Station n wird erreicht (rot), Mini-Hauptfigur läuft hin."""
    b.txt(t, 0.5, f"Grund Nr. {n}", X, Y - 340, 110, RED)
    pts = [(X - 720 + i * 240, Y + 40 + 50 * math.sin(i * 1.3)) for i in range(7)]
    b.s(t + 0.1, 0.5, poly(*pts, n=6), GREY, 5)
    for i, (x, y) in enumerate(pts):
        b.s(t + 0.2 + i * 0.05, 0.12, circle(x, y, 42, n=20), RED if i == n - 1 else INK, 7)
        if i < n: label(b, t + 0.4 + i * 0.05, STAT[i], x, y + 120, 40, RED if i == n - 1 else GREY)
        if i < n - 1: check(b, t + 0.35, x, y, 0.55, INK)
    x, y = pts[n - 1]; check(b, t + 0.8, x, y, 0.75, RED); b.snd("pop_klein.wav", t + 0.85, 0.3)
    x0 = pts[n - 2][0] if n > 1 else X - 900
    b.txt(t + 0.3, 0.4, "Grund " + str(n), x, y - 110, 56, RED)
STAT[:] = ["Kultur", "abhaken", "Kopf frei", "gewissenhaft", "Rücksicht", "Sorge", "Lerche"]

# ---------- Zeichnungen dieses Videos ----------
def kurve(t, X, Y, w, h, pts, col, dur=1.2):
    P = [(X + w * i / (len(pts) - 1), Y - h * p) for i, p in enumerate(pts)]
    b.s(t, dur, poly(*P, n=10), col, 9)

def achsen(t, X, Y, w, h, xl="", yl=""):
    b.many(t, 0.5, [line(X, Y, X + w, Y, n=10), line(X, Y, X, Y - h, n=8)], INK, 7)
    if xl: label(b, t + 0.4, xl, X + w / 2, Y + 70, 48, GREY)
    if yl: label(b, t + 0.4, yl, X - 20, Y - h - 50, 48, GREY)

def uhr(t, x, y, r, h0, keys=None, txt=None):
    """Tagesuhr mit Zeiger (h0 = Stunde als Dezimalzahl), keys = [(t, stunde)] für Sprünge."""
    tagesuhr(b, t, x, y, [(t, h0)] + (keys or []), r=r, label_txt=txt)
    b.snd("uhr_ticken.wav", t + 0.5, 0.18)

def auto(t, x, y, s=1.0, fahrer=True):
    """Auto von der Seite, Hauptfigur sitzt am Steuer (Kopf im Fenster)."""
    b.many(t, 0.7, [poly((x - 330 * s, y), (x - 330 * s, y - 110 * s), (x - 200 * s, y - 130 * s), (x - 120 * s, y - 230 * s), (x + 130 * s, y - 230 * s),
                         (x + 220 * s, y - 130 * s), (x + 330 * s, y - 110 * s), (x + 330 * s, y), closed=True, n=6),
                    poly((x - 100 * s, y - 130 * s), (x - 50 * s, y - 205 * s), (x + 110 * s, y - 205 * s), (x + 170 * s, y - 130 * s), closed=True, n=4)], INK, 8)
    b.many(t + 0.6, 0.3, [circle(x - 190 * s, y, 55 * s, n=24), circle(x + 190 * s, y, 55 * s, n=24)], INK, 8)
    if fahrer:
        hx, hy = x + 50 * s, y - 160 * s
        b.s(t + 0.8, 0.25, circle(hx, hy, 26 * s, n=16), INK, 7)
        b.s(t + 1.0, 0.1, spiral(hx + 4 * s, hy - 36 * s, 11 * s, turns=1.6), BLUE, 6)
        b.s(t + 1.05, 0.1, line(hx - 18 * s, hy + 30 * s, hx + 20 * s, hy + 32 * s, n=3), ORANGE, 9)

def haus(t, x, y, w=520, h=560, tuer=True):
    """Bürogebäude mit Fensterraster und Eingangstür (Unterkante y)."""
    b.s(t, 0.6, rect(x - w / 2, y - h, w, h), INK, 8)
    for r in range(3):
        for c in range(3):
            b.s(t + 0.4 + (r * 3 + c) * 0.03, 0.08, rect(x - w / 2 + 50 + c * (w - 100) / 3 + 10, y - h + 50 + r * 120, (w - 100) / 3 - 30, 80), GREY, 5)
    if tuer: b.many(t + 0.7, 0.3, [rect(x - 60, y - 150, 120, 150), circle(x + 35, y - 75, 7, n=10)], INK, 7)

def eimer(t, x, y, s=1.0, col=INK):
    b.many(t, 0.4, [poly((x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 45 * s, y), (x - 45 * s, y), closed=True),
                    arc(x, y - 120 * s, 60 * s, math.pi, 2 * math.pi, ry=55 * s)], col, 8)

def gang(t, X, Y, w=1500):
    """Langer Gang von oben: zwei Wände, Start links, Ziel rechts."""
    b.many(t, 0.6, [line(X - w / 2, Y - 230, X + w / 2, Y - 230, n=16), line(X - w / 2, Y + 230, X + w / 2, Y + 230, n=16)], INK, 8)
    b.s(t + 0.5, 0.3, line(X + w / 2 - 40, Y - 200, X + w / 2 - 40, Y + 200, n=8), RED, 8)
    b.txt(t + 0.7, 0.3, "Ziel", X + w / 2 - 40, Y - 260, 56, RED); b.txt(t + 0.6, 0.3, "Start", X - w / 2 + 60, Y - 260, 56, GREY)

def taube(t, x, y, s=1.0):
    b.many(t, 0.6, [bez((x - 120 * s, y), (x - 100 * s, y - 80 * s), (x + 40 * s, y - 90 * s), (x + 90 * s, y - 40 * s)),
                    circle(x + 110 * s, y - 70 * s, 35 * s, n=18), poly((x + 140 * s, y - 72 * s), (x + 175 * s, y - 62 * s), (x + 140 * s, y - 55 * s), n=2),
                    bez((x - 120 * s, y), (x - 40 * s, y + 60 * s), (x + 60 * s, y + 40 * s), (x + 90 * s, y - 40 * s)),
                    poly((x - 120 * s, y), (x - 200 * s, y - 20 * s), (x - 190 * s, y + 30 * s), closed=True, n=2),
                    line(x, y + 45 * s, x - 10 * s, y + 110 * s, n=3), line(x + 30 * s, y + 40 * s, x + 30 * s, y + 110 * s, n=3)], INK, 7)
    b.s(t + 0.5, 0.1, circle(x + 118 * s, y - 78 * s, 5 * s, n=8), INK, 6)

def handgelenk(t, x, y, s=1.0, uhr_=True):
    """Unterarm von der Seite mit Armbanduhr."""
    b.many(t, 0.5, [line(x - 380 * s, y - 60 * s, x + 200 * s, y - 70 * s, n=10), line(x - 380 * s, y + 60 * s, x + 200 * s, y + 50 * s, n=10),
                    bez((x + 200 * s, y - 70 * s), (x + 320 * s, y - 90 * s), (x + 330 * s, y + 60 * s), (x + 200 * s, y + 50 * s))], INK, 8)
    if uhr_:
        b.many(t + 0.4, 0.3, [rect(x - 60 * s, y - 95 * s, 120 * s, 190 * s)], INK, 8)
        b.s(t + 0.6, 0.3, circle(x, y, 55 * s, n=24), RED, 7)
        b.many(t + 0.8, 0.15, [line(x, y, x, y - 38 * s, n=2), line(x, y, x + 28 * s, y + 8 * s, n=2)], RED, 6)

def blatt(t, x, y, w=300, h=400, n=6, col=INK):
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), col, 7)
    for i in range(n):
        b.s(t + 0.3 + i * 0.06, 0.08, line(x - w * 0.38, y - h * 0.32 + i * h * 0.12, x + w * 0.3 * (0.6 if i == n - 1 else 1), y - h * 0.32 + i * h * 0.12, n=5), GREY, 5)

def checkbox(t, x, y, sz=120, haken=None, col=INK):
    b.s(t, 0.3, rect(x - sz / 2, y - sz / 2, sz, sz), col, 8)
    if haken is not None:
        b.s(haken, 0.25, poly((x - sz * 0.35, y), (x - sz * 0.05, y + sz * 0.3), (x + sz * 0.5, y - sz * 0.55), n=5), RED, 12)
        b.snd("pop_klein.wav", haken + 0.1, 0.3)

def notizblock(t, x, y, w=360, h=420, items=(), col=INK):
    """Notizblock mit Spiralbindung, Einträge [(t, text)]."""
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), col, 7)
    for i in range(6): b.s(t + 0.3 + i * 0.03, 0.06, circle(x - w / 2 + 40 + i * (w - 80) / 5, y - h / 2, 14, n=10), col, 5)
    for i, (tt, s) in enumerate(items): label(b, tt, s, x, y - h / 2 + 100 + i * 80, 52, INK)

def kalender(t, x, y, w=420, h=360, txt=None):
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), INK, 7); b.s(t + 0.3, 0.2, line(x - w / 2, y - h / 2 + 70, x + w / 2, y - h / 2 + 70, n=8), INK, 7)
    for i in range(4): b.s(t + 0.4 + i * 0.03, 0.1, line(x - w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, x + w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, n=6), GREY, 4)
    for i in range(6): b.s(t + 0.5 + i * 0.03, 0.1, line(x - w / 2 + (i + 1) * w / 7, y - h / 2 + 70, x - w / 2 + (i + 1) * w / 7, y + h / 2, n=6), GREY, 4)
    if txt: b.txt(t + 0.6, 0.3, txt, x, y - h / 2 + 52, 46, RED)

def hoersaal(t, X, Y, rows=4, w=1300, n_fig=7):
    dy = 130; y0 = Y + 120 - (rows - 1) * dy / 2; dx = w / n_fig * 0.9
    for r in range(rows):
        yy = y0 + r * dy + 34
        b.s(t + r * 0.12, 0.25, line(X - n_fig * dx / 2 - 30, yy, X + n_fig * dx / 2 + 30, yy, n=14), INK, 6)
    figuren(t + 0.4, X, Y + 120, rows * n_fig, cols=n_fig, dx=dx, dy=dy)

def sonne(t, x, y, r=60, col=INK):
    b.s(t, 0.3, circle(x, y, r, n=24), col, 7)
    b.many(t + 0.3, 0.3, [line(x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3, x + math.cos(a) * r * 1.7, y + math.sin(a) * r * 1.7, n=2) for a in [i * math.pi / 4 for i in range(8)]], col, 6)

def mond(t, x, y, r=60, col=INK):
    b.many(t, 0.4, [arc(x, y, r, math.pi / 2, 3 * math.pi / 2, n=24), bez((x, y - r), (x - r * 0.55, y - r * 0.45), (x - r * 0.55, y + r * 0.45), (x, y + r))], col, 7)

def vogel(t, x, y, s=1.0, eule=False):
    """Lerche (schmal, Schnabel) oder Eule (rund, große Augen)."""
    if eule:
        b.many(t, 0.6, [circle(x, y, 95 * s, ry=120 * s, n=36), poly((x - 70 * s, y - 95 * s), (x - 55 * s, y - 150 * s), (x - 25 * s, y - 108 * s), n=3),
                        poly((x + 70 * s, y - 95 * s), (x + 55 * s, y - 150 * s), (x + 25 * s, y - 108 * s), n=3)], INK, 8)
        b.many(t + 0.5, 0.3, [circle(x - 38 * s, y - 40 * s, 28 * s, n=16), circle(x + 38 * s, y - 40 * s, 28 * s, n=16),
                              poly((x - 10 * s, y - 10 * s), (x, y + 10 * s), (x + 10 * s, y - 10 * s), n=2)], INK, 7)
    else:
        b.many(t, 0.6, [bez((x - 120 * s, y + 10 * s), (x - 60 * s, y - 70 * s), (x + 50 * s, y - 70 * s), (x + 90 * s, y - 30 * s)),
                        circle(x + 100 * s, y - 55 * s, 30 * s, n=16), poly((x + 128 * s, y - 60 * s), (x + 175 * s, y - 55 * s), (x + 128 * s, y - 48 * s), n=2),
                        bez((x - 120 * s, y + 10 * s), (x - 40 * s, y + 50 * s), (x + 50 * s, y + 30 * s), (x + 90 * s, y - 30 * s)),
                        poly((x - 120 * s, y + 10 * s), (x - 200 * s, y - 10 * s), (x - 190 * s, y + 35 * s), closed=True, n=2)], INK, 7)

def bus(t, x, y, s=1.0):
    b.many(t, 0.6, [rect(x - 200 * s, y - 180 * s, 400 * s, 160 * s), circle(x - 120 * s, y, 35 * s, n=16), circle(x + 120 * s, y, 35 * s, n=16)] +
           [rect(x - 180 * s + i * 95 * s, y - 160 * s, 70 * s, 60 * s) for i in range(4)], INK, 7)

def rad(t, x, y, s=1.0):
    b.many(t, 0.6, [circle(x - 100 * s, y, 60 * s, n=24), circle(x + 100 * s, y, 60 * s, n=24),
                    poly((x - 100 * s, y), (x - 20 * s, y - 100 * s), (x + 60 * s, y - 100 * s), (x + 100 * s, y), n=3),
                    poly((x - 20 * s, y - 100 * s), (x, y), (x - 100 * s, y), n=3), line(x + 60 * s, y - 100 * s, x + 50 * s, y - 140 * s, n=2)], INK, 7)

def fuss(t, x, y, s=1.0):
    for i in range(2):
        xx = x - 40 * s + i * 80 * s; yy = y - i * 60 * s
        b.many(t + i * 0.25, 0.25, [circle(xx, yy, 28 * s, ry=45 * s, n=18)] + [circle(xx - 20 * s + j * 13 * s, yy - 60 * s, 7 * s, n=8) for j in range(4)], INK, 6)

def bett(t, x, y, s=1.0):
    b.many(t, 0.6, [line(x - 250 * s, y, x + 250 * s, y, n=10), line(x - 250 * s, y - 180 * s, x - 250 * s, y + 60 * s, n=6), line(x + 250 * s, y - 90 * s, x + 250 * s, y + 60 * s, n=6),
                    rect(x - 230 * s, y - 60 * s, 110 * s, 50 * s), line(x - 120 * s, y - 70 * s, x + 240 * s, y - 70 * s, n=10)], INK, 7)

def ampel(t, x, y, s=1.0):
    b.many(t, 0.5, [rect(x - 50 * s, y - 280 * s, 100 * s, 260 * s), line(x, y - 20 * s, x, y + 200 * s, n=6)] +
           [circle(x, y - 235 * s + i * 85 * s, 28 * s, n=16) for i in range(3)], INK, 7)

def sanduhr(t, x, y, s=1.0):
    b.many(t, 0.6, [line(x - 110 * s, y - 180 * s, x + 110 * s, y - 180 * s, n=4), line(x - 110 * s, y + 180 * s, x + 110 * s, y + 180 * s, n=4),
                    poly((x - 90 * s, y - 180 * s), (x - 10 * s, y), (x - 90 * s, y + 180 * s), n=6), poly((x + 90 * s, y - 180 * s), (x + 10 * s, y), (x + 90 * s, y + 180 * s), n=6)], INK, 8)
    b.many(t + 0.6, 0.4, [poly((x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x, y - 20 * s), closed=True, n=3), poly((x - 50 * s, y + 175 * s), (x, y + 120 * s), (x + 50 * s, y + 175 * s), n=3)], RED, 6)

def geschenk(t, x, y, s=1.0):
    b.many(t, 0.6, [rect(x - 120 * s, y - 100 * s, 240 * s, 200 * s), rect(x - 140 * s, y - 150 * s, 280 * s, 50 * s), line(x, y - 150 * s, x, y + 100 * s, n=6)], INK, 8)
    b.many(t + 0.5, 0.3, [circle(x - 45 * s, y - 185 * s, 45 * s, ry=30 * s, n=18), circle(x + 45 * s, y - 185 * s, 45 * s, ry=30 * s, n=18)], RED, 7)

def schirm(t, x, y, s=1.0):
    b.many(t, 0.6, [arc(x, y, 220 * s, math.pi, 2 * math.pi, ry=150 * s, n=30), line(x - 220 * s, y, x + 220 * s, y, n=10), line(x, y - 150 * s, x, y + 230 * s, n=6),
                    arc(x - 30 * s, y + 230 * s, 30 * s, 0, math.pi, n=10)], INK, 8)

def preisschild(t, x, y, txt="Preis?", s=1.0):
    b.s(t, 0.5, poly((x - 200 * s, y - 90 * s), (x + 140 * s, y - 90 * s), (x + 220 * s, y), (x + 140 * s, y + 90 * s), (x - 200 * s, y + 90 * s), closed=True, n=5), INK, 8)
    b.s(t + 0.4, 0.2, circle(x + 140 * s, y, 18 * s, n=12), INK, 6); b.txt(t + 0.5, 0.4, txt, x - 40 * s, y + 25 * s, int(80 * s), RED)

def waage(t, x, y, links, rechts, kipp=0.0, t_kipp=None):
    """Waage: Balken kippt (kipp > 0 = rechts tiefer); Beschriftung der Schalen."""
    b.many(t, 0.5, [line(x, y + 300, x, y - 150, n=8), line(x - 140, y + 300, x + 140, y + 300, n=6)], INK, 8)
    tk = t_kipp if t_kipp is not None else t + 1.0
    def fn(ctx, tt):
        if tt < t + 0.4: return
        a = kipp * ease(prog(tt, tk, tk + 1.0)) * 0.25
        ctx.set_source_rgba(*INK); ctx.set_line_width(8)
        lx, ly = x - 380 * math.cos(a), y - 150 - 380 * math.sin(a); rx, ry = x + 380 * math.cos(a), y - 150 + 380 * math.sin(a)
        ctx.move_to(lx, ly); ctx.line_to(rx, ry); ctx.stroke()
        for (px, py), s_ in ((((lx, ly)), links), (((rx, ry)), rechts)):
            ctx.move_to(px, py); ctx.line_to(px - 90, py + 130); ctx.move_to(px, py); ctx.line_to(px + 90, py + 130); ctx.stroke()
            ctx.move_to(px - 120, py + 130); ctx.curve_to(px - 100, py + 190, px + 100, py + 190, px + 120, py + 130); ctx.close_path(); ctx.stroke()
            dtext(ctx, s_, px, py + 245, 52, RED)
    b.dyn.append(fn)

def zeitleiste(t, X, Y, w, teile, h=90):
    """Plan als Balken: teile = [(t, anteil, text, farbe)] nebeneinander."""
    x = X - w / 2
    for tt, a, s_, col in teile:
        ww = w * a; b.s(tt, 0.4, rect(x, Y - h / 2, ww, h), col, 7); b.txt(tt + 0.3, 0.3, s_, x + ww / 2, Y + 18, 48, col); x += ww

def frage_rot(t, x, y, size=220):
    b.txt(t, 0.4, "?", x, y + size * 0.3, size, RED)

def kopf_blase(t, X, Y, w=900, h=440, hx=-560, hy=160, bx=200, by=-150):
    head_profile(b, t - 0.3, X + hx, Y + hy, 280, INK, 10, 0.6); bubble(b, t, X + bx, Y + by, w, h, None)

def hero(t, x, y, s=1.0, face="neutral", pose="stand"):
    return fig(t, x, y, s, hero=True, face=face, pose=pose)

# ===================== K0 Hook =====================
X, Y = v.P(0, 0)
t = S(0, "Dein Termin", "Tagesuhr", "Große gezeichnete Uhr, Zeiger auf 3, darunter TERMIN: 15:00 UHR; daneben ein Gebäude mit Eingangstür", ("zeit",), "exakt", num="15:00 Uhr")
uhr(t, X - 420, Y - 60, 230, 3.0, [(A(0, "zwanzig vor"), 2.667)])
label(b, t + 0.5, "Termin: 15:00 Uhr", X - 420, Y + 270, 70, INK)
haus(t + 0.3, X + 430, Y + 430, 520, 560)
t = S(0, "Es ist zwanzig", "Tagesuhr", "Der Zeiger springt zurück auf 14:40, rot: JETZT 14:40", ("zeit",), "exakt", num="14:40 Uhr")
label(b, t + 0.4, "jetzt: 14:40", X - 420, Y + 370, 80, RED)
t = S(0, "Und du bist", "Hauptfigur (blaue Locke, oranger Schal)", "Die Hauptfigur steht schon vor der Tür des Gebäudes", ("geschehen",), "exakt")
hero(t, X + 130, Y + 470, 0.9, face="happy")
t = S(0, "Wieder mal", "Schlüsselwort erscheint", "Über dem Gebäude groß in Rot: VIEL ZU FRÜH!", ("gefuehl",), "schema", "frage:mir")
schluesselwort(b, t, X + 430, Y - 300, "viel zu früh!", 110, RED)
t = S(0, "Du sitzt im", "Live-Strich", "Kamera fährt: ein Auto vor dem Gebäude, am Steuer die Hauptfigur", ("geschehen", "ort"), "exakt")
X, Y = pan(0, 1, t)
auto(t, X - 250, Y + 300, 1.2); haus(t + 0.4, X + 560, Y + 330, 420, 460, True)
t = S(0, "schaust auf die", "Pose wechselt", "Über dem Auto erscheinen nacheinander: Uhr, Handy, wieder Uhr – mit Pfeilen hin und her", ("geschehen",), "schema")
clock(b, t, X - 550, Y - 300, 70); phone(b, A(0, "aufs Handy"), X - 250, Y - 300, 0.55)
arrow(b, A(0, "aufs Handy") + 0.2, X - 470, Y - 300, X - 330, Y - 300, RED, 6); arrow(b, A(0, "dann wieder"), X - 170, Y - 300, X + 40, Y - 300, RED, 6)
clock(b, A(0, "dann wieder") + 0.3, X + 120, Y - 300, 70)
t = S(0, "Reingehen?", "Zwei Wege", "Kamera fährt: links eine Tür mit REINGEHEN? – rot PEINLICH", ("gefuehl",), "schema")
X, Y = pan(0, 2, t)
door(b, t, X - 450, Y + 250); label(b, t + 0.3, "reingehen?", X - 450, Y - 180, 70, INK)
label(b, A(0, "Viel zu peinlich"), "peinlich!", X - 450, Y + 360, 70, RED)
t = S(0, "Wegfahren?", "Zwei Wege", "Rechts ein Weg, auf dem das Auto wegfährt – rot durchgekreuzt: AUF KEINEN FALL", ("gefuehl",), "schema")
b.s(t - 0.6, 0.4, line(X, Y - 400, X, Y + 400, n=16), GREY, 5)
arrow(b, t, X + 200, Y + 150, X + 700, Y + 150, INK, 8); label(b, t + 0.2, "wegfahren?", X + 450, Y - 180, 70, INK)
cross(b, A(0, "Auf keinen"), X + 450, Y + 150, 1.6, RED)
motion(0, "Kennst du das", "phone", {"label": "KENNST DU DAS?", "app": "14:40", "messages": [["Bin schon da.", True], ["Wir sind doch erst um 15 Uhr verabredet?", False], ["Ich weiß …", True]]}, 4.4,
       "Gezeichnetes Handy: BIN SCHON DA. – WIR SIND DOCH ERST UM 15 UHR VERABREDET? – ICH WEISS …", ("geschehen", "zeit"), "exakt", num="14:40 Uhr")
t = S(0, "Dann stellst du", "Blick in den Kopf", "Kamera fährt in einen Kopf: Gedankenblase STIMMT ETWAS NICHT MIT MIR?", ("gefuehl",), "schema")
X, Y = pan(0, 3, t)
kopf_blase(t, X, Y)
label(b, A(0, "Stimmt etwas"), "Stimmt etwas nicht", X + 200, Y - 190, 72, INK); label(b, A(0, "nicht mit mir") , "mit mir?", X + 200, Y - 100, 80, RED)
t = S(0, "Die Antwort ist", "Mitmach-Test", "Darunter eine abgedeckte Karte: DIE ANTWORT: ???", ("geschehen",), "schema")
deckkarte(t, X + 250, Y + 300, "Antwort: ???", 600, 170)
t = S(0, "Ich zeige dir", "Mitmach-Test", "Kamera fährt: ein Weg mit sieben leeren Stationen, Überschrift 7 GRÜNDE", ("zahl",), "exakt", "frage:gruende", num="7 Gründe")
X, Y = pan(0, 4, t)
b.txt(t, 0.5, "7 Gründe", X, Y - 340, 130, RED)
pts = [(X - 720 + i * 240, Y + 40 + 50 * math.sin(i * 1.3)) for i in range(7)]
b.s(t + 0.3, 0.6, poly(*pts, n=6), GREY, 5)
for i, (x, y) in enumerate(pts): b.s(t + 0.5 + i * 0.08, 0.12, circle(x, y, 42, n=20), INK, 7)
t = S(0, "Einer davon", "Live-Strich", "Unter dem Weg zwei Eimer mit rotem Fragezeichen", ("geschehen",), "schema", "frage:eimer")
eimer(t, X - 150, Y + 380, 0.9); eimer(t + 0.3, X + 150, Y + 380, 0.9); frage_rot(t + 0.6, X + 380, Y + 300, 160)
t = S(0, "Zähl mit", "Figur bewegt sich", "Die Hauptfigur läuft klein an den Start des Weges: ZÄHL MIT!", ("geschehen",), "schema")
walker(b, t, t + 1.4, X - 1000, X - 820, Y - 20, 0.45, hero=True); label(b, t + 0.3, "Zähl mit!", X - 600, Y + 330, 80, INK)

# ===================== K1 Was ist zu früh? =====================
t = S(1, "Bevor wir", "Schlüsselwort erscheint", "Groß in Handschrift: AB WANN IST MAN ZU SPÄT?", ("erklaerung",), "schema", "frage:spaet")
X, Y = pan(1, 0, t)
head_profile(b, t, X - 600, Y + 200, 230, INK, 10, 0.6)
schluesselwort(b, A(1, "Ab wann"), X + 150, Y - 150, "Ab wann ist man zu spät?", 100, INK)
t = S(1, "Das hängt davon", "Live-Strich", "Kamera fährt: ein gezeichneter Globus, drei rote Pins NIEDERLANDE, SÜDAFRIKA, PAKISTAN", ("ort",), "exakt")
X, Y = pan(1, 1, t)
b.many(t, 0.6, [circle(X - 350, Y + 30, 330, n=60), arc(X - 350, Y + 30, 330, 0, math.pi, ry=110, n=30), line(X - 680, Y + 30, X - 20, Y + 30, n=12)], INK, 7)
S(1, "Ein Forschungsteam um", "Studien-Karteikarte", "Rechts Karteikarte: 2020 · van Eerde & Azar · Uni Amsterdam · 3 Länder", ("person", "ort", "zeit"), "exakt", num="2020")
karteikarte(b, A(1, "Ein Forschungsteam um"), X + 480, Y - 150, "2020", "van Eerde & Azar", "Uni Amsterdam")
t = S(1, "hat Berufstätige", "Live-Strich", "Auf dem Globus erscheinen die drei Pins: Niederlande, Südafrika, Pakistan", ("ort",), "exakt", num="3 Länder")
pin(b, t, X - 420, Y - 150, "NL", RED, 50); pin(b, t + 0.3, X - 330, Y + 250, "Südafrika", RED, 50); pin(b, t + 0.6, X - 120, Y - 40, "Pakistan", RED, 50)
t = S(1, "Wie viele Minuten", "Mitmach-Test", "Unter der Karte eine Sprechblase: WIE VIELE MINUTEN SPÄT SIND OKAY?", ("geschehen",), "schema")
bubble(b, t, X + 480, Y + 280, 700, 220, "Wie viel zu spät ist okay?", 54)
t = S(1, "In den Niederlanden", "Handgezeichnetes Diagramm", "Kamera fährt: Achse MINUTEN OKAY, erster Balken NIEDERLANDE wächst auf 9", ("zahl", "vergleich"), "exakt", num="9 Minuten")
X, Y = pan(1, 2, t)
bars(b, X - 200, Y + 300, [(t + 0.3, 9.3 / 20, INK, "Niederlande"), (A(1, "In Südafrika"), 10.8 / 20, INK, "Südafrika"), (A(1, "Und in Pakistan"), 19.0 / 20, RED, "Pakistan")], h=560, bw=200, gap=120, axis_t=t)
label(b, t + 0.9, "9 Min.", X - 560, Y + 300 - 560 * 9.3 / 20 - 40, 56, INK)
t = S(1, "In Südafrika", "Handgezeichnetes Diagramm", "Zweiter Balken SÜDAFRIKA wächst auf 11", ("zahl",), "exakt", "antwort:spaet", num="11 Minuten")
label(b, t + 0.9, "11 Min.", X - 240, Y + 300 - 560 * 10.8 / 20 - 40, 56, INK)
t = S(1, "Und in Pakistan", "Zahl in Handschrift", "Dritter Balken PAKISTAN wächst rot auf 19, die Zahl wird rot eingekreist", ("zahl",), "exakt", num="19 Minuten")
zahl2(t + 0.6, X + 520, Y - 300, "19", 130)
motion(1, "Doppelt so viel", "bars", {"label": "VAN EERDE & AZAR 2020", "title": "Verspätung noch okay (Minuten)", "unit": " Min.", "bars": [["Niederlande", 9.3, False], ["Südafrika", 10.8, False], ["Pakistan", 19.0, True]]}, 4.4,
       "Schraffur-Balken: Niederlande 9,3 / Südafrika 10,8 / Pakistan 19,0 Minuten – Pakistan rot, doppelt so viel", ("vergleich", "zahl"), "exakt", num="9 Minuten, 19 Minuten")
t = S(1, "Die Gruppen waren", "Live-Strich", "Unter dem Diagramm grau: KLEINE GRUPPEN, JE RUND 80 – ABER DEUTLICHES MUSTER", ("zahl",), "exakt", num="80")
label(b, t, "kleine Gruppen (je rund 80)", X - 200, Y + 420, 54, GREY)
t = S(1, "Der amerikanische", "Studien-Karteikarte", "Kamera fährt: Karteikarte 1999 · Robert Levine · 31 Länder, Ortsmarke USA", ("person", "zeit"), "exakt", num="1999")
X, Y = pan(1, 3, t)
karteikarte(b, t, X - 380, Y - 120, "1999", "Robert Levine u. a.", "Lebenstempo")
t = S(1, "In den Neunzigerjahren", "Zahl in Handschrift", "Rechts wird 31 LÄNDER geschrieben und eingekreist", ("zahl", "zeit"), "exakt", num="31 Länder, 1992-1995")
zahl2(t + 0.5, X + 450, Y - 200, "31", 180); label(b, t + 1.0, "Länder, 1992–95", X + 450, Y + 20, 56, INK)
t = S(1, "wie schnell Menschen", "Figur bewegt sich", "Unten läuft eine Figur über den Bürgersteig, eine Stoppuhr misst", ("geschehen",), "schema")
walker(b, t, t + 2.4, X - 800, X + 100, Y + 420, 0.6); clock(b, t + 0.3, X + 400, Y + 300, 70); label(b, t + 0.6, "Gehtempo", X + 600, Y + 330, 54, GREY)
t = S(1, "wie lange ein Postbeamter", "Experiment nachgespielt", "Kamera fährt: ein Postschalter, eine Figur reicht eine Briefmarke durch", ("geschehen",), "schema")
X, Y = pan(1, 4, t)
b.many(t, 0.5, [line(X - 750, Y + 100, X - 50, Y + 100, n=10), line(X - 400, Y + 100, X - 400, Y - 250, n=6)], INK, 8)
fig(t + 0.2, X - 600, Y + 470, 0.8); fig(t + 0.4, X - 200, Y + 470, 0.8, face="happy")
b.many(t + 0.8, 0.3, [rect(X - 330, Y + 20, 70, 80)] + [circle(X - 330 + i * 17.5, Y + 20, 5, n=6) for i in range(5)], RED, 5)
label(b, t + 1.0, "Briefmarke", X - 400, Y - 300, 54, GREY)
t = S(1, "und wie genau", "Live-Strich", "Rechts entstehen fünf Bankuhren in einer Reihe, darüber 15 UHREN IN BANKEN", ("zahl",), "exakt", num="15 Uhren")
for i in range(5): clock(b, t + i * 0.15, X + 150 + i * 160, Y, 60)
label(b, t + 0.6, "15 Uhren in Banken", X + 470, Y - 160, 60, INK)
t = S(1, "Die genauesten Uhren", "Live-Strich", "Kamera fährt: Ortsmarke SCHWEIZ, eine Uhr mit fast passendem Zeiger", ("ort",), "exakt")
X, Y = pan(1, 5, t)
pin(b, t, X - 550, Y - 150, "Schweiz", RED, 70); clock(b, t + 0.3, X - 550, Y + 220, 110)
motion(1, "Dort lagen sie", "counter", {"label": "LEVINE & NORENZAYAN 1999", "value": 19, "suffix": " Sek.", "caption": "SO WEIT LAGEN SCHWEIZER BANKUHREN IM SCHNITT DANEBEN"}, 4.2,
       "Zahl rot eingekreist: 19 SEK. – so weit lagen Schweizer Bankuhren im Schnitt daneben", ("zahl",), "exakt", num="19 Sekunden")
t = S(1, "Beim Lebenstempo", "Handgezeichnetes Diagramm", "Ein Siegertreppchen: 1 Schweiz, 2 Irland, 3 Deutschland (rot), Ortsmarke Frankfurt", ("zahl", "ort", "vergleich"), "exakt", num="Platz 3")
for i, (px, hh, n_, s_) in enumerate(((X + 100, 220, "2", "Irland"), (X + 350, 320, "1", "Schweiz"), (X + 600, 150, "3", "Deutschland"))):
    b.s(t + i * 0.2, 0.3, rect(px - 110, Y + 300 - hh, 220, hh), RED if n_ == "3" else INK, 7)
    b.txt(t + 0.3 + i * 0.2, 0.2, n_, px, Y + 300 - hh / 2 + 30, 90, RED if n_ == "3" else INK); label(b, t + 0.5 + i * 0.2, s_, px, Y + 380, 50, RED if n_ == "3" else INK)
pin(b, A(1, "gemessen in"), X + 600, Y - 120, "Frankfurt", RED, 54)
t = S(1, "Und das ist Grund", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 1 KULTUR wird auf dem Weg rot abgehakt", ("zahl",), "exakt", num="Grund 1")
X, Y = pan(1, 6, t); stationen(1, t, X, Y)
t = S(1, "Was als pünktlich", "Netz der Menschen", "Kamera fährt: die Hauptfigur in der Mitte, ringsum Menschen mit Uhren, Linien verbinden sie: GELERNT", ("erklaerung",), "schema")
X, Y = pan(1, 7, t)
netz(b, t, [(X - 600, Y + 300), (X - 300, Y + 100), (X, Y + 380), (X + 300, Y + 100), (X + 600, Y + 300)], [(2, 0), (2, 1), (2, 3), (2, 4)], 0.7, hero_i=2)
label(b, t + 1.0, "gelernt von der Umgebung", X, Y - 400, 70, RED)
t = S(1, "Und vermutlich wird", "Zeitstrahl Leben", "Ein Zeitbalken TERMIN mit einem vorgelagerten roten Block PUFFER, darunter grau: VERMUTUNG", ("erklaerung",), "schema")
zeitleiste(t, X - 150, Y - 230, 1000, [(t + 0.2, 0.3, "Puffer", RED), (t + 0.6, 0.7, "Termin", INK)])
label(b, t + 1.0, "(Vermutung)", X + 600, Y - 140, 48, GREY)
t = S(1, "Aber das erklärt", "Mythos durchstreichen", "Kamera fährt: KULTUR ERKLÄRT ALLES wird geschrieben und rot durchgestrichen", ("erklaerung",), "schema")
X, Y = pan(1, 8, t)
streich(t, X, Y - 300, "Kultur erklärt alles", 90, t + 1.0)
t = S(1, "Denn auch in Frankfurt", "Figur bewegt sich", "Links rennt eine Figur zu spät (rot), eine Uhr zeigt 15:10", ("geschehen",), "schema")
walker(b, t, t + 2.0, X - 900, X - 450, Y + 380, 0.7, col=RED); clock(b, t + 0.3, X - 450, Y - 60, 80); label(b, t + 0.6, "zu spät", X - 450, Y + 120, 60, RED)
t = S(1, "Und andere, die", "Hauptfigur (blaue Locke, oranger Schal)", "Rechts steht die Hauptfigur vor einer Tür: 30 MIN. VORHER", ("geschehen", "zahl"), "exakt", num="30 Minuten")
door(b, t, X + 720, Y + 470); hero(t + 0.3, X + 520, Y + 470, 0.8, face="happy"); label(b, t + 0.6, "30 Min. vorher", X + 620, Y - 60, 64, RED)
t = S(1, "Was unterscheidet", "Mitmach-Test", "Zwischen beiden ein großes rotes Fragezeichen", ("erklaerung",), "schema", "frage:unterschied")
frage_rot(t, X, Y + 100, 240)
t = S(1, "Die erste Spur", "Live-Strich", "Darunter: EXPERIMENT? und zwei kleine Eimer", ("geschehen",), "schema", "teaser:eimer")
label(b, t, "ein einfaches Experiment", X - 60, Y + 300, 60, INK); eimer(t + 0.4, X - 180, Y + 470, 0.5); eimer(t + 0.6, X + 60, Y + 470, 0.5)

# ===================== K2 Das Eimer-Experiment =====================
t = S(2, "Pennsylvania State", "Studien-Karteikarte", "Ortsmarke Pennsylvania, Karteikarte 2014 · David Rosenbaum · Penn State", ("ort", "person", "zeit"), "exakt", num="2014")
X, Y = pan(2, 0, t)
pin(b, t, X - 600, Y - 250, "Pennsylvania, USA", RED, 60); karteikarte(b, t + 0.3, X + 250, Y, "2014", "David Rosenbaum", "Penn State University")
t = S(2, "Der Psychologe David", "Experiment nachgespielt", "Kamera fährt: ein langer Gang von oben, START links, ZIEL rechts, die Hauptfigur am Start", ("geschehen",), "exakt")
X, Y = pan(2, 1, t)
gang(t, X, Y + 100); hero(t + 0.6, X - 680, Y + 260, 0.6)
t = S(2, "Links und rechts", "Experiment nachgespielt", "Zwei Eimer im Gang: einer nah am Start (NAH), einer weit hinten (WEIT)", ("geschehen", "vergleich"), "exakt", "antwort:eimer")
eimer(t, X - 400, Y + 20, 0.8); label(b, t + 0.3, "nah", X - 400, Y - 180, 56, INK)
eimer(A(2, "einer weiter"), X + 350, Y + 20, 0.8); label(b, A(2, "einer weiter") + 0.3, "weit", X + 350, Y - 180, 56, INK)
t = S(2, "Die Aufgabe:", "Schlüsselwort erscheint", "Über dem Gang: AUFGABE: EINEN EIMER ANS ZIEL TRAGEN, Pfeil zum Ziel", ("erklaerung",), "schema")
label(b, t, "Aufgabe: einen Eimer ans Ziel tragen", X, Y - 380, 66, INK)
arrow(b, A(2, "trag ihn"), X - 200, Y + 300, X + 650, Y + 300, RED, 7)
t = S(2, "Mach es so", "Live-Strich", "Unter dem Pfeil grau: SO, WIE ES LEICHTER FÄLLT", ("erklaerung",), "schema")
label(b, t, "so, wie es leichter fällt", X + 200, Y + 400, 56, GREY)
t = S(2, "Was wäre klug", "Mitmach-Test", "Kamera fährt: WAS WÄRE KLUG? Countdown 3-2-1 in Rot", ("geschehen",), "schema", "frage:klug")
X, Y = pan(2, 2, t)
schluesselwort(b, t, X, Y - 330, "Was wäre klug?", 120, INK)
for i, n_ in enumerate("321"):
    tt = t + 0.6 + i * 0.5; _m = b.mark(); b.txt(tt, 0.15, n_, X, Y + 80, 200, RED); b.clear(_m, b.mark(), tt + 0.45)
t = S(2, "Natürlich den hinteren", "Ursache-Wirkungs-Kette", "Der hintere Eimer wird rot eingekreist, kurzer Pfeil zum Ziel: NUR EIN KURZES STÜCK", ("erklaerung",), "schema")
gang(t - 0.3, X, Y + 150, 1300); eimer(t, X + 250, Y + 100, 0.6); b.s(t + 0.3, 0.3, circle(X + 250, Y + 60, 110, n=30), RED, 7)
t2 = A(2, "Dann musst"); arrow(b, t2, X + 330, Y + 250, X + 560, Y + 250, RED, 7); label(b, t2 + 0.3, "nur ein kurzes Stück", X + 300, Y + 420, 56, RED)
motion(2, "Doch die meisten", "flip", {"teaser": "Klug wäre …", "front": {"icon": "idea", "title": "den hinteren Eimer nehmen"}, "back": {"title": "die meisten nahmen den vorderen", "sub": "und trugen ihn den ganzen Weg"}, "at": 1.8}, 4.6,
       "Mythos dreht sich um: KLUG WÄRE: DEN HINTEREN EIMER NEHMEN – dreht sich: DIE MEISTEN NAHMEN DEN VORDEREN", ("erklaerung",), "schema", "antwort:klug")
t = S(2, "Sie griffen zum", "Figur bewegt sich", "Kamera fährt: eine Figur trägt den vorderen Eimer den ganzen Gang entlang, rote Klammer GANZER WEG", ("geschehen",), "exakt")
X, Y = pan(2, 3, t)
gang(t - 0.3, X, Y + 50); walker(b, t, t + 3.5, X - 500, X + 600, Y + 200, 0.6)
b.s(t + 0.5, 1.5, line(X - 500, Y + 330, X + 600, Y + 330, n=20), RED, 7); label(b, t + 1.5, "ganzer Weg", X + 50, Y + 430, 60, RED)
t = S(2, "Mehr Anstrengung", "Gewicht auf den Schultern", "Über dem Gang: MEHR ANSTRENGUNG, KEIN VORTEIL – ein Gewicht wächst auf einer Figur", ("gefuehl",), "schema")
label(b, t, "mehr Anstrengung", X - 350, Y - 380, 66, INK); label(b, A(2, "kein Vorteil"), "kein Vorteil", X + 350, Y - 380, 66, RED)
t = S(2, "Warum?", "Mitmach-Test", "Kamera fährt: großes rotes WARUM?", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(2, 4, t)
b.txt(t, 0.4, "Warum?", X, Y - 200, 180, RED)
t = S(2, "Die Studierenden sagten", "Experiment nachgespielt", "Drei Studierende mit Sprechblasen, in allen derselbe Satz", ("geschehen",), "schema")
for i in range(3): fig(t + i * 0.2, X - 500 + i * 500, Y + 470, 0.7, face="happy")
t = S(2, "Ich wollte", "Live-Strich", "In der großen Blase: SO SCHNELL WIE MÖGLICH ERLEDIGT! mit rotem Haken", ("gefuehl",), "schema", "antwort:warum")
bubble(b, t, X, Y + 30, 1100, 200, "so schnell wie möglich erledigt!", 64); checkbox(t + 0.8, X + 640, Y + 30, 90, t + 1.4)
t = S(2, "Rosenbaum machte", "Schlüsselwort erscheint", "Kamera fährt: PRÄKRASTINATION wird groß geschrieben und rot unterstrichen, daneben 2014", ("erklaerung", "zeit"), "exakt", num="2014")
X, Y = pan(2, 5, t)
label(b, t, "2014", X + 600, Y - 380, 80, RED)
schluesselwort(b, A(2, "Präkrastination"), X, Y - 220, "Präkrastination", 150, INK)
t = S(2, "Das Gegenteil von", "Mythos durchstreichen", "Darunter: AUFSCHIEBEN wird rot durchgestrichen, Pfeil: SOFORT", ("erklaerung",), "schema")
streich(t, X - 350, Y, "aufschieben", 90, t + 0.8); arrow(b, t + 1.0, X - 50, Y - 20, X + 200, Y - 20, RED, 7); label(b, t + 1.3, "sofort!", X + 380, Y, 90, RED)
t = S(2, "Dinge sofort", "Live-Strich", "Eine To-do-Liste, drei Punkte werden in schneller Folge abgehakt", ("geschehen",), "schema")
for i in range(3): checkbox(t + i * 0.3, X - 300 + i * 300, Y + 300, 100, t + 0.6 + i * 0.4)
motion(2, "In neun Experimenten", "counter", {"label": "ROSENBAUM, GONG & POTTS 2014", "value": 257, "suffix": " Studierende", "caption": "IN 9 EXPERIMENTEN – DAS MUSTER IN VIELEN VARIANTEN"}, 4.4,
       "Zahl rot eingekreist: 257 STUDIERENDE – in 9 Experimenten", ("zahl",), "exakt", num="257 Studierende, 9 Experimente")
t = S(2, "zeigte sich", "Live-Strich", "Auf dem Board unter dem Haken-Raster: 9 EXPERIMENTE – VIELE VARIANTEN", ("zahl",), "exakt", num="9 Experimente")
label(b, t, "9 Experimente, viele Varianten", X, Y + 470, 56, GREY)
t = S(2, "Und es betrifft", "Live-Strich", "Kamera fährt: NICHT NUR MENSCHEN – eine gezeichnete Taube entsteht", ("geschehen",), "schema")
X, Y = pan(2, 6, t)
label(b, t, "nicht nur Menschen …", X - 300, Y - 330, 70, INK); taube(t + 0.5, X - 300, Y + 120, 1.4)
t = S(2, "Ein Team an der", "Live-Strich", "Ortsmarke IOWA, USA und Karteikarte 2015 · Wasserman & Brzykcy · Tauben", ("ort", "person"), "exakt", num="2015")
pin(b, t, X + 350, Y - 250, "Iowa, USA", RED, 56); karteikarte(b, t + 0.4, X + 450, Y + 200, "2015", "Wasserman & Brzykcy", "Tauben", sound=False)
t = S(2, "Grund Nummer zwei", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 2 ABHAKEN wird rot abgehakt", ("zahl",), "exakt", num="Grund 2")
X, Y = pan(2, 7, t); stationen(2, t, X, Y)
t = S(2, "Manche Menschen wollen", "Live-Strich", "Großes Kästchen, ein roter Haken wird gesetzt", ("geschehen",), "schema", "antwort:unterschied")
checkbox(t + 0.3, X, Y + 380, 140, t + 1.0)
t = S(2, "Und übertragen", "Live-Strich", "Kamera fährt: Kalender mit dem Eintrag TERMIN, daneben ein leeres Kästchen", ("geschehen",), "schema")
X, Y = pan(2, 8, t)
kalender(t, X - 450, Y - 50, 460, 380, "Termin"); checkbox(t + 0.5, X - 120, Y - 50, 110)
t = S(2, "Die Aufgabe ist erst", "Figur bewegt sich", "Die Hauptfigur läuft zu einer Tür und kommt an", ("geschehen",), "schema")
door(b, t, X + 600, Y + 470); walker(b, t, t + 2.0, X - 100, X + 420, Y + 470, 0.8, hero=True, hide=t + 2.05); hero(t + 2.05, X + 420, Y + 470, 0.8, face="happy")
t = S(2, "Je früher du", "Zahl in Handschrift", "Im Kästchen beim Kalender erscheint ein großer roter Haken: FRÜHER ABGEHAKT", ("erklaerung",), "schema")
b.s(t, 0.25, poly((X - 160, Y - 50), (X - 125, Y - 15), (X - 60, Y - 110), n=5), RED, 14); treffer(t + 0.2, 0.4)
label(b, t + 0.4, "früher abgehakt", X - 300, Y + 220, 64, RED)
t = S(2, "Aber warum ist", "Blick in den Kopf", "Kamera fährt in einen Kopf: Gedankenblase mit Haken und Fragezeichen – WARUM SO STARK?", ("gefuehl",), "schema", "frage:drang")
X, Y = pan(2, 9, t)
kopf_blase(t, X, Y); check(b, t + 0.6, X + 50, Y - 150, 1.6, RED); frage_rot(t + 1.0, X + 350, Y - 190, 180)
label(b, A(2, "schwereren Weg"), "lieber den schweren Weg?", X + 200, Y + 300, 64, INK)

# ===================== K3 Der volle Kopf =====================
t = S(3, "Rosenbaums Erklärung", "Schlüsselwort erscheint", "Groß: ARBEITSGEDÄCHTNIS, rot unterstrichen, darunter ein Kopf", ("erklaerung",), "schema", "antwort:drang")
X, Y = pan(3, 0, t)
schluesselwort(b, A(3, "Arbeitsgedächtnis"), X, Y - 300, "Arbeitsgedächtnis", 130, INK)
head_profile(b, t, X - 500, Y + 250, 220, INK, 10, 0.6); label(b, t + 0.3, "Erklärung:", X - 500, Y - 420, 60, GREY)
t = S(3, "Das ist so etwas", "Metapher verwandelt sich", "Kamera fährt: im Kopf wird ein Notizblock gezeichnet", ("erklaerung",), "schema")
X, Y = pan(3, 1, t)
kopf_blase(t, X, Y, 800, 600, -620, 200, 250, -40); notizblock(t + 0.5, X + 250, Y - 30, 340, 380)
t = S(3, "Er ist klein", "Live-Strich", "Neben dem Block: KLEIN!", ("erklaerung",), "schema")
label(b, t, "klein!", X + 650, Y - 300, 80, RED)
t = S(3, "Nur wenige Dinge", "Live-Strich", "Im Block erscheinen drei Einträge: EIMER, TERMIN, E-MAIL", ("erklaerung",), "schema")
for i, s_ in enumerate(("Eimer", "Termin", "E-Mail")): label(b, t + i * 0.4, s_, X + 250, Y - 110 + i * 85, 56, INK)
t = S(3, "Den Eimer sofort", "Mythos durchstreichen", "EIMER wird im Block rot durchgestrichen, ein Platz wird frei", ("erklaerung",), "schema")
b.s(A(3, "Ein Punkt"), 0.3, line(X + 170, Y - 125, X + 330, Y - 130, n=6), RED, 10); b.snd("gs_paper.wav", A(3, "Ein Punkt"), 0.3)
label(b, A(3, "der Notizblock wird frei"), "Platz frei!", X + 780, Y + 200, 64, RED)
t = S(3, "Zweitausendneunzehn", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2019 · Fournier u. a. (mit Rosenbaum) · Eimer + Ziffern", ("zeit", "person"), "exakt", num="2019")
X, Y = pan(3, 2, t)
karteikarte(b, t, X - 380, Y - 100, "2019", "Fournier u. a.", "mit Rosenbaum")
t = S(3, "Diesmal mussten", "Experiment nachgespielt", "Rechts eine Figur mit Gedankenblase voller Ziffern: 7 3 9 1 5 8", ("geschehen",), "exakt")
fig(t, X + 350, Y + 470, 0.8, face="worried"); bubble(b, t + 0.3, X + 450, Y - 150, 560, 230, "7 3 9 1 5 8", 80)
t = S(3, "Ihr Kopf war", "Gewicht auf den Schultern", "Über der Figur wächst ein Gewicht: KOPF VOLL", ("gefuehl",), "schema")
gewicht(b, X + 350, Y + 230, [(t, 0.0), (t + 1.0, 0.7)], t, label_txt="voll")
t = S(3, "Und diese Gruppe", "Experiment nachgespielt", "Kamera fährt: die Figur greift sofort zum nahen Eimer, der nahe Eimer wird rot eingekreist", ("geschehen",), "exakt")
X, Y = pan(3, 3, t)
gang(t - 0.3, X, Y - 170, 1300); eimer(t, X - 350, Y - 200, 0.6, RED); eimer(t, X + 300, Y - 200, 0.6)
b.s(t + 0.5, 0.3, circle(X - 350, Y - 240, 110, n=30), RED, 7); fig(t + 0.2, X - 550, Y + 470, 0.7, face="worried")
t = S(3, "Je voller der", "Handgezeichnetes Diagramm", "Achsen KOPF VOLL / DRANG ABZUHAKEN, eine rote Linie steigt", ("vergleich",), "schema")
achsen(t - 0.2, X + 150, Y + 430, 650, 220, "Kopf voll", "Drang")
kurve(t + 0.4, X + 150, Y + 430, 650, 220, [0.15, 0.3, 0.5, 0.75, 0.95], RED, 1.4)
t = S(3, "Jetzt denk an", "Blick in den Kopf", "Kamera fährt: die Hauptfigur sitzt, über ihr ein Kalender TERMIN", ("geschehen",), "schema")
X, Y = pan(3, 4, t)
hero(t, X - 550, Y + 470, 0.9, pose="sit"); kalender(t + 0.3, X - 500, Y - 250, 300, 240, "Termin")
t = S(3, "Solange du nicht", "Gedankenschleife", "Um den Kopf der Hauptfigur kreist eine rote Schleife, immer schneller", ("gefuehl",), "schema")
T_SCHL = t
schleife(b, t, t + 30, X - 550, Y + 230, 190, RED, hide=A(3, "In dem Moment") - 0.1)
for i, (ph, s_) in enumerate((("Wann muss", "Wann muss ich los?"), ("Wie ist der", "Wie ist der Verkehr?"), ("Finde ich", "Parkplatz?"), ("Habe ich", "Alles dabei?"))):
    tt = S(3, ph, "Gedankenschleife", f"Neben der Schleife schreibt sich: {s_.upper()}", ("gefuehl",), "schema")
    label(b, tt, s_, X + 250, Y - 300 + i * 160, 64, INK if i % 2 == 0 else RED)
t = S(3, "In dem Moment", "Pose wechselt", "Kamera fährt: die Hauptfigur steht vor der Tür, die Schleife ist weg, sie atmet aus", ("geschehen", "gefuehl"), "exakt")
X, Y = pan(3, 5, t)
door(b, t, X + 200, Y + 470); hero(t + 0.2, X - 50, Y + 470, 0.9, face="happy")
t = S(3, "Erledigt", "Zahl in Handschrift", "Großer roter Haken und ERLEDIGT.", ("erklaerung",), "schema")
check(b, t, X + 600, Y, 2.5, RED); treffer(t + 0.2, 0.45); label(b, t + 0.3, "erledigt.", X + 600, Y + 250, 80, RED)
t = S(3, "Grund Nummer drei", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 3 KOPF FREI wird rot abgehakt, darunter (VERMUTUNG)", ("zahl",), "exakt", num="Grund 3")
X, Y = pan(3, 6, t); stationen(3, t, X, Y); label(b, t + 1.0, "(Vermutung)", X, Y + 300, 56, GREY)
motion(3, "Zu früh zu kommen", "flow", {"label": "VERMUTUNG", "nodes": [{"icon": "clock", "label": "Termin offen"}, {"icon": "brain", "label": "Schleife im Kopf"}, {"icon": "happy", "label": "angekommen = Kopf frei"}], "packet": "doc"}, 4.6,
       "Gedankenwolken-Ablauf: TERMIN OFFEN → SCHLEIFE IM KOPF → ANGEKOMMEN = KOPF FREI", ("erklaerung",), "schema")
t = S(3, "Vielleicht kennst", "Hauptfigur (blaue Locke, oranger Schal)", "Kamera fährt: die Hauptfigur mit Sprechblase ERST WENN ICH DA BIN …", ("gefuehl",), "schema")
X, Y = pan(3, 7, t)
hero(t, X - 500, Y + 470, 0.9, face="happy"); bubble(b, t + 0.3, X + 150, Y - 100, 1000, 260, "Erst wenn ich da bin …", 66)
label(b, A(3, "kann ich mich"), "… kann ich mich entspannen.", X + 150, Y + 150, 60, RED)
t = S(3, "Doch bei manchen", "Mitmach-Test", "Kamera fährt: eine abgedeckte Karte ??? und ein angedeuteter Arm", ("geschehen",), "schema")
X, Y = pan(3, 8, t)
deckkarte(t, X - 300, Y - 200, "???", 560, 220)
t = S(3, "Und man erkennt", "Live-Strich", "Ein Unterarm mit Armbanduhr wird gezeichnet, rotes Fragezeichen", ("geschehen",), "schema", "frage:handgelenk")
handgelenk(t, X + 50, Y + 250, 1.0); frage_rot(t + 0.8, X + 600, Y + 100, 200)

# ===================== K4 Die Uhr am Handgelenk =====================
t = S(4, "Zweitausendfünfzehn", "Studien-Karteikarte", "Karteikarte 2015 · Ellis & Jenkins · Großbritannien, Ortsmarke UK", ("zeit", "ort", "person"), "exakt", num="2015")
X, Y = pan(4, 0, t)
pin(b, t, X - 600, Y - 250, "Großbritannien", RED, 56); karteikarte(b, t + 0.3, X + 250, Y - 120, "2015", "Ellis & Jenkins", "Großbritannien")
t = S(4, "Die Psychologen David", "Live-Strich", "Unter der Karte zwei Forscher-Figuren mit Klemmbrett", ("person",), "schema")
fig(t, X + 100, Y + 470, 0.6); fig(t + 0.2, X + 400, Y + 470, 0.6, face="happy"); blatt(t + 0.4, X + 640, Y + 350, 120, 160, 4)
t = S(4, "Sind Menschen, die", "Zwei Wege", "Kamera fährt: das Board teilt sich: links MIT UHR (Arm mit Uhr), rechts OHNE UHR", ("vergleich",), "schema", "antwort:handgelenk")
X, Y = pan(4, 1, t)
zwei_wege(b, t, X, Y, "mit Uhr", "ohne Uhr", 820, 80); handgelenk(t + 0.5, X - 450, Y + 50, 0.6); handgelenk(t + 0.8, X + 450, Y + 50, 0.6, uhr_=False)
t = S(4, "In ersten Umfragen", "Live-Strich", "Links unter dem Arm: Fragebogen, rot: ETWAS GEWISSENHAFTER", ("vergleich",), "schema")
blatt(t, X - 650, Y + 300, 160, 200, 4); label(b, A(4, "etwas gewissenhafter"), "etwas gewissenhafter", X - 290, Y + 330, 54, RED)
t = S(4, "In einer weiteren", "100 Figuren", "Kamera fährt: 85 kleine Figuren erscheinen im Raster, 85 wird eingekreist", ("zahl",), "exakt", num="85 Menschen")
X, Y = pan(4, 2, t)
figuren(t, X - 250, Y + 60, 85, cols=17, dx=60, dy=95); zahl2(A(4, "fünfundachtzig") + 0.3, X + 700, Y - 250, "85", 150)
t = S(4, "und die Forscher", "Studie im Zeitraffer", "Rechts eine Uhr und ein Klemmbrett: ANKUNFT NOTIERT", ("geschehen",), "schema")
clock(b, t, X + 700, Y + 150, 80); label(b, t + 0.4, "Ankunft notiert", X + 700, Y + 330, 50, INK)
motion(4, "Ergebnis", "bars", {"label": "ELLIS & JENKINS 2015", "title": "Minuten zu früh (im Schnitt)", "unit": " Min.", "bars": [["mit Uhr", 4.1, True], ["ohne Uhr", 0.9, False]]}, 4.6,
       "Schraffur-Balken: MIT UHR 4,1 Min. zu früh (rot), OHNE UHR 0,9 Min.", ("vergleich", "zahl"), "exakt", num="4 Minuten")
t = S(4, "Wer keine trug", "Zahl in Handschrift", "Kamera fährt: 4 MIN. links eingekreist, rechts UNTER 1 MIN.", ("zahl", "vergleich"), "exakt", num="4 Minuten, 1 Minute")
X, Y = pan(4, 3, t)
zahl2(t, X - 400, Y - 150, "4 Min.", 150); zahl(b, t + 0.5, X + 400, Y - 150, "< 1 Min.".replace("<", "unter"), 110, INK, kreis=False, sound=False)
t = S(4, "Ob die Uhr", "Ursache-Wirkungs-Kette", "Darunter: UHR und PÜNKTLICH, zwei Pfeile in beide Richtungen mit Fragezeichen", ("erklaerung",), "schema")
label(b, t, "Uhr", X - 400, Y + 250, 80, INK); label(b, t + 0.2, "pünktlich", X + 400, Y + 250, 80, INK)
arrow(b, t + 0.5, X - 250, Y + 210, X + 200, Y + 210, RED, 6); arrow(b, A(4, "oder ob"), X + 200, Y + 300, X - 250, Y + 300, RED, 6)
frage_rot(A(4, "kann die Studie"), X, Y + 150, 120); label(b, A(4, "kann die Studie"), "Zusammenhang, nicht Ursache", X, Y + 420, 54, GREY)
motion(4, "Aber sie passt", "stack", {"label": "FORSCHUNGSLAGE", "cards": [["Back u. a.", "2006"], ["Ellis & Jenkins", "2015"], ["Werner u. a.", "2015"]], "symbol": "?", "question": "Wer kommt früh?"}, 4.2,
       "Studien-Stapel: BACK U. A. 2006, ELLIS & JENKINS 2015, WERNER U. A. 2015 – Frage: WER KOMMT FRÜH?", ("erklaerung",), "schema")
t = S(4, "Zweitausendsechs", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2006 · Back u. a. · Deutschland · 92 Studierende", ("zeit", "person", "ort"), "exakt", num="2006, 92 Studierende")
X, Y = pan(4, 4, t)
karteikarte(b, t, X - 380, Y - 150, "2006", "Back u. a., Deutschland", "92 Studierende"); zahl2(A(4, "zweiundneunzig"), X + 500, Y - 200, "92", 150)
t = S(4, "Erst ein Persönlichkeitstest", "Studie im Zeitraffer", "Zeitstrahl: FRAGEBOGEN → TAGE SPÄTER → EXPERIMENT, Uhr misst die Ankunft", ("zeit", "geschehen"), "schema")
blatt(t, X - 550, Y + 280, 140, 180, 4); arrow(b, A(4, "Tage später"), X - 420, Y + 280, X + 100, Y + 280, INK, 6); label(b, A(4, "Tage später"), "Tage später", X - 160, Y + 230, 50, GREY)
fig(A(4, "ein Experiment"), X + 250, Y + 470, 0.55)
t = S(4, "Und dabei wurde", "Studie im Zeitraffer", "Eine Stoppuhr erscheint neben der ankommenden Figur: ANKUNFT GEMESSEN", ("geschehen",), "schema")
clock(b, t, X + 550, Y + 250, 80); label(b, t + 0.5, "gemessen", X + 550, Y + 420, 56, RED)
t = S(4, "Am deutlichsten", "Handgezeichnetes Diagramm", "Kamera fährt: Balken GEWISSENHAFTIGKEIT wächst am höchsten (rot), daneben zwei abgedeckte Balken", ("vergleich",), "schema")
X, Y = pan(4, 5, t)
bars(b, X, Y + 300, [(t + 0.3, 0.85, RED, "gewissenhaft"), (A(4, "verträglicher"), 0.45, INK, "verträglich"), (A(5, "In derselben") , 0.35, INK, "Sorgen")], h=520, bw=220, gap=130, axis_t=t)
label(b, t + 0.6, "hängt am deutlichsten zusammen", X, Y - 380, 60, INK)
t = S(4, "Grund Nummer vier", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 4 GEWISSENHAFT wird rot abgehakt", ("zahl",), "exakt", num="Grund 4")
X, Y = pan(4, 6, t); stationen(4, t, X, Y)
t = S(4, "Gewissenhafte Menschen", "Hauptfigur (blaue Locke, oranger Schal)", "Die Hauptfigur mit Plan-Liste, ein Versprechen wird abgehakt", ("geschehen",), "schema")
hero(t, X - 650, Y + 470, 0.7, face="happy"); label(b, t + 0.3, "planen voraus", X - 250, Y + 330, 56, INK)
t = S(4, "Für sie ist", "Zeitstrahl Leben", "Kamera fährt: Planbalken WEG | PUFFER (rot) | TERMIN – der Puffer gehört zum Plan", ("erklaerung",), "schema")
X, Y = pan(4, 7, t)
zeitleiste(t, X, Y - 100, 1300, [(t + 0.1, 0.45, "Weg", INK), (t + 0.5, 0.2, "Puffer", RED), (t + 0.8, 0.35, "Termin", INK)])
label(b, t + 1.2, "Teil des Plans", X, Y + 120, 80, RED)
t = S(4, "Doch die Studie", "Mitmach-Test", "Darunter eine abgedeckte Karte: NOCH ETWAS …", ("geschehen",), "schema")
deckkarte(t, X, Y + 350, "noch etwas …", 560, 150)
t = S(4, "Wer früh kam", "Schlüsselwort erscheint", "Kamera fährt: VERTRÄGLICH wird groß geschrieben, zwei Figuren mit Herz", ("erklaerung",), "schema")
X, Y = pan(4, 8, t)
schluesselwort(b, A(4, "verträglicher"), X, Y - 280, "verträglich", 130, INK); fig(t, X - 250, Y + 470, 0.7, face="happy"); fig(t + 0.2, X + 250, Y + 470, 0.7, face="happy"); heart(b, t + 0.6, X, Y + 150, 3.0)
t = S(4, "Das sind Menschen", "Netz der Menschen", "Rund um die zwei Figuren verbinden sich weitere Figuren mit Linien", ("erklaerung",), "schema")
netz(b, t, [(X - 750, Y + 300), (X - 550, Y + 0), (X + 550, Y + 0), (X + 750, Y + 300)], [(0, 1), (1, 2), (2, 3)], 0.5)
t = S(4, "Grund Nummer fünf", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 5 RÜCKSICHT wird rot abgehakt", ("zahl",), "exakt", num="Grund 5")
X, Y = pan(4, 9, t); stationen(5, t, X, Y)
t = S(4, "Vielleicht kommst du", "Pose wechselt", "Kamera fährt: die Hauptfigur ist schon da, eine Freundin kommt an – NIEMAND MUSS WARTEN", ("geschehen", "gefuehl"), "schema")
X, Y = pan(4, 10, t)
hero(t, X - 300, Y + 470, 0.9, face="happy"); walker(b, t + 0.3, t + 2.3, X + 900, X + 250, Y + 470, 0.9)
label(b, t + 0.8, "niemand muss warten", X, Y - 250, 80, RED)
t = S(4, "Und dann gab", "Mitmach-Test", "Kamera fährt: abgedeckte Karte 3. ZUSAMMENHANG: ???", ("geschehen",), "schema", "frage:dritter")
X, Y = pan(4, 11, t)
deckkarte(t, X, Y - 150, "3. Zusammenhang: ???", 900, 220)
t = S(4, "Einen, über den", "Pose wechselt", "Darunter die Hauptfigur mit verlegenem Gesicht, Finger vor dem Mund", ("gefuehl",), "schema")
hero(t, X, Y + 470, 0.8, face="worried"); label(b, t + 0.4, "pssst …", X + 280, Y + 200, 70, GREY)

# ===================== K5 Die Sorge als Puffer =====================
t = S(5, "In derselben Studie", "Blick in den Kopf", "Kopf mit Gedankenblase, darin eine dunkle Wolke mit Blitz: SORGEN", ("gefuehl",), "schema", "antwort:dritter")
X, Y = pan(5, 0, t)
kopf_blase(t, X, Y); cloud(b, t + 0.5, X + 200, Y - 170, 1.6, INK); b.s(t + 1.0, 0.2, poly((X + 220, Y - 120), (X + 180, Y - 40), (X + 230, Y - 40), (X + 190, Y + 40), n=3), RED, 8)
t = S(5, "Psychologen nennen", "Schlüsselwort erscheint", "Darunter groß: NEUROTIZISMUS, rot unterstrichen", ("erklaerung",), "exakt")
schluesselwort(b, t, X + 150, Y + 300, "Neurotizismus", 120, INK)
t = S(5, "Das klingt hart", "Live-Strich", "Kamera fährt: KLINGT HART … in Grau", ("erklaerung",), "schema")
X, Y = pan(5, 1, t)
label(b, t, "klingt hart …", X - 400, Y - 330, 70, GREY)
t = S(5, "Gefühle wie Unruhe", "Innerer Regler", "Ein Regler RUHIG · UNRUHIG, die Nadel schlägt schnell und weit aus", ("gefuehl",), "schema")
dial(b, t, X - 100, Y + 50, "ruhig  ·  unruhig"); dial_needle(b, X - 100, Y + 50, [(t + 0.2, 0.3), (t + 0.8, 0.9), (t + 1.4, 0.5), (t + 2.0, 0.95)], t + 0.2)
label(b, A(5, "schneller und stärker"), "schneller & stärker", X + 550, Y - 150, 64, RED)
t = S(5, "Der Zusammenhang war", "Handgezeichnetes Diagramm", "Ein kleiner schraffierter Balken: ZUSAMMENHANG KLEIN", ("vergleich",), "schema")
bars(b, X + 550, Y + 400, [(t + 0.2, 0.25, INK, "")], h=400, bw=160, axis_t=t); label(b, t + 0.5, "nicht groß", X + 300, Y + 250, 60, GREY)
t = S(5, "Aber er ergibt", "Ursache-Wirkungs-Kette", "Kamera fährt: eine Kette mit fünf Gliedern wird gezeichnet: Weg zum Termin", ("erklaerung",), "schema")
X, Y = pan(5, 2, t)
NODES = [(X - 760, Y - 60), (X - 380, Y - 60), (X, Y - 60), (X + 380, Y - 60), (X + 760, Y - 60)]
kette(b, t, NODES, INK, 70, 0)
for i, (ph, s_) in enumerate((("Der Wecker", "Wecker"), ("Die Bahn", "Bahn"), ("Der Stau", "Stau"), ("Der Parkplatz", "Parkplatz"), ("Der richtige", "Eingang"))):
    tt = A(5, ph); x, y = NODES[i]
    b.s(tt, 0.3, circle(x, y, 95, n=30), INK, 7); b.txt(tt + 0.2, 0.3, s_, x, y + 18, 46, INK)
S(5, "Der Wecker", "Ursache-Wirkungs-Kette", "Erstes Glied WECKER, dann BAHN, STAU – jedes Glied erscheint beim Wort", ("erklaerung",), "schema")
S(5, "Der Parkplatz", "Ursache-Wirkungs-Kette", "Viertes und fünftes Glied: PARKPLATZ, EINGANG", ("erklaerung",), "schema")
t = S(5, "Jedes Glied kann", "Live-Strich", "Zwischen Bahn und Stau reißt die Kette: roter Zickzack-Riss", ("geschehen",), "schema")
b.s(t, 0.3, poly((X - 200, Y - 150), (X - 170, Y - 90), (X - 210, Y - 40), (X - 170, Y + 20), n=3), RED, 10); b.snd("gs_paper.wav", t, 0.3)
t = S(5, "Wer sich schnell", "Live-Strich", "Alle fünf Glieder werden gleichzeitig rot eingekreist: ALLES AUF EINMAL", ("erklaerung",), "schema")
for i, (x, y) in enumerate(NODES): b.s(t + i * 0.08, 0.3, circle(x, y, 120, n=30), RED, 6)
label(b, t + 0.6, "alles auf einmal", X, Y + 250, 70, RED)
t = S(5, "Und plant für", "Handgezeichnetes Diagramm", "Kamera fährt: Puffer-Blöcke stapeln sich: +5 BAHN", ("zahl",), "schema")
X, Y = pan(5, 3, t)
BL = [(A(5, "Fünf Minuten"), "+5 Bahn", 100), (A(5, "zehn für"), "+10 Stau", 200), (A(5, "fünf für den"), "+5 Parkplatz", 100)]
yy = Y + 400
for tt, s_, hh in BL:
    b.s(tt, 0.3, rect(X - 600, yy - hh, 420, hh), RED, 7); b.txt(tt + 0.2, 0.3, s_, X - 390, yy - hh / 2 + 18, 50, RED); yy -= hh + 10
t = S(5, "Fünf Minuten", "Zahl in Handschrift", "Die Blöcke +5, +10, +5 erscheinen nacheinander", ("zahl",), "exakt", num="5 Minuten, 10 Minuten")
t = S(5, "Am Ende sitzt", "Zahl in Handschrift", "Rechts: = 20 MIN. rot eingekreist, darunter das Auto", ("zahl",), "exakt", num="20 Minuten")
zahl2(t, X + 400, Y - 200, "20 Min.", 150); auto(t + 0.6, X + 400, Y + 350, 0.6)
t = S(5, "Grund Nummer sechs", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 6 SORGE wird rot abgehakt", ("zahl",), "exakt", num="Grund 6")
X, Y = pan(5, 4, t); stationen(6, t, X, Y)
t = S(5, "Der Puffer ist eine", "Metapher verwandelt sich", "Ein Regenschirm wird gezeichnet: PUFFER = VERSICHERUNG", ("erklaerung",), "schema")
schirm(t + 0.5, X - 500, Y + 330, 0.6); label(b, t + 1.0, "Puffer = Versicherung", X + 250, Y + 380, 70, RED)
t = S(5, "Und das ist nicht", "Pose wechselt", "Kamera fährt: die Hauptfigur zuckt die Schultern: NICHT UNBEDINGT SCHLECHT", ("gefuehl",), "schema")
X, Y = pan(5, 5, t)
hero(t, X - 600, Y + 470, 0.8, pose="arms_up"); label(b, t + 0.3, "nicht unbedingt schlecht", X - 300, Y - 330, 64, INK)
t = S(5, "Eine Studie mit", "Studien-Karteikarte", "Karteikarte 2024 · Bok u. a. · Wirtschaftsstudierende", ("zeit", "person"), "exakt", num="2024")
karteikarte(b, A(5, "zweitausendvierundzwanzig"), X + 380, Y - 150, "2024", "Bok u. a.", "Wirtschaftsstudierende")
t = S(5, "Wer sehr diszipliniert", "Innerer Regler", "Unter der Karte: zwei Regler DISZIPLIN hoch und UNRUHE hoch, daneben ein Quiz-Blatt mit rotem Haken: FRÜHER AB", ("vergleich",), "schema")
dial(b, t, X - 200, Y + 250, "Disziplin"); dial_needle(b, X - 200, Y + 250, [(t + 0.2, 0.1), (t + 0.8, 0.9)], t + 0.2)
S(5, "gab seine", "Live-Strich", "Ein Quiz-Blatt erscheint, ein roter Haken: FRÜHER ABGEGEBEN, BESSER ABGESCHNITTEN", ("vergleich",), "schema")
blatt(A(5, "gab seine"), X + 380, Y + 300, 180, 230, 4); check(b, A(5, "schnitt besser"), X + 380, Y + 300, 1.2, RED)
motion(5, "Die Forschenden vermuten", "flip", {"teaser": "Unruhe ist …", "front": {"icon": "sad", "title": "nur eine Schwäche?"}, "back": {"title": "manchmal ein Antrieb", "sub": "Bok u. a. 2024 (Zusammenhang)"}, "at": 1.8}, 4.4,
       "Mythos dreht sich um: UNRUHE IST NUR EINE SCHWÄCHE? – dreht sich: MANCHMAL EIN ANTRIEB", ("erklaerung",), "schema")
t = S(5, "Allerdings", "Mythos durchstreichen", "Kamera fährt: FRÜH = BESORGT wird rot durchgestrichen", ("erklaerung",), "schema")
X, Y = pan(5, 6, t)
streich(t + 0.3, X - 300, Y - 300, "früh = besorgt", 90, A(5, "ist besorgt"))
t = S(5, "Manche sind einfach", "Tagesuhr", "Eine Sonne geht auf, eine Figur steht hellwach daneben", ("geschehen",), "schema")
sonne(t, X - 500, Y + 100, 80); fig(t + 0.3, X - 250, Y + 470, 0.8, face="happy", pose="arms_up")
t = S(5, "Und das bringt", "Live-Strich", "Rechts eine Lerche und eine Eule werden gezeichnet, dazwischen ?", ("geschehen",), "schema", "frage:lerche")
vogel(A(5, "Lerchen"), X + 250, Y + 100, 0.9); vogel(A(5, "Eulen"), X + 650, Y + 120, 0.9, eule=True)

# ===================== K6 Lerchen und Eulen =====================
t = S(6, "Pädagogische Hochschule", "Studien-Karteikarte", "Ortsmarke Heidelberg, Karteikarte 2015 · Werner u. a. · PH Heidelberg · 267 Studierende", ("ort", "zeit"), "exakt", num="2015")
X, Y = pan(6, 0, t)
pin(b, t, X - 620, Y - 250, "Heidelberg", RED, 64); karteikarte(b, t + 0.3, X - 300, Y + 180, "2015", "Werner u. a.", "PH Heidelberg")
t = S(6, "Morgens, Viertel", "Tagesuhr", "Rechts eine große Uhr, Zeiger springt auf 8:15 – VORLESUNG 8:15 UHR", ("zeit",), "exakt", num="8:15 Uhr")
uhr(t, X + 450, Y - 50, 200, 7.0, [(t + 0.6, 8.25)], "8:15 Uhr")
t = S(6, "Ein Forschungsteam notiert", "Studie im Zeitraffer", "Kamera fährt: ein Hörsaal füllt sich mit kleinen Figuren", ("geschehen",), "exakt")
X, Y = pan(6, 1, t)
hoersaal(t, X, Y - 50)
motion(6, "Zweihundertsiebenundsechzig", "counter", {"label": "WERNER, GEISLER & RANDLER 2015", "value": 267, "suffix": " Studierende", "caption": "MORGENMENSCH ODER ABENDMENSCH?"}, 4.4,
       "Zahl rot eingekreist: 267 STUDIERENDE – Morgenmensch oder Abendmensch?", ("zahl",), "exakt", num="267 Studierende")
t = S(6, "Lerchen oder", "Zwei Wege", "Kamera fährt: links Sonne + Lerche, rechts Mond + Eule, Trennlinie", ("vergleich",), "schema", "antwort:lerche")
X, Y = pan(6, 2, t)
zwei_wege(b, t - 0.3, X, Y, "Lerche", "Eule", 820, 80); sonne(t, X - 650, Y - 150, 60); vogel(t + 0.3, X - 400, Y + 100, 0.9)
mond(A(6, "Eulen"), X + 650, Y - 150, 60); vogel(A(6, "Eulen") + 0.2, X + 450, Y + 120, 0.9, eule=True)
t = S(6, "Ergebnis", "Zahl in Handschrift", "Unter der Lerche: PÜNKTLICHER mit rotem Haken", ("vergleich",), "schema")
check(b, t + 0.4, X - 400, Y + 300, 1.4, RED); label(b, A(6, "pünktlicher"), "pünktlicher", X - 400, Y + 420, 60, RED)
t = S(6, "Kein Wunder", "Pose wechselt", "Kamera fährt: eine Figur springt fröhlich aus dem Bett", ("geschehen",), "schema")
X, Y = pan(6, 3, t)
bett(t, X - 300, Y + 250); fig(t + 0.6, X + 200, Y + 470, 0.8, face="happy", pose="arms_up"); label(b, t + 0.8, "früh fit", X + 200, Y - 100, 64, INK)
t = S(6, "Spannend ist etwas", "Mitmach-Test", "Rechts eine abgedeckte Karte ???", ("geschehen",), "schema")
deckkarte(t, X + 550, Y - 250, "???", 400, 180)
t = S(6, "Auch der Weg", "Live-Strich", "Kamera fährt: vier Verkehrsmittel entstehen: Auto, Bus, Füße, Fahrrad", ("geschehen",), "schema")
X, Y = pan(6, 4, t)
auto(t, X - 650, Y - 100, 0.5, fahrer=False); bus(t + 0.3, X - 200, Y - 90, 0.7); fuss(t + 0.6, X + 250, Y - 120, 1.0); rad(t + 0.9, X + 650, Y - 110, 0.9)
t = S(6, "Wer mit dem Auto", "Zwei Wege", "Unter Auto und Bus: PÜNKTLICHER (rot, Haken), unter Füße und Rad: SPÄTER (grau)", ("vergleich",), "schema")
label(b, t + 0.5, "meist pünktlicher", X - 430, Y + 150, 64, RED); check(b, t + 0.8, X - 430, Y + 300, 1.3, RED)
t = S(6, "zu Fuß", "Live-Strich", "Unter Füße und Rad: EHER SPÄTER (grau)", ("vergleich",), "schema")
label(b, t, "eher später", X + 450, Y + 150, 64, GREY)
t = S(6, "Vielleicht, weil", "Live-Strich", "Kamera fährt: ein Fahrplan mit Abfahrtszeiten, grau (VIELLEICHT)", ("erklaerung",), "schema")
X, Y = pan(6, 5, t)
b.s(t, 0.4, rect(X - 400, Y - 300, 500, 560), INK, 7); label(b, t + 0.2, "Fahrplan", X - 150, Y - 230, 60, INK)
for i, s_ in enumerate(("7:52", "8:02", "8:12")): label(b, t + 0.4 + i * 0.2, s_, X - 150, Y - 100 + i * 110, 60, INK)
label(b, t + 1.0, "(vielleicht)", X + 400, Y - 200, 54, GREY)
t = S(6, "Grund Nummer sieben", "Mitmach-Test", "Rückkehr zum Hook: Grund Nr. 7 LERCHE wird rot abgehakt – alle sieben Stationen", ("zahl",), "exakt", num="Grund 7")
X, Y = pan(6, 6, t); stationen(7, t, X, Y)
t = S(6, "Wer morgens wach", "Metapher verwandelt sich", "Kamera fährt: eine Figur rutscht eine Rutsche hinunter in einen roten Kasten PUFFER", ("erklaerung",), "schema")
X, Y = pan(6, 7, t)
b.s(t, 0.6, line(X - 700, Y - 300, X + 100, Y + 250, n=14), INK, 8); b.s(t + 0.4, 0.4, rect(X + 120, Y + 150, 450, 200), RED, 8)
b.txt(t + 0.7, 0.3, "Puffer", X + 345, Y + 270, 70, RED); walker(b, t + 0.5, t + 2.0, X - 650, X + 300, Y + 140, 0.5, hero=True)
t = S(6, "Das waren sieben", "Board-Panorama", "Kamera fährt kurz zurück über die sieben abgehakten Gründe", ("zahl",), "exakt", "antwort:gruende", num="7 Gründe")
X, Y = pan(6, 8, t)
for i, s_ in enumerate(STAT): label(b, t + i * 0.15, s_, X - 750 + i * 250, Y - 200 + (i % 2) * 100, 56, INK);
for i in range(7): check(b, t + 0.3 + i * 0.12, X - 750 + i * 250, Y - 60 + (i % 2) * 100, 0.6, RED)
t = S(6, "Aber vielleicht", "Live-Strich", "Darunter: UND DIE ANDEREN?", ("erklaerung",), "schema")
label(b, t, "… und die anderen?", X, Y + 250, 70, INK)
t = S(6, "Warum kommen die", "Figur bewegt sich", "Eine Figur rennt rot gehetzt durchs Bild, WARUM ZU SPÄT?", ("geschehen",), "schema", "frage:andere")
walker(b, t, t + 1.8, X - 900, X + 900, Y + 450, 0.6, col=RED); label(b, t + 0.6, "warum zu spät?", X + 450, Y + 360, 64, RED)
t = S(6, "Die Antwort betrifft", "100 Figuren", "Kamera fährt: 100 kleine Figuren – UNS ALLE", ("erklaerung",), "schema")
X, Y = pan(6, 9, t)
hundert(b, t, X, Y, 100, t_rot=t + 1.0, rot_label="uns alle")

# ===================== K7 Warum andere zu spät kommen =====================
t = S(7, "Universität Waterloo", "Studien-Karteikarte", "Ortsmarke Kanada, Karteikarte 1994 · Buehler u. a. · Waterloo · Abschlussarbeiten", ("ort", "person", "zeit"), "exakt", num="1994")
X, Y = pan(7, 0, t)
pin(b, t, X - 620, Y - 250, "Waterloo, Kanada", RED, 60); karteikarte(b, t + 0.3, X + 300, Y - 150, "1994", "Buehler, Griffin & Ross", "Abschlussarbeiten")
t = S(7, "Der Psychologe Roger", "Experiment nachgespielt", "Eine Studentin am Schreibtisch mit einem hohen Papierstapel", ("geschehen",), "schema")
tisch_x = X - 300
b.many(t, 0.5, [line(X - 700, Y + 300, X + 100, Y + 300, n=10), line(X - 650, Y + 300, X - 650, Y + 480, n=4), line(X + 50, Y + 300, X + 50, Y + 480, n=4)], INK, 8)
for i in range(7): b.s(t + 0.4 + i * 0.05, 0.08, rect(X - 200 + (i % 2) * 8, Y + 270 - i * 28, 220, 24), INK, 5)
fig(t + 0.3, X - 500, Y + 470, 0.8, pose="sit")
t = S(7, "Wann wirst du", "Live-Strich", "Sprechblase: WANN BIST DU FERTIG?", ("geschehen",), "schema")
bubble(b, t, X + 450, Y + 250, 600, 200, "Wann bist du fertig?", 60)
t = S(7, "Ihre beste Schätzung", "Zahl in Handschrift", "Kamera fährt: ein Kalender, rot eingekreist: GESCHÄTZT 34 TAGE", ("zahl",), "exakt", num="34 Tage")
X, Y = pan(7, 1, t)
kalender(t, X - 450, Y, 460, 380, "Schätzung"); zahl2(A(7, "vierunddreißig"), X + 300, Y - 150, "34 Tage", 120)
motion(7, "Tatsächlich brauchten", "bars", {"label": "BUEHLER, GRIFFIN & ROSS 1994", "title": "Abschlussarbeit: Tage bis fertig", "unit": " Tage", "bars": [["geschätzt", 33.9, False], ["tatsächlich", 55.5, True]]}, 4.6,
       "Schraffur-Balken: GESCHÄTZT 33,9 TAGE, TATSÄCHLICH 55,5 TAGE (rot)", ("vergleich", "zahl"), "exakt", num="34 Tage, 55 Tage")
t = S(7, "Nicht mal jeder", "100 Figuren", "Kamera fährt: drei Figuren, nur bei einer ist ein halber Haken – NICHT MAL 1 VON 3 PÜNKTLICH FERTIG (29,7 %)", ("zahl",), "exakt", num="30 Prozent")
X, Y = pan(7, 2, t)
for i in range(3): fig(t + i * 0.2, X - 650 + i * 230, Y + 470, 0.7, face="worried" if i else "neutral")
label(b, t + 0.6, "nicht mal 1 von 3 rechtzeitig", X - 420, Y - 150, 58, RED); label(b, t + 0.9, "(29,7 %)", X - 420, Y - 60, 52, GREY)
t = S(7, "Und selbst ihre", "Zahl in Handschrift", "Rechts ein Kreis, knapp zur Hälfte rot schraffiert: SCHLIMMSTER FALL: 49 %", ("zahl",), "exakt", num="49 Prozent")
b.s(t, 0.4, circle(X + 450, Y + 50, 200, n=50), INK, 8)
for i in range(9):
    xx = X + 450 - 185 + i * 21; hh = math.sqrt(max(0, 200 ** 2 - (xx - X - 450) ** 2))
    b.s(t + 0.4 + i * 0.04, 0.08, line(xx, Y + 50 - hh * 0.9, xx, Y + 50 + hh * 0.9, n=4), RED, 6)
label(b, t + 0.5, "schlimmster Fall: 49 %", X + 450, Y - 230, 58, RED)
t = S(7, "Psychologen nennen", "Schlüsselwort erscheint", "Kamera fährt: PLANUNGSFEHLSCHLUSS wird groß geschrieben und unterstrichen", ("erklaerung",), "exakt", "antwort:andere")
X, Y = pan(7, 3, t)
schluesselwort(b, t, X, Y - 300, "Planungsfehlschluss", 130, INK)
t = S(7, "Den Begriff prägten", "Studien-Karteikarte", "Karteikarte 1979 · Kahneman & Tversky · Begriff geprägt", ("zeit", "person"), "exakt", num="1979")
karteikarte(b, A(7, "neunzehnhundertneunundsiebzig") - 0.6, X - 400, Y + 150, "1979", "Kahneman & Tversky", "Begriff geprägt")
t = S(7, "Buehler und seine", "Zeitstrahl Leben", "Rechts ein Zeitstrahl 1979 → 1994: WIE STARK ER WIRKT", ("zeit",), "exakt", num="1979, 1994")
b.s(t, 0.5, line(X + 100, Y + 150, X + 800, Y + 150, n=10), INK, 7); label(b, t + 0.2, "1979", X + 150, Y + 230, 50, INK); label(b, t + 0.4, "1994", X + 750, Y + 230, 50, RED)
label(b, t + 0.7, "wie stark er wirkt", X + 450, Y + 70, 54, RED)
t = S(7, "Wir unterschätzen oft", "Handgezeichnetes Diagramm", "Kamera fährt: zwei Balken GEPLANT (kurz) und WIRKLICH (lang, rot)", ("vergleich",), "schema")
X, Y = pan(7, 4, t)
zeitleiste(t, X - 200, Y - 250, 600, [(t + 0.2, 1.0, "geplant", INK)]); zeitleiste(t + 0.6, X + 0, Y - 100, 1000, [(t + 0.6, 1.0, "wirklich", RED)])
t = S(7, "Auch den Weg", "Live-Strich", "Darunter eine Straße zu einem Gebäude", ("geschehen",), "schema")
b.many(t, 0.6, [line(X - 800, Y + 300, X + 400, Y + 300, n=14), line(X - 800, Y + 420, X + 400, Y + 420, n=14)], INK, 7); haus(t + 0.3, X + 680, Y + 450, 300, 360, True)
t = S(7, "Wir rechnen mit", "Metapher verwandelt sich", "Kamera fährt: eine Ampel (GRÜN) und ein freier Parkplatz mit Haken – DIE PERFEKTE FAHRT", ("geschehen",), "schema")
X, Y = pan(7, 5, t)
ampel(t, X - 500, Y + 50, 1.0); label(b, A(7, "grüne Ampeln"), "grün", X - 350, Y - 150, 60, INK)
b.many(A(7, "freier Parkplatz"), 0.4, [rect(X + 100, Y - 50, 300, 400)], INK, 7); b.txt(A(7, "freier Parkplatz") + 0.3, 0.3, "P", X + 250, Y + 180, 140, INK)
check(b, A(7, "freier Parkplatz") + 0.6, X + 550, Y + 100, 1.3, RED); label(b, t + 0.3, "die perfekte Fahrt", X, Y - 380, 70, RED)
t = S(7, "Und vergessen den", "Live-Strich", "Kamera fährt: drei Autos stehen im Stau, rot: STAU VOM LETZTEN MAL", ("geschehen",), "schema")
X, Y = pan(7, 6, t)
for i in range(3): auto(t + i * 0.25, X - 550 + i * 500, Y + 200, 0.6, fahrer=False)
label(b, t + 0.8, "der Stau vom letzten Mal", X, Y - 250, 70, RED)
t = S(7, "Andere Forscher vermuten", "Blick in den Kopf", "Kamera fährt in einen Kopf: in der Erinnerungsblase ist eine Uhr kleiner gezeichnet – KÜRZER ERINNERT", ("erklaerung",), "schema")
X, Y = pan(7, 7, t)
kopf_blase(t, X, Y); clock(b, t + 0.5, X + 50, Y - 150, 110); clock(b, t + 1.2, X + 380, Y - 150, 55)
arrow(b, t + 1.0, X + 180, Y - 150, X + 300, Y - 150, RED, 6); label(b, A(7, "frühere Aufgaben"), "kürzer erinnert", X + 200, Y + 300, 64, RED)
label(b, t + 0.2, "Roy u. a. 2005", X + 600, Y - 420, 50, GREY)
t = S(7, "Und hier wird", "Mitmach-Test", "Kamera fährt: eine Waage wird gezeichnet", ("erklaerung",), "schema")
X, Y = pan(7, 8, t)
waage(t, X, Y, "Planungsfehler", "Puffer", 0.0)
t = S(7, "Vielleicht gleichen", "Metapher verwandelt sich", "Die Waage pendelt sich aus: PLANUNGSFEHLER links, PUFFER rechts – im Gleichgewicht", ("erklaerung",), "schema")
label(b, t + 0.3, "gleicht aus?", X, Y - 400, 70, RED)
t = S(7, "Sie planen nicht", "Zeitstrahl Leben", "Unter der Waage: PLAN = WEG + PUFFER", ("erklaerung",), "schema")
label(b, t, "Plan = Weg + Puffer", X, Y + 420, 64, INK)
t = S(7, "Belegt ist das", "Live-Strich", "Grau daneben: VERMUTUNG – NICHT BELEGT", ("erklaerung",), "schema")
label(b, t, "(nicht belegt)", X + 650, Y + 200, 54, GREY)
t = S(7, "Wer immer zu früh", "Mythos durchstreichen", "Kamera fährt: SELTSAM wird geschrieben und rot durchgestrichen", ("erklaerung",), "schema")
X, Y = pan(7, 9, t)
streich(t, X - 300, Y - 200, "seltsam", 110, t + 1.0); hero(t + 0.5, X + 400, Y + 470, 0.8, face="happy")
t = S(7, "Doch der Puffer", "Live-Strich", "Ein Preisschild PREIS? wird gezeichnet", ("erklaerung",), "schema", "frage:preis")
preisschild(t, X - 300, Y + 250, "Preis?")
t = S(7, "Und den zahlt", "Live-Strich", "Daneben fällt eine Münze", ("geschehen",), "schema")
coin(b, t, X + 100, Y + 250, INK); b.snd("pop_klein.wav", t + 0.3, 0.25)

# ===================== K8 Der Preis des Puffers =====================
t = S(8, "Erinnere dich", "Experiment nachgespielt", "Rückkehr zum Eimer-Experiment: der Gang, der vordere Eimer wird rot", ("geschehen",), "schema")
X, Y = pan(8, 0, t)
gang(t, X, Y); eimer(t + 0.4, X - 400, Y - 30, 0.7, RED); eimer(t + 0.6, X + 350, Y - 30, 0.7)
t = S(8, "Wer den vorderen", "Figur bewegt sich", "Die Figur trägt den vorderen Eimer den ganzen Weg: HAKEN FRÜHER, ABER LÄNGER GETRAGEN", ("vergleich",), "schema")
walker(b, t, t + 3.0, X - 400, X + 600, Y + 150, 0.6); label(b, A(8, "hatte den Haken"), "Haken früher …", X - 300, Y - 330, 60, INK)
label(b, A(8, "trug ihn aber"), "… aber länger getragen", X + 300, Y - 330, 60, RED)
t = S(8, "Genauso ist es", "Metapher verwandelt sich", "Kamera fährt: der Eimer wird zum Puffer-Block", ("erklaerung",), "schema")
X, Y = pan(8, 1, t)
eimer(t, X - 600, Y - 150, 0.8); arrow(b, t + 0.4, X - 480, Y - 200, X - 280, Y - 200, RED, 7); b.s(t + 0.6, 0.3, rect(X - 260, Y - 280, 260, 150), RED, 8); b.txt(t + 0.8, 0.3, "Puffer", X - 130, Y - 185, 56, RED)
t = S(8, "Zwanzig Minuten zu", "Zahl in Handschrift", "Rechts: 20 MIN. = WARTEN, rot eingekreist", ("zahl",), "exakt", "antwort:preis", num="20 Minuten")
zahl2(t, X + 400, Y - 200, "20 Min.", 140); label(b, A(8, "zwanzig Minuten warten"), "= warten", X + 400, Y + 20, 70, RED)
t = S(8, "Und Warten ist", "Metapher verwandelt sich", "Unten eine Sanduhr, der Sand rinnt", ("gefuehl",), "schema")
sanduhr(t, X - 200, Y + 300, 0.8)
t = S(8, "Der Harvard-Professor", "Studien-Karteikarte", "Kamera fährt: Karteikarte 1985 · David Maister · Harvard · Psychologie des Wartens", ("zeit", "person"), "exakt", num="1985")
X, Y = pan(8, 2, t)
karteikarte(b, A(8, "neunzehnhundertfünfundachtzig") - 0.5, X - 300, Y - 100, "1985", "David Maister, Harvard", "Psychologie des Wartens")
t = S(8, "warum Warten", "Live-Strich", "Unter der Karteikarte: WARUM IST WARTEN SO ZÄH?", ("erklaerung",), "schema")
label(b, t, "Warum ist Warten so zäh?", X + 300, Y + 330, 60, INK)
t = S(8, "Leere Zeit", "Zwei Wege", "Kamera fährt: links LEERE ZEIT – lange Uhr-Schlange, rechts GEFÜLLTE ZEIT – kurz, mit Buch", ("vergleich",), "schema")
X, Y = pan(8, 3, t)
zwei_wege(b, t, X, Y, "leere Zeit", "gefüllte Zeit", 820, 80)
for i in range(4): clock(b, t + 0.4 + i * 0.15, X - 760 + i * 140, Y - 50, 60)
clock(b, t + 1.0, X + 450, Y - 50, 60); book(b, t + 1.2, X + 450, Y + 200, "Buch", INK)
label(b, t + 1.0, "fühlt sich länger an", X - 450, Y + 120, 54, RED)
t = S(8, "Und Unruhe macht", "Innerer Regler", "Unten links ein Regler UNRUHE schlägt aus, die Uhr-Schlange wird länger", ("gefuehl",), "schema")
dial(b, t, X - 450, Y + 420, None); dial_needle(b, X - 450, Y + 420, [(t + 0.2, 0.2), (t + 0.9, 0.9)], t + 0.2)
clock(b, t + 0.8, X - 200, Y - 50, 60)
t = S(8, "Genau die Mischung", "Pose wechselt", "Kamera fährt: die Hauptfigur sitzt im Auto, Uhr und Unruhe-Regler über ihr", ("gefuehl",), "schema")
X, Y = pan(8, 4, t)
auto(t, X - 200, Y + 300, 1.1); clock(b, t + 0.6, X - 200, Y - 250, 70); label(b, t + 0.8, "leer + unruhig", X + 400, Y - 250, 64, RED)
t = S(8, "Was kannst du", "Schlüsselwort erscheint", "Kamera fährt: WAS KANNST DU TUN? groß, darunter drei leere Kästchen 1 2 3", ("erklaerung",), "schema", "frage:tun")
X, Y = pan(8, 5, t)
schluesselwort(b, t, X, Y - 300, "Was kannst du tun?", 110, INK)
for i in range(3): checkbox(t + 0.5 + i * 0.15, X - 400 + i * 400, Y + 100, 120); b.txt(t + 0.6 + i * 0.15, 0.2, str(i + 1), X - 400 + i * 400, Y + 280, 70, GREY)
t = S(8, "Erstens", "Zahl in Handschrift", "Kästchen 1 wird abgehakt: GEFÜLLTE ZEIT", ("erklaerung",), "schema", "antwort:tun")
checkbox(t, X - 400, Y + 100, 120, t + 0.3); label(b, t + 0.5, "gefüllte Zeit", X - 400, Y + 380, 56, RED)
motion(8, "Nimm etwas mit", "flow", {"label": "TIPP 1", "nodes": [{"icon": "clock", "label": "Puffer"}, {"icon": "idea", "label": "etwas tun, das du willst"}, {"icon": "happy", "label": "geschenkte Zeit"}], "packet": "doc"}, 4.6,
       "Gedankenwolken-Ablauf: PUFFER → ETWAS TUN, DAS DU WILLST → GESCHENKTE ZEIT", ("erklaerung",), "schema")
t = S(8, "Ein Buch", "Live-Strich", "Kamera fährt: ein Buch, ein Handy mit Nachricht, eine Figur beim Spaziergang", ("geschehen",), "schema")
X, Y = pan(8, 6, t)
book(b, t, X - 600, Y, "Buch", INK); phone(b, A(8, "eine Nachricht"), X - 100, Y, 0.9, txt="Hey!", txt_col=RED)
walker(b, A(8, "ein Spaziergang"), A(8, "ein Spaziergang") + 2.0, X + 300, X + 750, Y + 300, 0.6, hero=True)
t = S(8, "Dann ist der Puffer", "Metapher verwandelt sich", "Darüber wird ein Geschenk gezeichnet: GESCHENKTE ZEIT", ("gefuehl",), "schema")
geschenk(t, X, Y - 300, 0.6); label(b, t + 0.6, "geschenkte Zeit", X + 450, Y - 330, 64, RED)
t = S(8, "Zweitens", "Zahl in Handschrift", "Kamera fährt: 2. PUFFER BEWUSST WÄHLEN", ("erklaerung",), "schema")
X, Y = pan(8, 7, t)
label(b, t, "2. Puffer bewusst wählen", X, Y - 380, 80, RED)
t = S(8, "Frag dich", "Blick in den Kopf", "Kopf mit Erinnerungsblase: LETZTES MAL: 25 MIN.? (Beispiel)", ("erklaerung",), "schema")
head_profile(b, t - 0.3, X - 600, Y + 150, 220, INK, 10, 0.6); bubble(b, t, X - 100, Y - 120, 600, 240, "letztes Mal?", 64)
t = S(8, "Nimm das", "Zeitstrahl Leben", "Rechts ein Planbalken WIE LETZTES MAL + kleiner roter Block PUFFER", ("erklaerung",), "schema")
zeitleiste(t, X + 350, Y + 120, 800, [(t, 0.8, "wie letztes Mal", INK), (t + 0.5, 0.2, "+", RED)])
t = S(8, "Nicht plus alles", "Mythos durchstreichen", "Darunter: PLUS ALLES, WAS SCHIEFGEHEN KÖNNTE wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 200, Y + 380, "plus alles, was schiefgehen könnte", 56, t + 1.2)
t = S(8, "Drittens", "Zahl in Handschrift", "Kamera fährt: 3. NACHSICHT, zwei Figuren mit Herz", ("erklaerung",), "schema")
X, Y = pan(8, 8, t)
label(b, t, "3. nachsichtig sein", X, Y - 380, 80, RED); fig(t + 0.3, X - 650, Y + 470, 0.7, face="happy"); heart(b, t + 0.6, X - 450, Y + 100, 2.0)
t = S(8, "Wer zu spät kommt", "Mythos durchstreichen", "RESPEKTLOS wird rot durchgestrichen, daneben: VERSCHÄTZT", ("erklaerung",), "schema")
streich(t, X - 100, Y - 150, "respektlos", 90, A(8, "sondern hat")); label(b, A(8, "verschätzt"), "verschätzt!", X + 400, Y - 150, 90, RED)
t = S(8, "Und manchmal ist er", "Live-Strich", "Darunter eine Eule, die verschlafen guckt", ("geschehen",), "schema")
vogel(t, X + 350, Y + 230, 0.9, eule=True)
t = S(8, "Und wenn du selbst", "Figur bewegt sich", "Kamera fährt: die Hauptfigur rennt gehetzt zu einer Tür", ("geschehen",), "schema")
X, Y = pan(8, 9, t)
door(b, t, X + 650, Y + 470); walker(b, t, t + 2.2, X - 900, X + 400, Y + 470, 0.8, hero=True)
t = S(8, "Dann probier den", "Mythos durchstreichen", "Oben: DIE PERFEKTE FAHRT wird rot durchgestrichen, darunter PUFFER EINPLANEN", ("erklaerung",), "schema")
streich(t + 0.5, X - 100, Y - 300, "die perfekte Fahrt", 90, A(8, "perfekte Fahrt") + 0.4); label(b, A(8, "perfekte Fahrt") + 0.8, "Puffer einplanen", X - 100, Y - 140, 70, RED)

# ===================== K9 Schluss =====================
t = S(9, "Erinnerst du dich", "Hauptfigur (blaue Locke, oranger Schal)", "Rückkehr zum Hook: Auto vor dem Gebäude, die Hauptfigur am Steuer", ("geschehen",), "schema")
X, Y = pan(9, 0, t)
auto(t, X - 300, Y + 330, 1.1); haus(t + 0.3, X + 520, Y + 380, 420, 460, True)
t = S(9, "Zwanzig vor drei", "Tagesuhr", "Über dem Auto eine Uhr: 14:40", ("zeit",), "exakt", num="14:40 Uhr")
uhr(t, X - 300, Y - 220, 120, 2.667, None, None); label(b, t + 0.4, "14:40", X - 50, Y - 300, 70, RED)
t = S(9, "Mit dir ist", "Zahl in Handschrift", "Großer roter Haken über dem Gebäude: ALLES IN ORDNUNG", ("gefuehl",), "schema", "antwort:mir")
check(b, t, X + 520, Y - 300, 2.0, RED); treffer(t + 0.2, 0.45); label(b, t + 0.3, "alles in Ordnung", X + 520, Y - 120, 64, RED)
t = S(9, "Vielleicht hast du", "Board-Panorama", "Kamera fährt: die sieben Gründe erscheinen als Icons nacheinander", ("erklaerung",), "schema")
X, Y = pan(9, 1, t)
for i, (ph, s_) in enumerate((("Vielleicht hast", "Kultur"), ("Vielleicht willst", "abhaken + Kopf frei"), ("gewissenhaft", "gewissenhaft"), ("rücksichtsvoll", "Rücksicht"), ("besorgt", "Sorge"), ("Lerche", "Lerche"))):
    tt = A(9, ph); label(b, tt, s_, X - 650 + (i % 3) * 650, Y - 250 + (i // 3) * 300, 64, INK); check(b, tt + 0.3, X - 650 + (i % 3) * 650, Y - 120 + (i // 3) * 300, 0.6, RED)
S(9, "Vielleicht willst", "Live-Strich", "Zweites Feld: ABHAKEN + KOPF FREI", ("erklaerung",), "schema")
S(9, "Vielleicht bist", "Live-Strich", "Weitere Felder: GEWISSENHAFT, RÜCKSICHT, SORGE, LERCHE", ("erklaerung",), "schema")
t = S(9, "Meistens ist es", "Live-Strich", "Unten rot: MEISTENS EINE MISCHUNG", ("erklaerung",), "schema")
label(b, t, "meistens eine Mischung", X, Y + 420, 70, RED)
t = S(9, "Jetzt bist du", "Mitmach-Test", "Kamera fährt: ein großes Kommentarfeld wird gezeichnet, darin die Frage", ("geschehen",), "schema")
X, Y = pan(9, 2, t)
comment_box(b, t, X, Y - 80)
label(b, A(9, "Wie viele der"), "Wie viele der 7 Gründe passen?", X, Y - 120, 48, INK)
label(b, A(9, "Und wie früh"), "Wie früh bist du da?", X, Y - 50, 48, RED)
S(9, "Und wie früh", "Mitmach-Test", "Im Kommentarfeld: WIE FRÜH BIST DU DA? – 5 MIN. ODER 30 MIN.?", ("zahl",), "exakt", num="5 Minuten, 30 Minuten")
label(b, A(9, "fünf Minuten"), "5 Min.?", X - 200, Y + 220, 60, INK); label(b, A(9, "halbe Stunde"), "30 Min.?", X + 450, Y + 220, 60, INK)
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
v.go(t, v.P(9, 2)[0], v.P(9, 2)[1], 0.32, d=2.5, sound=False); b.snd("klang.wav", t + 2.0, 0.15)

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
