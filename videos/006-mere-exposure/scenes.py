"""Denkmuster 006 – Mere-Exposure: Warum wir mögen, was wir kennen.
Szenen mit engine/kit.py + engine/bausteine.py (ein Satz = ein Bild, Wortzeiten aus vo/k*.json).
Jede Einstellung wird mit S(...) gesetzt – daraus entsteht bilddrehbuch.json (python3 scenes.py --drehbuch).
Sounds: assets/sfx + Laurins Goldsmith-Sounds sub_drop/slap/paper als gs_*.wav (DM_SFX=/home/claude/dm_sfx, siehe INFO.md)."""
import os, sys, math, json
import cairo
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE_, "..", "..", "engine"))
from kit import *
from bausteine import *

TITLES = [None, "Die Kunstwörter", "Gefallen ohne Erinnern", "Der Spiegel-Test", "Das Gesicht im Hörsaal",
          "Warum Vertrautes guttut", "Gefühlte Wahrheit", "Wann es kippt", "Was du damit machst", None]
v = Video(__file__, titles=TITLES, music_plan=[1, 2, 3, 4, 2, 3, 1, 4, 2, 5], hook_music_from=8.0)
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
    b.txt(t, 0.5, f"Station {n}", X, Y - 340, 110, RED)
    pts = [(X - 720 + i * 240, Y + 40 + 50 * math.sin(i * 1.3)) for i in range(7)]
    b.s(t + 0.1, 0.5, poly(*pts, n=6), GREY, 5)
    for i, (x, y) in enumerate(pts):
        b.s(t + 0.2 + i * 0.05, 0.12, circle(x, y, 42, n=20), RED if i == n - 1 else INK, 7)
        if i < n: label(b, t + 0.4 + i * 0.05, STAT[i], x, y + 120, 40, RED if i == n - 1 else GREY)
        if i < n - 1: check(b, t + 0.35, x, y, 0.55, INK)
    x, y = pts[n - 1]; check(b, t + 0.8, x, y, 0.75, RED); b.snd("pop_klein.wav", t + 0.85, 0.3)
    x0 = pts[n - 2][0] if n > 1 else X - 900
STAT[:] = ["gesehen", "unbewusst", "Spiegel", "Nähe", "leicht", "wahr", "kippt"]

# ---------- Zeichnungen dieses Videos ----------
def tisch(t, x, y, w=700):
    """Schreibtisch mit Laptop (Tischkante bei y)."""
    b.many(t, 0.5, [line(x - w / 2, y, x + w / 2, y, n=10), line(x - w / 2 + 40, y, x - w / 2 + 40, y + 260, n=4), line(x + w / 2 - 40, y, x + w / 2 - 40, y + 260, n=4)], INK, 8)
    b.many(t + 0.4, 0.4, [poly((x - 150, y - 10), (x + 70, y - 10), (x + 40, y - 170), (x - 180, y - 170), closed=True), line(x - 190, y - 4, x + 110, y - 4, n=6)], INK, 7)

def handy(t, x, y, s=1.0, txt=None, col=INK):
    b.many(t, 0.35, [rect(x - 55 * s, y - 100 * s, 110 * s, 200 * s), line(x - 15 * s, y + 80 * s, x + 15 * s, y + 80 * s, n=3)], col, 7)
    if txt: label(b, t + 0.3, txt, x, y - 10 * s, int(34 * s), RED)

def kerze(t, x, y, s=1.0):
    b.many(t, 0.5, [rect(x - 45 * s, y - 180 * s, 90 * s, 180 * s), line(x, y - 180 * s, x, y - 215 * s, n=3)], INK, 8)
    b.s(t + 0.5, 0.3, poly((x, y - 290 * s), (x + 25 * s, y - 235 * s), (x, y - 212 * s), (x - 25 * s, y - 235 * s), closed=True, n=4), RED, 7)

def eimer(t, x, y, s=1.0, col=INK):
    b.many(t, 0.4, [poly((x - 70 * s, y - 140 * s), (x + 70 * s, y - 140 * s), (x + 50 * s, y), (x - 50 * s, y), closed=True), arc(x, y - 140 * s, 70 * s, math.pi, 2 * math.pi, ry=60 * s)], col, 8)

def kalender(t, x, y, w=420, h=360, rot_tag=None):
    b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), INK, 7); b.s(t + 0.3, 0.2, line(x - w / 2, y - h / 2 + 70, x + w / 2, y - h / 2 + 70, n=8), INK, 7)
    for i in range(4): b.s(t + 0.4 + i * 0.03, 0.1, line(x - w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, x + w / 2, y - h / 2 + 70 + (i + 1) * (h - 70) / 5, n=6), GREY, 4)
    for i in range(6): b.s(t + 0.5 + i * 0.03, 0.1, line(x - w / 2 + (i + 1) * w / 7, y - h / 2 + 70, x - w / 2 + (i + 1) * w / 7, y + h / 2, n=6), GREY, 4)
    if rot_tag: b.s(rot_tag, 0.35, circle(x + w * 0.29, y + h * 0.3, 45, n=30), RED, 8)

def glas(t, x, y, fill=0.2, s=1.0, txt=None):
    b.many(t, 0.4, [poly((x - 70 * s, y - 220 * s), (x - 55 * s, y), (x + 55 * s, y), (x + 70 * s, y - 220 * s))], INK, 8)
    yy = y - 220 * s * fill
    b.s(t + 0.4, 0.25, line(x - 55 * s - 15 * s * fill, yy, x + 55 * s + 15 * s * fill, yy, n=6), RED, 7)
    for i in range(int(fill * 8)): b.s(t + 0.5 + i * 0.03, 0.06, line(x - 50 * s, y - 15 * s - i * 26 * s, x + 50 * s, y - 15 * s - i * 26 * s, n=4), RED, 4)
    if txt: label(b, t + 0.6, txt, x, y + 70 * s, int(50 * s), INK)

def stapel(t, x, y, n=8, w=260):
    for i in range(n): b.s(t + i * 0.06, 0.1, rect(x - w / 2 + (i % 2) * 12, y - i * 28, w, 24), INK, 5)

def kurve(t, X, Y, w, h, pts, col, dur=1.2):
    """Linie im Diagramm, pts = Werte 0..1 gleichmäßig über die Breite."""
    P = [(X + w * i / (len(pts) - 1), Y - h * p) for i, p in enumerate(pts)]
    b.s(t, dur, poly(*P, n=10), col, 9)

def achsen(t, X, Y, w, h, xl="", yl=""):
    b.many(t, 0.5, [line(X, Y, X + w, Y, n=10), line(X, Y, X, Y - h, n=8)], INK, 7)
    if xl: label(b, t + 0.4, xl, X + w / 2, Y + 70, 48, GREY)
    if yl: label(b, t + 0.4, yl, X - 20, Y - h - 50, 48, GREY)


def radio(t, x, y, s=1.0):
    """Kofferradio mit Lautsprecher, Antenne und Senderskala."""
    b.many(t, 0.6, [rect(x - 200 * s, y - 120 * s, 400 * s, 240 * s), line(x + 120 * s, y - 120 * s, x + 220 * s, y - 300 * s, n=5),
                    line(x - 120 * s, y - 120 * s, x - 80 * s, y - 170 * s, n=3), line(x + 120 * s, y - 120 * s, x + 80 * s, y - 170 * s, n=3)], INK, 8)
    b.s(t + 0.5, 0.35, circle(x - 80 * s, y + 20 * s, 75 * s), INK, 7); b.s(t + 0.7, 0.2, circle(x - 80 * s, y + 20 * s, 25 * s, n=16), INK, 6)
    b.many(t + 0.8, 0.3, [rect(x + 40 * s, y - 60 * s, 130 * s, 50 * s), line(x + 60 * s, y + 60 * s, x + 150 * s, y + 60 * s, n=4)], INK, 6)

def klang(t, x, y, n=3, col=INK, step=0.25):
    """Musiknoten fliegen aus dem Lautsprecher (eine nach der anderen)."""
    for i in range(n): notes(b, t + i * step, x + i * 90, y - (i % 2) * 70, 1, col)

def kopf(t, x, y, s=1.0, flip=False, face="happy", col=INK, hero=True, dur=0.8):
    """Großes Gesicht der Hauptfigur (Spiegel-Test): Spirallocke oben rechts – bei flip=True oben links (seitenverkehrt)."""
    R = 150 * s; f = -1 if flip else 1
    parts = [circle(x, y, R), circle(x - 50 * s, y - 25 * s, 9 * s, n=10), circle(x + 50 * s, y - 25 * s, 9 * s, n=10)]
    if face == "happy": parts.append(arc(x, y + 30 * s, 60 * s, 0.3, 2.84, n=16))
    elif face == "small": parts.append(arc(x, y + 55 * s, 45 * s, 0.9, 2.24, n=10))
    elif face == "worried": parts.append(poly((x - 50 * s, y + 70 * s), (x - 15 * s, y + 55 * s), (x + 15 * s, y + 72 * s), (x + 50 * s, y + 58 * s), n=3))
    else: parts.append(line(x - 45 * s, y + 65 * s, x + 45 * s, y + 65 * s, n=4))
    parts.append(arc(x + f * 70 * s, y - 70 * s, 25 * s, 0, 6.28, n=10))   # Schönheitsfleck/Muttermal auf einer Seite
    b.many(t, dur * 0.8, parts, col, 8)
    if hero:
        b.s(t + dur * 0.8, dur * 0.2, spiral(x + f * 75 * s, y - R - 30 * s, 40 * s, turns=1.6), BLUE, 7)
        b.s(t + dur, 0.2, poly((x - 80 * s, y + R + 10 * s), (x + 80 * s, y + R + 10 * s), (x + f * 100 * s, y + R + 80 * s), n=6), ORANGE, 12)
    return t + dur + 0.2

def rahmen(t, x, y, w, h, oval=False, col=INK):
    if oval: b.s(t, 0.4, circle(x, y, w / 2, ry=h / 2, n=50), col, 9)
    else: b.s(t, 0.4, rect(x - w / 2, y - h / 2, w, h), col, 8)

def achteck(t, x, y, r=70, seed=1, col=INK, dur=0.3):
    import random as _r2; rr = _r2.Random(seed)
    pts = [(x + r * rr.uniform(0.65, 1.15) * math.cos(i * math.pi / 4 + 0.3), y + r * rr.uniform(0.65, 1.15) * math.sin(i * math.pi / 4 + 0.3)) for i in range(8)]
    b.s(t, dur, poly(*pts, closed=True, n=3), col, 7)

def wortkarte(t, x, y, wort, w=420, col=INK):
    b.s(t, 0.3, rect(x - w / 2, y - 80, w, 160), col, 7); b.txt(t + 0.25, 0.4, wort, x, y + 30, 80, col)

def zeichen(t, x, y, s=1.0, seed=1):
    """Erfundenes, chinesisch anmutendes Schriftzeichen aus Strichen (kein echtes Zeichen)."""
    import random as _r3; rr = _r3.Random(seed); st = []
    st.append(line(x - 20 * s, y - 100 * s, x + 10 * s, y - 75 * s, n=3))
    st.append(poly((x - 70 * s, y + 20 * s), (x - 30 * s, y + 60 * s), (x - 60 * s, y + 95 * s), n=3))
    st.append(poly((x + 30 * s, y + 10 * s), (x + 80 * s, y + 90 * s), (x + 50 * s, y + 85 * s), n=3))
    for i in range(4):
        if i % 2 == 0: yy = y - 70 * s + rr.uniform(0, 140) * s; st.append(line(x - rr.uniform(40, 80) * s, yy, x + rr.uniform(40, 80) * s, yy + rr.uniform(-10, 10), n=4))
        else: xx = x - 50 * s + rr.uniform(0, 100) * s; st.append(line(xx, y - rr.uniform(40, 90) * s, xx + rr.uniform(-15, 15), y + rr.uniform(40, 90) * s, n=4))
    b.many(t, 0.5, st, INK, 10)

def foto(t, x, y, s=1.0, flip=False, face="neutral", hero=True, col=INK):
    b.s(t, 0.3, rect(x - 150 * s, y - 190 * s, 300 * s, 380 * s), col, 7)
    kopf(t + 0.25, x, y, 0.75 * s, flip=flip, face=face, hero=hero, dur=0.6)

def mann(t, x, y, s=1.0, seed=0):
    """Passfoto eines fremden Mannes (Zajonc 1968), nur Kopf + Schultern, schwarz."""
    b.s(t, 0.25, rect(x - 110 * s, y - 140 * s, 220 * s, 280 * s), INK, 6)
    b.many(t + 0.2, 0.4, [circle(x, y - 25 * s, 55 * s), arc(x, y + 140 * s, 90 * s, math.pi + 0.3, 2 * math.pi - 0.3, ry=70 * s),
                          circle(x - 20 * s, y - 30 * s, 5 * s, n=8), circle(x + 20 * s, y - 30 * s, 5 * s, n=8),
                          line(x - 15 * s, y + (0 if seed % 2 else 5) * s, x + 15 * s, y + 5 * s, n=3)], INK, 6)

def hoersaal(t, X, Y, rows=4, w=1300, n_fig=7):
    """Ansteigende Sitzreihen von vorn, in jeder Reihe kleine Figuren."""
    dy = 130; y0 = Y + 120 - (rows - 1) * dy / 2; dx = w / n_fig * 0.9
    for r in range(rows):
        yy = y0 + r * dy + 34
        b.s(t + r * 0.12, 0.25, line(X - n_fig * dx / 2 - 30, yy, X + n_fig * dx / 2 + 30, yy, n=14), INK, 6)
    figuren(t + 0.4, X, Y + 120, rows * n_fig, cols=n_fig, dx=dx, dy=dy)

def flur(t, X, Y, n=5, dx=300):
    """Flur mit n Wohnungstüren, nummeriert."""
    b.s(t, 0.4, line(X - (n * dx) / 2 - 60, Y, X + (n * dx) / 2 + 60, Y, n=14), INK, 8)
    for i in range(n):
        x = X - (n - 1) * dx / 2 + i * dx
        b.many(t + 0.2 + i * 0.1, 0.25, [poly((x - 70, Y), (x - 70, Y - 260), (x + 70, Y - 260), (x + 70, Y)), circle(x + 45, Y - 130, 7, n=10)], INK, 7)
        b.txt(t + 0.4 + i * 0.1, 0.2, str(i + 1), x, Y - 290, 50, GREY)

def paprika(t, x, y, s=1.0, col=RED):
    b.many(t, 0.5, [bez((x, y - 80 * s), (x - 120 * s, y - 90 * s), (x - 110 * s, y + 90 * s), (x - 20 * s, y + 80 * s)),
                    bez((x - 20 * s, y + 80 * s), (x, y + 60 * s), (x + 10 * s, y + 90 * s), (x + 30 * s, y + 80 * s)),
                    bez((x + 30 * s, y + 80 * s), (x + 120 * s, y + 90 * s), (x + 120 * s, y - 90 * s), (x, y - 80 * s))], col, 8)
    b.s(t + 0.5, 0.2, poly((x, y - 80 * s), (x + 5 * s, y - 120 * s), (x + 35 * s, y - 135 * s), n=4), INK, 8)

def rock(t, x, y, s=1.0):
    """Kurzer Faltenrock (Kilt) mit Karomuster."""
    b.many(t, 0.5, [line(x - 110 * s, y - 100 * s, x + 110 * s, y - 100 * s, n=6), line(x - 110 * s, y - 100 * s, x - 150 * s, y + 100 * s, n=6),
                    line(x + 110 * s, y - 100 * s, x + 150 * s, y + 100 * s, n=6), line(x - 150 * s, y + 100 * s, x + 150 * s, y + 100 * s, n=6)], INK, 8)
    b.many(t + 0.4, 0.4, [line(x - 120 * s + i * 60 * s, y - 100 * s, x - 140 * s + i * 70 * s, y + 100 * s, n=4) for i in range(5)] +
           [line(x - 130 * s, y - 30 * s, x + 130 * s, y - 30 * s, n=6), line(x - 140 * s, y + 40 * s, x + 140 * s, y + 40 * s, n=6)], RED, 4)

def schild(t, x, y, s=1.0, halb=False, col=INK):
    pts = [(x - 110 * s, y - 130 * s), (x + 110 * s, y - 130 * s), (x + 100 * s, y + 20 * s), (x, y + 140 * s), (x - 100 * s, y + 20 * s)]
    b.s(t, 0.5, poly(*pts, closed=True, n=5), col, 9)
    if halb: b.s(t + 0.5, 0.3, poly((x - 20, y - 130 * s), (x + 20, y - 40 * s), (x - 15, y + 30 * s), (x + 10, y + 140 * s), n=3), RED, 8)

def busch(t, x, y, s=1.0, augen=True):
    b.many(t, 0.5, [arc(x - 90 * s, y, 90 * s, math.pi, 2 * math.pi), arc(x + 60 * s, y - 20 * s, 110 * s, math.pi, 2 * math.pi), arc(x + 200 * s, y, 80 * s, math.pi, 2 * math.pi),
                    line(x - 180 * s, y, x + 280 * s, y, n=10)], INK, 8)
    if augen:
        b.many(t + 0.6, 0.3, [circle(x + 30 * s, y - 60 * s, 12 * s, n=10), circle(x + 80 * s, y - 60 * s, 12 * s, n=10)], RED, 6)

def baum(t, x, y, s=1.0):
    b.many(t, 0.5, [line(x, y, x, y - 200 * s, n=6), circle(x, y - 290 * s, 110 * s, n=36)], INK, 8)

def wurm(t, x, y, s=1.0):
    """Ohrwurm: kleiner Wurm mit Kopfhörer-Bügel, Noten."""
    b.s(t, 0.6, poly(*[(x - 180 * s + i * 30 * s, y + 25 * s * math.sin(i * 1.1)) for i in range(13)], n=4), INK, 22)
    b.s(t + 0.5, 0.2, circle(x + 200 * s, y - 10 * s, 35 * s, n=20), INK, 8); b.s(t + 0.65, 0.1, circle(x + 212 * s, y - 20 * s, 5 * s, n=8), INK, 6)
    notes(b, t + 0.7, x + 270 * s, y - 80 * s, 2, INK)

def plakat(t, x, y, w=360, h=220, txt="Werbung"):
    b.many(t, 0.4, [rect(x - w / 2, y - h / 2, w, h), line(x - w * 0.3, y + h / 2, x - w * 0.3, y + h / 2 + 120, n=4), line(x + w * 0.3, y + h / 2, x + w * 0.3, y + h / 2 + 120, n=4)], INK, 7)
    b.txt(t + 0.3, 0.3, txt, x, y + 20, 64, INK)

def lupe(t, x, y, s=1.0, col=RED):
    b.many(t, 0.4, [circle(x, y, 70 * s, n=30), line(x + 50 * s, y + 50 * s, x + 130 * s, y + 130 * s, n=4)], col, 10)

def tuete(t, x, y, s=1.0):
    b.many(t, 0.5, [poly((x - 90 * s, y - 100 * s), (x + 90 * s, y - 100 * s), (x + 110 * s, y + 110 * s), (x - 110 * s, y + 110 * s), closed=True),
                    arc(x, y - 100 * s, 45 * s, math.pi, 2 * math.pi, ry=55 * s)], INK, 8)

def wochen(t, X, Y, marks, w=900):
    """Zeitstrahl mit Sitzungen (Kreise) – Studie im Zeitraffer."""
    b.s(t, 0.4, line(X - w / 2, Y, X + w / 2, Y, n=12), INK, 6)
    for i, (tm, txt) in enumerate(marks):
        x = X - w / 2 + 80 + i * (w - 160) / max(1, len(marks) - 1)
        b.s(tm, 0.25, circle(x, Y, 34, n=20), RED, 7); b.txt(tm + 0.2, 0.3, txt, x, Y + 100, 48, INK)

# ===================== K0 Hook =====================
X, Y = v.P(0, 0)
t = S(0, "Ein neues Lied", "Live-Strich", "Ein Kofferradio wird gezeichnet, Noten fliegen heraus; daneben sitzt die Hauptfigur und hört zu", ("geschehen",), "exakt")
radio(t, X - 250, Y + 80, 1.1); klang(t + 0.8, X - 120, Y - 260, 3)
fig(t + 0.4, X + 450, Y + 470, 1.0, hero=True, face="neutral", pose="sit")
t = S(0, "Beim ersten Mal", "Pose wechselt", "Über der Hauptfigur: 1. MAL: NA JA, Gesicht neutral, Schultern gehen hoch", ("geschehen", "gefuehl"), "exakt", "frage:lied")
label(b, t, "1. Mal:", X + 350, Y - 300, 64, INK); label(b, t + 0.4, "na ja …", X + 600, Y - 300, 64, GREY)
t = S(0, "Beim dritten Mal", "Pose wechselt", "3. MAL: Die Hauptfigur summt mit, lächelt, eigene Noten steigen aus ihrem Kopf", ("geschehen", "gefuehl"), "exakt")
X, Y = pan(0, 1, t)
fig(t, X - 450, Y + 470, 1.0, hero=True, face="happy"); label(b, t + 0.2, "3. Mal: summt mit", X - 450, Y - 250, 64, INK)
klang(t + 0.6, X - 380, Y - 30, 2, INK)
t = S(0, "Und eine Woche", "Innerer Regler", "Ein Lautstärke-Regler wird aufgedreht: LAUTER! – nach 1 Woche", ("zeit", "gefuehl"), "exakt", num="1 Woche")
dimmer(b, t, X + 400, Y + 50); dimmer_knob(b, X + 400, Y + 50, t + 0.4, t + 1.8, 0.2, 0.95, t + 0.3)
label(b, t + 0.3, "1 Woche später", X + 400, Y - 300, 60, GREY); label(b, t + 1.4, "lauter!", X + 400, Y + 330, 80, RED)
t = S(0, "Hat sich das Lied", "Schlüsselwort erscheint", "Groß in Handschrift: HAT SICH DAS LIED VERÄNDERT?", ("erklaerung",), "schema", "frage:kopf")
X, Y = pan(0, 2, t)
schluesselwort(b, t, X, Y - 250, "Hat sich das Lied verändert?", 100, INK)
radio(t + 0.6, X - 450, Y + 220, 0.8)
t = S(0, "Nein.", "Mythos durchstreichen", "Das Wort VERÄNDERT wird rot durchgestrichen, daneben NEIN", ("erklaerung",), "schema")
b.s(t, 0.3, line(X + 120, Y - 275, X + 500, Y - 290, n=10), RED, 11); b.snd("gs_paper.wav", t, 0.35)
label(b, t + 0.3, "Nein.", X + 350, Y + 200, 110, RED)
t = S(0, "Verändert hat sich", "Blick in den Kopf", "Kamera zoomt in einen gezeichneten Kopf, darin eine Gedankenblase mit Noten und einem Herz", ("gefuehl",), "schema")
X, Y = pan(0, 3, t)
head_profile(b, t - 0.3, X - 550, Y + 120, 300, INK, 10, 0.6); bubble(b, t, X + 200, Y - 120, 900, 520, None)
klang(t + 0.4, X - 50, Y - 120, 3, INK); heart(b, t + 1.2, X + 330, Y - 140, 3.5)
t = S(0, "Psychologen nennen", "Schlüsselwort erscheint", "Kamera fährt weiter: MERE-EXPOSURE-EFFEKT wird groß geschrieben und rot unterstrichen", ("erklaerung",), "exakt")
X, Y = pan(0, 4, t)
schluesselwort(b, t, X, Y - 230, "Mere-Exposure-Effekt", 140, INK)
t = S(0, "auf Deutsch etwa", "Live-Strich", "Darunter: EFFEKT DER BLOSSEN DARBIETUNG", ("erklaerung",), "schema")
label(b, t, "= Effekt der bloßen Darbietung", X, Y - 50, 70, GREY)
motion(0, "Wir mögen Dinge", "flow", {"label": "MERE-EXPOSURE-EFFEKT", "nodes": [{"icon": "eye", "label": "oft gesehen"}, {"icon": "brain", "label": "vertraut"}, {"icon": "heart", "label": "mag ich"}], "packet": "doc"}, 4.6,
       "Gedankenwolken-Ablauf: OFT GESEHEN → VERTRAUT → MAG ICH, ein Zettel wandert durch die Wolken", ("erklaerung",), "schema")
t = S(0, "Klingt harmlos", "Pose wechselt", "Die Hauptfigur zuckt mit den Schultern: HARMLOS?", ("gefuehl",), "schema")
fig(t, X - 500, Y + 470, 0.9, hero=True, face="neutral", pose="arms_up"); label(b, t + 0.2, "harmlos?", X - 200, Y + 200, 80, INK)
t = S(0, "Aber derselbe Effekt", "Ursache-Wirkungs-Kette", "Von VERTRAUT führen drei Pfeile zu drei Bildern: zwei Menschen, ein Spiegelgesicht, eine Zeitung mit WAHR?", ("erklaerung",), "schema")
X, Y = pan(0, 5, t)
label(b, t, "vertraut", X, Y - 330, 90, RED)
for i, (ph, dx) in enumerate((("sympathisch", -620), ("eigenes", 0), ("wahr", 620))):
    tt = A(0, ph); arrow(b, tt - 0.4, X, Y - 270, X + dx * 0.8, Y - 120, INK, 6)
tt = A(0, "sympathisch"); fig(tt, X - 700, Y + 380, 0.7); fig(tt + 0.2, X - 520, Y + 380, 0.7, face="happy"); heart(b, tt + 0.6, X - 610, Y + 60, 2.5)
tt = A(0, "eigenes"); rahmen(tt, X, Y + 170, 300, 380, oval=True); kopf(tt + 0.3, X, Y + 170, 0.75, face="happy", dur=0.6)
tt = A(0, "wahr"); b.many(tt, 0.4, [rect(X + 480, Y + 20, 300, 320)] + [line(X + 510, Y + 90 + i * 45, X + 750, Y + 90 + i * 45, n=5) for i in range(5)], INK, 6)
label(b, tt + 0.4, "wahr?", X + 630, Y + 420, 70, RED)
S(0, "wie du dein", "Live-Strich", "Mitte: ein ovaler Spiegel mit dem Gesicht der Hauptfigur", ("geschehen",), "schema")
S(0, "was du für", "Live-Strich", "Rechts: ein Zeitungsblatt, darunter rot WAHR?", ("geschehen",), "schema")
t = S(0, "In diesem Video", "Mitmach-Test", "Ein Weg mit sieben leeren Stationen wird gezogen, Überschrift 7 STATIONEN", ("zahl",), "exakt", "frage:stationen", num="7 Stationen")
X, Y = pan(0, 6, t)
b.txt(t, 0.5, "7 Stationen", X, Y - 340, 130, RED)
pts = [(X - 720 + i * 240, Y + 40 + 50 * math.sin(i * 1.3)) for i in range(7)]
b.s(t + 0.3, 0.6, poly(*pts, n=6), GREY, 5)
for i, (x, y) in enumerate(pts): b.s(t + 0.5 + i * 0.08, 0.12, circle(x, y, 42, n=20), INK, 7)
t = S(0, "Zähl mit", "Figur bewegt sich", "Die Hauptfigur läuft klein an den Start des Weges: ZÄHL MIT!", ("geschehen",), "schema")
walker(b, t, t + 1.4, X - 1000, X - 820, Y - 20, 0.45, hero=True); label(b, t + 0.3, "Zähl mit!", X, Y + 300, 90, INK)
t = S(0, "Und mittendrin", "Schlüsselwort erscheint", "Mitten auf dem Weg eine abgedeckte Karte: TEST MIT DEINEM GESICHT ???", ("geschehen",), "schema", "frage:test")
deckkarte(t + 0.3, X + 200, Y + 420, "Gesichts-Test: ???", 640, 150)

# ===================== K1 Die Kunstwörter =====================
t = S(1, "Neunzehnhundertachtundsechzig", "Studien-Karteikarte", "Karteikarte 1968 · Robert Zajonc · Univ. of Michigan · 72 Studierende, Ortsmarke Michigan", ("zeit", "ort", "person"), "exakt", num="1968")
X, Y = pan(1, 0, t)
pin(b, t - 0.2, X - 600, Y - 300, "Michigan, USA", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "1968", "Robert Zajonc, Michigan", "72 Studierende")
t = S(1, "zweiundsiebzig", "Zahl in Handschrift", "Rechts wird 72 geschrieben und rot eingekreist", ("zahl",), "exakt", num="72")
zahl2(t, X + 450, Y - 60, "72", 200); label(b, t + 0.6, "Studierende", X + 450, Y + 200, 60, INK)
t = S(1, "Afworbu", "Live-Strich", "Kamera fährt: eine Wortkarte AFWORBU wird gezeichnet", ("geschehen",), "exakt")
X, Y = pan(1, 1, t)
wortkarte(t, X - 380, Y - 200, "AFWORBU")
t = S(1, "Zabulon", "Live-Strich", "Rechts entsteht eine zweite Wortkarte ZABULON", ("geschehen",), "exakt")
wortkarte(t, X + 380, Y - 200, "ZABULON")
t = S(1, "Er sagt ihnen", "Experiment nachgespielt", "Ein Versuchsleiter zeigt auf die Karten, Sprechblase: TÜRKISCH!", ("geschehen",), "exakt")
fig(t, X, Y + 470, 0.9, face="happy"); bubble(b, t + 0.4, X + 300, Y + 80, 360, 160, "türkisch!", 56)
t = S(1, "In Wahrheit kennen", "Mythos durchstreichen", "TÜRKISCH wird rot durchgestrichen, darunter MEIST FANTASIEWÖRTER", ("erklaerung",), "schema")
b.s(t + 0.3, 0.3, line(X + 180, Y + 90, X + 420, Y + 70, n=8), RED, 10); b.snd("gs_paper.wav", t + 0.3, 0.3)
label(b, A(1, "die meisten"), "meist Fantasiewörter", X - 450, Y + 250, 66, RED)
t = S(1, "Manche Wörter tauchen", "Handgezeichnetes Diagramm", "Kamera fährt: eine Achse WIE OFT GEZEIGT, die Marken 1 und 2 erscheinen", ("zahl",), "exakt", num="1x")
X, Y = pan(1, 2, t)
b.s(t, 0.5, line(X - 800, Y + 200, X + 800, Y + 200, n=14), INK, 7); label(b, t + 0.3, "wie oft gezeigt", X, Y + 330, 54, GREY)
for i, (ph, n_) in enumerate((("nur einmal", "1"), ("Andere zweimal", "2"), ("fünfmal", "5"), ("zehnmal", "10"))):
    tt = A(1, ph); xx = X - 400 + i * 260
    b.txt(tt, 0.2, n_ + "x", xx, Y + 270, 60, INK)
    for j in range(min(int(n_), 10)): b.s(tt + 0.05 * j, 0.05, rect(xx - 60, Y + 170 - j * 30, 120, 22), INK, 4)
t = S(1, "Und manche ganze", "Zahl in Handschrift", "Ganz rechts: 25x, rot eingekreist", ("zahl",), "exakt", num="25x")
zahl2(t, X + 650, Y - 100, "25x", 160)
t = S(1, "Ein paar Wörter", "Live-Strich", "Ganz links: 0x, eine leere Karte, die nie gezeigt wird", ("zahl",), "exakt", num="0x")
b.txt(t, 0.2, "0x", X - 660, Y + 270, 60, INK); b.s(t + 0.2, 0.3, rect(X - 720, Y + 80, 120, 80), GREY, 5)
t = S(1, "Danach sollen sie", "Innerer Regler", "Regler SCHLECHT · GUT, die Nadel schwankt: Was bedeutet das Wort?", ("gefuehl",), "schema", "frage:muster")
X, Y = pan(1, 3, t)
dial(b, t, X - 400, Y, "schlecht  ·  gut"); dial_needle(b, X - 400, Y, [(t + 0.2, 0.3), (t + 1.2, 0.7), (t + 2.2, 0.45)], t + 0.2)
wortkarte(t + 0.3, X + 420, Y - 250, "AFWORBU = ?", 520)
t = S(1, "Niemand kann das", "Pose wechselt", "Die Hauptfigur zuckt ratlos mit den Schultern, Fragezeichen", ("gefuehl",), "schema")
fig(t, X + 420, Y + 470, 0.9, hero=True, face="worried", pose="arms_up"); b.txt(t + 0.3, 0.3, "?", X + 600, Y + 80, 140, RED)
t = S(1, "Trotzdem zeigt sich", "Handgezeichnetes Diagramm", "Kamera fährt: Achsen WIE OFT GESEHEN / BEDEUTUNG GUT, eine Linie steigt an", ("vergleich",), "schema", "antwort:muster")
X, Y = pan(1, 4, t)
achsen(t, X - 650, Y + 300, 1100, 620, "wie oft gesehen", "klingt gut")
kurve(A(1, "Je öfter"), X - 650, Y + 300, 1100, 620, [0.15, 0.25, 0.32, 0.45, 0.6, 0.75], RED, 1.6)
t = S(1, "Je öfter ein", "Live-Strich", "Neben der Linie: JE ÖFTER, DESTO POSITIVER in Rot", ("erklaerung",), "schema")
label(b, t + 1.0, "je öfter, desto positiver", X + 300, Y - 380, 66, RED)
t = S(1, "Zajonc wiederholte", "Live-Strich", "Kamera fährt: drei erfundene, chinesisch anmutende Schriftzeichen entstehen", ("geschehen",), "exakt")
X, Y = pan(1, 5, t)
for i in range(3): zeichen(t + i * 0.3, X - 650 + i * 230, Y - 150, 1.0, seed=i + 3)
t = S(1, "Und mit Fotos", "Live-Strich", "Rechts drei gezeichnete Passfotos fremder Männer", ("geschehen",), "exakt")
for i in range(3): mann(t + i * 0.3, X + 200 + i * 250, Y - 150, 0.9, seed=i)
motion(1, "Jedes Mal dasselbe", "flip", {"teaser": "Afworbu bedeutet …", "front": {"icon": "idea", "title": "etwas Gutes?"}, "back": {"title": "gar nichts", "sub": "es war nur schon oft da"}, "at": 2.0}, 4.4,
       "Mythos dreht sich um: Zettel AFWORBU BEDEUTET … ETWAS GUTES? dreht sich: GAR NICHTS – ES WAR NUR SCHON OFT DA", ("erklaerung",), "schema")
t = S(1, "Nicht weil es", "Mythos durchstreichen", "Unter Zeichen und Fotos: BESSER wird geschrieben und durchgestrichen", ("erklaerung",), "schema")
streich(t, X - 300, Y + 280, "besser", 90, t + 0.7)
t = S(1, "Sondern nur", "Schlüsselwort erscheint", "Daneben groß: SCHON MAL DA, rot unterstrichen", ("erklaerung",), "schema")
schluesselwort(b, t, X + 400, Y + 280, "schon mal da", 100, INK)
t = S(1, "Station Nummer eins", "Mitmach-Test", "Rückkehr zum Hook: Station 1 GESEHEN wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(1, 6, t); stationen(1, t, X, Y)
t = S(1, "Aber vielleicht haben", "Blick in den Kopf", "Kamera fährt: Kopf mit Gedankenblase KENNE ICH … ALSO GUT?", ("gefuehl",), "schema", "frage:erinnern")
X, Y = pan(1, 7, t)
head_profile(b, t - 0.3, X - 550, Y + 150, 280, INK, 10, 0.6); bubble(b, t, X + 200, Y - 150, 900, 420, None)
label(b, A(1, "Ah, das"), "kenne ich …", X + 50, Y - 180, 70, INK); label(b, A(1, "das ist gut"), "also gut?", X + 380, Y - 100, 70, RED)
t = S(1, "Genau das wollte", "Schlüsselwort erscheint", "Darunter eine abgedeckte Karte TEST 2: ???", ("geschehen",), "schema")
deckkarte(t, X + 200, Y + 330, "Test 2: ???", 560, 150)

# ===================== K2 Gefallen ohne Erinnern =====================
t = S(2, "Neunzehnhundertachtzig", "Studien-Karteikarte", "Karteikarte 1980 · Kunst-Wilson & Zajonc · Michigan · 24 Personen", ("zeit", "person", "ort"), "exakt", num="1980")
X, Y = pan(2, 0, t)
pin(b, t - 0.2, X - 600, Y - 300, "Michigan, USA", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "1980", "Kunst-Wilson & Zajonc", "24 Personen")
t = S(2, "vierundzwanzig", "Zahl in Handschrift", "Rechts wird 24 groß geschrieben und rot eingekreist", ("zahl",), "exakt", num="24")
zahl2(t, X + 450, Y - 60, "24", 200)
t = S(2, "zehn unregelmäßige", "Live-Strich", "Kamera fährt: zehn unregelmäßige Achtecke entstehen in zwei Reihen", ("zahl", "geschehen"), "exakt", num="10 Achtecke")
X, Y = pan(2, 1, t)
for i in range(10): achteck(t + i * 0.12, X - 720 + (i % 5) * 360, Y - 220 + (i // 5) * 260, 85, seed=i + 1)
t = S(2, "Jedes fünfmal", "Zahl in Handschrift", "Unter den Achtecken schreibt sich JE 5x", ("zahl",), "exakt", num="5x")
label(b, t, "je 5x", X, Y + 300, 80, INK)
t = S(2, "Aber immer nur", "Zahl in Handschrift", "Darüber groß 1 MS, rot eingekreist (Millisekunde)", ("zahl", "zeit"), "exakt", num="1 Millisekunde")
zahl2(t + 0.3, X + 560, Y + 330, "1 ms", 130)
t = S(2, "Eine tausendstel", "Live-Strich", "Daneben: = 0,001 SEKUNDEN", ("zahl",), "exakt", num="0,001 Sekunden")
label(b, t, "= 0,001 Sekunden", X - 450, Y + 420, 64, GREY)
t = S(2, "So kurz, dass", "Blick in den Kopf", "Kamera fährt: ein Auge blinzelt, in der Blase davor nur ein Blitz und ???", ("gefuehl",), "schema")
X, Y = pan(2, 2, t)
eye(b, t, X - 450, Y, 2.2, INK); b.s(t + 0.6, 0.15, line(X - 600, Y, X - 300, Y, n=6), INK, 12)
bubble(b, t + 0.3, X + 300, Y - 100, 700, 380, None); b.txt(t + 0.8, 0.3, "???", X + 300, Y - 70, 150, RED)
t = S(2, "Danach kommen immer", "Experiment nachgespielt", "Zwei Achtecke nebeneinander: eines aus dem Versuch, eines neu", ("geschehen",), "exakt")
X, Y = pan(2, 3, t)
achteck(t, X - 350, Y - 150, 130, seed=3); achteck(t + 0.3, X + 350, Y - 150, 130, seed=42)
label(b, t + 0.5, "schon gezeigt", X - 350, Y + 50, 54, GREY); label(b, t + 0.7, "neu", X + 350, Y + 50, 54, GREY)
t = S(2, "Zwei Fragen", "Schlüsselwort erscheint", "Über den beiden Achtecken erscheint 2 FRAGEN", ("geschehen",), "schema")
label(b, t, "2 Fragen", X, Y - 380, 90, RED)
t = S(2, "Welches hast du", "Mitmach-Test", "Frage 1 schreibt sich unten links: SCHON GESEHEN?", ("geschehen",), "schema", "frage:achteck")
label(b, t, "schon gesehen?", X - 350, Y + 230, 70, INK); eye(b, t + 0.3, X - 350, Y + 360, 0.9, INK)
t = S(2, "Und welches gefällt", "Mitmach-Test", "Frage 2 unten rechts: GEFÄLLT MEHR? mit Herz", ("gefuehl",), "schema")
label(b, t, "gefällt mehr?", X + 350, Y + 230, 70, INK); heart(b, t + 0.3, X + 350, Y + 360, 3.0)
t = S(2, "Beim Wiedererkennen", "Zahl in Handschrift", "Kamera fährt: 48 % wird geschrieben und rot eingekreist: ERKANNT", ("zahl",), "exakt", num="48 Prozent")
X, Y = pan(2, 4, t)
label(b, t, "wiedererkannt:", X - 420, Y - 250, 70, INK); zahl2(t + 0.4, X - 420, Y - 30, "48 %", 160)
t = S(2, "Das ist reines", "Live-Strich", "Eine Münze wird gezeichnet: MÜNZWURF = 50 %", ("vergleich", "zahl"), "exakt", num="50 Prozent")
coin(b, t, X + 400, Y - 100, INK); label(b, t + 0.4, "Münzwurf = 50 %", X + 400, Y + 120, 64, GREY)
t = S(2, "Aber beim Gefallen", "Pose wechselt", "Die Hauptfigur zeigt auf das Herz, schaut überrascht", ("gefuehl",), "schema")
fig(t, X - 100, Y + 470, 0.8, hero=True, face="happy", pose="arms_up"); heart(b, t + 0.4, X + 150, Y + 250, 3.0)
motion(2, "In sechzig Prozent", "bars", {"label": "KUNST-WILSON & ZAJONC 1980", "title": "Achtecke, je 1 ms gezeigt", "unit": " %", "bars": [["wiedererkannt", 48, False], ["lieber gemocht", 60, True]]}, 4.6,
       "Schraffur-Balken: WIEDERERKANNT 48 % (Zufall), LIEBER GEMOCHT 60 % (rot) – Kunst-Wilson & Zajonc 1980", ("vergleich", "zahl"), "exakt", "antwort:achteck", num="1980, 48 Prozent, 60 Prozent")
t = S(2, "Das ist keine riesige", "Live-Strich", "Auf dem Board: 60 % eingekreist, darunter grau KLEIN, ABER MESSBAR", ("zahl",), "exakt", num="60 Prozent")
X, Y = pan(2, 5, t)
zahl(b, t, X - 400, Y - 150, "60 %", 160, RED, kreis=True, sound=False); label(b, t + 0.6, "klein, aber messbar", X - 400, Y + 100, 60, GREY)
t = S(2, "Und die Studie", "Live-Strich", "Daneben: KLEINE STUDIE – NUR 24 PERSONEN", ("zahl",), "exakt", num="24 Personen")
label(b, t, "kleine Studie: 24 Personen", X + 380, Y - 150, 60, GREY)
t = S(2, "Aber sie zeigt", "Figur bewegt sich", "Zwei Läufer: GEFÜHL rennt schnell voraus, ERINNERUNG hinterher", ("vergleich",), "schema", "antwort:erinnern")
walker(b, t, t + 1.6, X - 800, X + 500, Y + 300, 0.6, hero=False, col=RED); walker(b, t, t + 3.5, X - 800, X + 100, Y + 480, 0.6)
label(b, t + 0.4, "Gefühl", X + 650, Y + 150, 60, RED); label(b, t + 0.8, "Erinnerung", X + 350, Y + 400, 54, GREY)
t = S(2, "Dein Kopf merkt", "Blick in den Kopf", "Kamera fährt: Kopfprofil, Blase KENNE ICH = HARMLOS mit Haken", ("gefuehl",), "schema")
X, Y = pan(2, 6, t)
head_profile(b, t - 0.3, X - 550, Y + 150, 280, INK, 10, 0.6); bubble(b, t, X + 200, Y - 150, 900, 420, None)
label(b, A(2, "Das hier"), "kenne ich", X + 50, Y - 180, 70, INK); label(b, A(2, "das ist harmlos"), "= harmlos", X + 400, Y - 100, 70, RED)
t = S(2, "Auch wenn du", "Pose wechselt", "Unten die Hauptfigur mit Fragezeichen: weiß nichts davon", ("gefuehl",), "schema")
fig(t, X + 450, Y + 470, 0.8, hero=True, face="neutral"); b.txt(t + 0.3, 0.3, "?", X + 600, Y + 120, 130, GREY)
t = S(2, "Station Nummer zwei", "Mitmach-Test", "Rückkehr zum Hook: Station 2 UNBEWUSST wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(2, 7, t); stationen(2, t, X, Y)
t = S(2, "Und jetzt wird", "Live-Strich", "Kamera fährt: ein ovaler Spiegelrahmen, innen abgedeckt ???", ("geschehen",), "schema", "frage:gesicht")
X, Y = pan(2, 8, t)
rahmen(t, X, Y - 20, 420, 560, oval=True); deckkarte(t + 0.4, X, Y - 20, "???", 300, 200)
t = S(2, "Denn es gibt", "Schlüsselwort erscheint", "Daneben: DAS GESICHT, DAS DU AM ÖFTESTEN SIEHST", ("geschehen",), "schema")
label(b, t, "das Gesicht, das du", X + 620, Y - 150, 58, INK); label(b, t + 0.6, "am öftesten siehst", X + 620, Y - 60, 58, RED)

# ===================== K3 Der Spiegel-Test =====================
t = S(3, "Dein eigenes", "Live-Strich", "Im Spiegelrahmen entsteht das Gesicht der Hauptfigur (blaue Locke, oranger Schal)", ("geschehen",), "exakt", "antwort:gesicht")
X, Y = pan(3, 0, t)
rahmen(t, X - 300, Y, 440, 600, oval=True); kopf(t + 0.3, X - 300, Y, 1.0, face="happy")
t = S(3, "Allerdings fast immer", "Live-Strich", "Daneben schreibt sich: FAST IMMER IM SPIEGEL", ("erklaerung",), "schema")
label(b, t, "fast immer:", X + 450, Y - 200, 70, INK); label(b, t + 0.4, "im Spiegel", X + 450, Y - 100, 80, RED)
t = S(3, "Und ein Spiegel", "Pose wechselt", "Rechts dasselbe Gesicht seitenverkehrt: Locke und Muttermal wechseln die Seite, Pfeil SEITENVERKEHRT", ("erklaerung",), "schema")
kopf(t, X + 450, Y + 230, 0.6, flip=True, face="happy"); arrow(b, t + 0.6, X - 30, Y + 230, X + 250, Y + 230, RED, 7)
label(b, t + 0.9, "seitenverkehrt", X + 450, Y + 470, 54, GREY)
t = S(3, "Mach mal einen", "Mitmach-Test", "Kamera fährt: groß TEST! in Rot, die Hauptfigur zeigt auf den Zuschauer", ("geschehen",), "schema")
X, Y = pan(3, 1, t)
schluesselwort(b, t, X, Y - 360, "Mitmach-Test", 120, RED)
t = S(3, "Stell dir dein", "Mitmach-Test", "Zwei Rahmen entstehen: links SPIEGEL (seitenverkehrt), rechts FOTO (wie andere dich sehen)", ("vergleich",), "schema")
rahmen(t, X - 400, Y + 50, 400, 520, oval=True); kopf(t + 0.3, X - 400, Y + 50, 0.85, flip=True, face="neutral")
label(b, A(3, "im Spiegel siehst"), "Spiegel", X - 400, Y + 400, 64, INK)
foto(A(3, "wie andere"), X + 400, Y + 50, 1.0, flip=False, face="neutral"); label(b, A(3, "auf einem Foto"), "Foto", X + 400, Y + 400, 64, INK)
t = S(3, "Welches gefällt", "Mitmach-Test", "Frage an den Zuschauer: WELCHES GEFÄLLT DIR? Countdown 3-2-1 in Rot", ("geschehen",), "schema")
label(b, t, "Welches gefällt dir?", X, Y - 230, 64, INK)
for i, n_ in enumerate("321"):
    tt = A(3, ["Drei", "zwei", "eins"][i]); _m = b.mark(); b.txt(tt, 0.15, n_, X, Y + 80, 160, RED); b.clear(_m, b.mark(), tt + 0.45)
t = S(3, "Neunzehnhundertsiebenundsiebzig", "Studien-Karteikarte", "Karteikarte 1977 · Mita u. a. · Univ. of Wisconsin, Milwaukee · 33 Studentinnen", ("zeit", "ort", "person"), "exakt", num="1977")
X, Y = pan(3, 2, t)
pin(b, t - 0.2, X - 600, Y - 300, "Milwaukee, USA", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "1977", "Mita u. a., Milwaukee", "33 Studentinnen")
t = S(3, "Dreiunddreißig Studentinnen", "Experiment nachgespielt", "Rechts: drei Paare aus Studentin und Freundin, darüber 33 PAARE", ("zahl", "geschehen"), "exakt", num="33 Paare")
for i in range(3):
    fig(t + i * 0.2, X + 200 + i * 230, Y + 470, 0.55, face="happy"); fig(t + 0.1 + i * 0.2, X + 300 + i * 230, Y + 470, 0.55)
label(b, t + 0.6, "33 Paare", X + 450, Y - 250, 80, RED)
t = S(3, "Von jeder Studentin", "Live-Strich", "Kamera fährt: zwei Fotos derselben Frau – normal und gespiegelt", ("vergleich",), "exakt")
X, Y = pan(3, 3, t)
foto(t, X - 350, Y - 50, 1.0, flip=False, face="small", hero=False); label(b, t + 0.6, "normal", X - 350, Y + 230, 60, INK)
foto(A(3, "gespiegeltes"), X + 350, Y - 50, 1.0, flip=True, face="small", hero=False); label(b, A(3, "gespiegeltes") + 0.6, "gespiegelt", X + 350, Y + 230, 60, INK)
t = S(3, "Beide sollten sagen", "Experiment nachgespielt", "Unter den Fotos Studentin und Freundin mit Fragezeichen: WELCHES IST SCHÖNER?", ("geschehen",), "schema")
fig(t, X - 120, Y + 480, 0.5, face="neutral"); fig(t + 0.2, X + 120, Y + 480, 0.5, face="neutral")
b.txt(t + 0.4, 0.3, "?", X, Y + 300, 120, RED)
motion(3, "Die Studentinnen selbst", "grid", {"label": "MITA U. A. 1977", "n": 33, "icon": "happy", "hot": 0, "hotN": 21, "value": 21, "suffix": " von 33", "caption": "WÄHLTEN DAS SPIEGELBILD"}, 4.6,
       "Strichmännchen-Raster: 33 Figuren, 21 rot: 21 VON 33 STUDENTINNEN WÄHLTEN DAS SPIEGELBILD", ("zahl",), "exakt", num="21 von 33")
t = S(3, "Also das Gesicht", "Live-Strich", "Auf dem Board: Haken am gespiegelten Foto: SPIEGEL", ("geschehen",), "schema")
check(b, t, X + 470, Y - 230, 1.0, RED)
t = S(3, "Die Freundinnen wählten", "Zahl in Handschrift", "Kamera fährt: 20 von 33 wird geschrieben, eingekreist, Haken am normalen Foto: FREUNDINNEN", ("zahl",), "exakt", num="20 von 33")
X, Y = pan(3, 4, t)
label(b, t, "Freundinnen:", X - 400, Y - 300, 70, INK); zahl2(t + 0.4, X - 400, Y - 80, "20 von 33", 120)
foto(t + 0.6, X + 400, Y - 100, 0.9, flip=False, face="small", hero=False); check(b, t + 1.4, X + 560, Y - 300, 1.0, RED)
t = S(3, "Also das Gesicht", "Schlüsselwort erscheint", "Darunter: DAS GESICHT, DAS SIE KENNEN", ("erklaerung",), "schema", "antwort:test", nth=1)
schluesselwort(b, t, X, Y + 300, "das Gesicht, das sie kennen", 80, INK)
t = S(3, "Es ist eine kleine", "Live-Strich", "Kamera fährt: grau KLEINE STUDIE, daneben zwei Paare: 2. EXPERIMENT – ÄHNLICH", ("erklaerung",), "schema")
X, Y = pan(3, 5, t)
label(b, t, "kleine Studie", X - 450, Y - 300, 70, GREY)
tt = A(3, "Ein zweites"); fig(tt, X + 300, Y + 100, 0.6, face="happy"); fig(tt + 0.2, X + 480, Y + 100, 0.6, face="happy")
label(b, tt + 0.5, "2. Experiment mit Paaren: ähnlich", X, Y + 300, 60, INK)
motion(3, "Und es passt", "phone", {"label": "KENNST DU DAS?", "app": "FOTOS", "messages": [["Neues Foto von dir", False], ["Irgendwas stimmt da nicht …", True]]}, 4.6,
       "Gezeichnetes Handy: Foto-App, NEUES FOTO VON DIR – Antwort IRGENDWAS STIMMT DA NICHT …", ("geschehen",), "schema")
t = S(3, "Mit dem Foto ist", "Live-Strich", "Kamera fährt: ein Foto der Hauptfigur mit rotem Haken: ALLES IN ORDNUNG", ("geschehen",), "schema")
X, Y = pan(3, 6, t)
foto(t, X - 300, Y - 50, 1.0, face="neutral"); check(b, t + 0.8, X - 100, Y - 280, 1.0, RED)
t = S(3, "Es ist nur nicht", "Pose wechselt", "Daneben derselbe Kopf im Spiegel, lächelnd: GEWOHNT", ("gefuehl",), "schema")
rahmen(t, X + 400, Y - 50, 360, 480, oval=True); kopf(t + 0.3, X + 400, Y - 50, 0.75, flip=True, face="happy")
label(b, t + 0.8, "gewohnt", X + 400, Y + 300, 64, RED)
t = S(3, "Station Nummer drei", "Mitmach-Test", "Rückkehr zum Hook: Station 3 SPIEGEL wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(3, 7, t); stationen(3, t, X, Y)
t = S(3, "Und wenn das schon", "Kamerafahrt übers Board", "Kamera fährt: viele fremde Figuren, über jeder ein Fragezeichen", ("geschehen",), "schema", "frage:fremde")
X, Y = pan(3, 8, t)
for i in range(6): fig(t + i * 0.12, X - 750 + i * 300, Y + 400, 0.7); b.txt(t + 0.5 + i * 0.1, 0.2, "?", X - 750 + i * 300, Y - 50, 90, RED)

# ===================== K4 Das Gesicht im Hörsaal =====================
t = S(4, "Neunzehnhundertzweiundneunzig", "Studien-Karteikarte", "Karteikarte 1992 · Moreland & Beach · Univ. of Pittsburgh · 4 Frauen, 1 Semester", ("zeit", "ort", "person"), "exakt", "antwort:fremde", num="1992")
X, Y = pan(4, 0, t)
pin(b, t - 0.2, X - 600, Y - 300, "Pittsburgh, USA", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "1992", "Moreland & Beach", "4 Frauen, 1 Semester")
t = S(4, "Eine große Vorlesung", "Live-Strich", "Rechts ein Hörsaal: ansteigende Sitzreihen voller kleiner Figuren", ("ort", "geschehen"), "exakt")
X, Y = pan(4, 1, t)
hoersaal(t, X, Y - 80, 4, 1400, 9)
t = S(4, "Die Forscher Richard", "Figur bewegt sich", "Vier junge Frauen laufen von links in den Hörsaal", ("geschehen",), "exakt")
for i in range(4): walker(b, t + i * 0.3, t + 2.0 + i * 0.3, X - 1100, X - 750 + i * 110, Y + 480, 0.5, col=RED)
t = S(4, "Sie sehen sich", "Schlüsselwort erscheint", "Über den vier Frauen: GEHEIM – TEIL DES EXPERIMENTS", ("geschehen",), "schema")
label(b, t + 0.5, "geheim: Teil des Experiments", X - 400, Y - 420, 56, RED)
t = S(4, "Die erste Frau", "Studie im Zeitraffer", "Kamera fährt: vier Figuren nebeneinander, unter der ersten 0x", ("zahl", "geschehen"), "exakt", num="0x")
X, Y = pan(4, 2, t)
for i in range(4): fig(t + i * 0.15, X - 600 + i * 400, Y + 320, 0.8, col=RED)
for i, ph in enumerate(("Die erste", "Die zweite", "Die dritte", "Die vierte")):
    tt = A(4, ph); n_ = ["0", "5", "10", "15"][i]
    b.txt(tt + 0.3, 0.3, n_ + "x", X - 600 + i * 400, Y + 470, 80, RED if i == 3 else INK)
    for j in range(int(n_) // 5): check(b, tt + 0.5 + j * 0.15, X - 650 + i * 400 + j * 50, Y - 120, 0.5, INK)
S(4, "Die zweite", "Zahl in Handschrift", "Unter der zweiten Frau: 5x, ein Haken für die Besuche", ("zahl",), "exakt", num="5x")
S(4, "Die dritte", "Studie im Zeitraffer", "Unter der dritten Frau: 10x, zwei Haken", ("zahl",), "exakt", num="10x")
S(4, "Die vierte", "Zahl in Handschrift", "Unter der vierten Frau: 15x in Rot, drei Haken", ("zahl",), "exakt", num="15x")
t = S(4, "Sie setzen sich", "Pose wechselt", "Kamera fährt: eine der Frauen setzt sich, Sprechblase durchgestrichen: KEIN WORT", ("geschehen",), "schema")
X, Y = pan(4, 3, t)
fig(t, X - 400, Y + 470, 1.0, pose="sit", col=RED); bubble(b, t + 0.6, X - 100, Y - 100, 300, 160, "…", 60)
b.s(t + 1.2, 0.3, line(X - 250, Y - 20, X + 50, Y - 180, n=8), RED, 10)
label(b, t + 1.4, "kein Wort", X + 400, Y - 100, 80, INK)
t = S(4, "Am Ende des Semesters", "Live-Strich", "Kamera fährt: vier Fotos der Frauen werden gezeichnet, darüber SEMESTERENDE", ("zeit", "geschehen"), "exakt")
X, Y = pan(4, 4, t)
label(b, t, "Semesterende", X, Y - 400, 70, GREY)
for i in range(4): foto(t + 0.2 + i * 0.3, X - 630 + i * 420, Y - 80, 0.8, face="small", hero=False, col=RED)
t = S(4, "Bewusst erinnerten", "Blick in den Kopf", "Darunter ein Kopf mit blasser Gedankenblase: KAUM ERINNERT ???", ("gefuehl",), "schema", "frage:hoersaal")
head_profile(b, t - 0.2, X - 350, Y + 300, 160, INK, 8, 0.5); bubble(b, t, X + 200, Y + 300, 600, 200, None)
label(b, t + 0.4, "kaum erinnert …", X + 200, Y + 320, 60, GREY)
t = S(4, "Trotzdem: Je öfter", "Handgezeichnetes Diagramm", "Kamera fährt: Säulen-Diagramm 0/5/10/15 BESUCHE, die Säulen wachsen: SYMPATHIE", ("vergleich",), "schema", "antwort:hoersaal")
X, Y = pan(4, 5, t)
achsen(t, X - 600, Y + 300, 1100, 620, "Besuche im Hörsaal", "Sympathie")
for i, h in enumerate((0.25, 0.42, 0.6, 0.8)):
    b.s(t + 0.6 + i * 0.4, 0.4, rect(X - 480 + i * 260, Y + 300 - 560 * h, 140, 560 * h), RED if i == 3 else INK, 7)
    b.txt(t + 0.6 + i * 0.4, 0.2, ["0", "5", "10", "15"][i], X - 410 + i * 260, Y + 360, 50, INK)
t = S(4, "Und desto ähnlicher", "Live-Strich", "Neben dem Diagramm: ÄHNLICHER, zwei Figuren mit Gleichheitszeichen", ("erklaerung",), "schema")
label(b, t, "ähnlicher", X + 650, Y - 300, 70, RED)
fig(t + 0.2, X + 560, Y + 50, 0.5); fig(t + 0.4, X + 760, Y + 50, 0.5, col=RED); label(b, t + 0.6, "=", X + 660, Y - 30, 70, INK)
t = S(4, "Ohne ein einziges", "Mythos durchstreichen", "Darunter: GESPRÄCH wird rot durchgestrichen", ("erklaerung",), "schema")
streich(t, X + 660, Y + 250, "Gespräch", 70, t + 0.5)
t = S(4, "Das passt zu", "Kamerafahrt übers Board", "Kamera fährt weiter nach rechts zu einem Zeitstrahl von 1992 zurück nach 1950", ("zeit",), "exakt", num="1950, 1992")
X, Y = pan(4, 6, t)
wochen(t, X, Y + 350, [(t + 0.3, "1950"), (t + 0.6, "1992")], 1300)
t = S(4, "Neunzehnhundertfünfzig untersuchten", "Studien-Karteikarte", "Karteikarte 1950 · Festinger, Schachter & Back · MIT · Wohnsiedlung Westgate", ("zeit", "ort", "person"), "exakt", num="1950")
karteikarte(b, t + 0.1, X - 350, Y - 120, "1950", "Festinger u. a., MIT", "Wohnsiedlung Westgate")
pin(b, t, X + 450, Y - 300, "Cambridge (MIT), USA", RED, 56)
t = S(4, "Direkte Nachbarn", "Live-Strich", "Kamera fährt: ein Flur mit 5 Wohnungstüren, an Tür 1 und 2 zwei Figuren mit Herz dazwischen", ("geschehen",), "exakt")
X, Y = pan(4, 7, t)
flur(t, X, Y + 300, 5, 330)
fig(t + 0.8, X - 660, Y + 300, 0.5, hero=True, face="happy"); fig(t + 1.0, X - 330, Y + 300, 0.5, face="happy"); heart(b, t + 1.4, X - 495, Y - 150, 2.5)
motion(4, "einundvierzig Prozent", "bars", {"label": "FESTINGER, SCHACHTER & BACK 1950", "title": "als Freund genannt (mögliche Fälle)", "unit": " %", "bars": [["direkt nebenan", 41, True], ["Ende des Flurs", 10, False]]}, 4.6,
       "Schraffur-Balken: DIREKT NEBENAN 41 % (rot), ENDE DES FLURS 10 % – Westgate 1950", ("vergleich", "zahl"), "exakt", num="1950, 41 Prozent, 10 Prozent")
t = S(4, "Am anderen Ende", "Zahl in Handschrift", "Auf dem Board: an Tür 5 eine Figur, darüber 10 % eingekreist", ("zahl",), "exakt", num="10 Prozent")
fig(t, X + 660, Y + 300, 0.5); zahl(b, t + 0.2, X + 660, Y - 160, "10 %", 90, RED, kreis=True, sound=False)
label(b, t + 0.2, "41 %", X - 495, Y - 300, 90, RED)
t = S(4, "Das ist ein Zusammenhang", "Schlüsselwort erscheint", "Darunter: ZUSAMMENHANG, KEIN BEWEIS", ("erklaerung",), "schema")
label(b, t, "Zusammenhang, kein Beweis", X, Y + 450, 66, GREY)
t = S(4, "Aber vieles spricht", "Figur bewegt sich", "Kamera fährt: die Hauptfigur läuft mehrmals an einer anderen Figur vorbei, über ihr wächst ein Herz", ("geschehen", "gefuehl"), "schema")
X, Y = pan(4, 8, t)
fig(t, X + 300, Y + 450, 0.8, face="happy"); walker(b, t, t + 3.0, X - 800, X + 100, Y + 450, 0.8, hero=True)
heart(b, t + 1.0, X + 300, Y - 50, 2.0); heart(b, t + 2.0, X + 300, Y - 70, 4.0)
label(b, A(4, "vertrauter"), "vertrauter", X - 300, Y - 250, 80, RED)
t = S(4, "Station Nummer vier", "Mitmach-Test", "Rückkehr zum Hook: Station 4 NÄHE wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(4, 9, t); stationen(4, t, X, Y)
t = S(4, "Bleibt die große", "Gehirn-Skizze", "Kamera fährt: ein Gehirn mit großem roten Fragezeichen: WARUM FÜHLT SICH VERTRAUTES GUT AN?", ("erklaerung",), "schema", "frage:warum")
X, Y = pan(4, 10, t)
brain(b, t, X - 350, Y, 1.5, INK); b.txt(t + 0.8, 0.3, "?", X - 350, Y + 40, 200, RED)
label(b, A(4, "Warum fühlt"), "Warum fühlt sich", X + 450, Y - 100, 70, INK); label(b, A(4, "so gut"), "Vertrautes gut an?", X + 450, Y + 10, 70, RED)

# ===================== K5 Warum Vertrautes guttut =====================
t = S(5, "Eine Erklärung hat", "Gehirn-Skizze", "Ein Gehirn mit Schweißtropfen: DENKARBEIT", ("erklaerung",), "schema")
X, Y = pan(5, 0, t)
brain(b, t, X - 350, Y, 1.4, INK); drop(b, A(5, "Denkarbeit"), X - 100, Y - 200, 1.0, INK); drop(b, A(5, "Denkarbeit") + 0.2, X - 600, Y - 180, 0.8, INK)
label(b, A(5, "Denkarbeit"), "Denkarbeit", X + 450, Y, 90, RED)
t = S(5, "Wenn du etwas zum", "Gewicht auf den Schultern", "Kamera fährt: die Hauptfigur trägt einen großen Stein: 1. MAL – SCHWER", ("erklaerung",), "schema")
X, Y = pan(5, 1, t)
fig(t, X - 100, Y + 470, 1.0, hero=True, face="worried")
gewicht(b, X - 100, Y + 470 - 235, [(t, 0.9), (A(5, "Beim zweiten"), 0.9), (A(5, "Beim zweiten") + 0.8, 0.55), (A(5, "Beim zehnten"), 0.55), (A(5, "Beim zehnten") + 0.8, 0.15)], t)
label(b, t + 0.4, "1. Mal: schwer", X + 500, Y - 300, 70, INK)
t = S(5, "Beim zweiten", "Gewicht auf den Schultern", "Der Stein schrumpft: 2. MAL – LEICHTER", ("erklaerung",), "schema")
label(b, t + 0.2, "2. Mal: leichter", X + 500, Y - 180, 70, INK)
t = S(5, "Beim zehnten", "Pose wechselt", "Der Stein ist fast weg, die Hauptfigur lächelt: 10. MAL – FAST VON ALLEIN", ("erklaerung",), "schema")
fig(t + 0.6, X - 100, Y + 470, 1.0, hero=True, face="happy", w=10); label(b, t + 0.2, "10. Mal: fast von allein", X + 500, Y - 60, 70, RED)
t = S(5, "Forscher nennen das", "Schlüsselwort erscheint", "Kamera fährt: VERARBEITUNGSFLÜSSIGKEIT wird groß geschrieben", ("erklaerung",), "schema")
X, Y = pan(5, 2, t)
schluesselwort(b, t, X, Y - 250, "Verarbeitungsflüssigkeit", 120, INK)
motion(5, "Und diese Leichtigkeit", "flow", {"label": "VERARBEITUNGSFLÜSSIGKEIT", "nodes": [{"icon": "eye", "label": "schon gesehen"}, {"icon": "brain", "label": "leicht"}, {"icon": "happy", "label": "fühlt sich gut an"}], "packet": "doc", "branch": {"after": 1, "label": "„mag ich“"}}, 4.8,
       "Gedankenwolken-Ablauf: SCHON GESEHEN → LEICHT → FÜHLT SICH GUT AN, Abzweig „MAG ICH“", ("erklaerung",), "schema")
t = S(5, "Wir verwechseln", "Schlüsselwort erscheint", "Auf dem Board: LEICHT = MAG ICH? in Rot", ("erklaerung",), "schema")
label(b, t, "leicht  =  mag ich?", X, Y + 50, 100, RED)
t = S(5, "Zweitausendeins haben", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2001 · Winkielman & Cacioppo · Messung im Gesicht", ("zeit", "person"), "exakt", num="2001")
X, Y = pan(5, 3, t)
karteikarte(b, t + 0.1, X - 400, Y, "2001", "Winkielman & Cacioppo", "Messung im Gesicht")
t = S(5, "Sie klebten Teilnehmern", "Experiment nachgespielt", "Ein großes Gesicht, auf der Wange zwei rote Elektroden mit Kabel: LÄCHELMUSKEL", ("geschehen",), "exakt")
kopf(t, X + 450, Y - 50, 1.0, face="neutral", hero=False)
for dx in (-80, -30): b.s(t + 0.8, 0.15, circle(X + 450 + dx, Y + 30, 14, n=12), RED, 9)
b.s(t + 1.0, 0.4, bez((X + 370, Y + 30), (X + 300, Y + 200), (X + 600, Y + 200), (X + 650, Y + 380)), INK, 5)
label(b, A(5, "mit dem wir"), "Lächelmuskel", X + 450, Y + 290, 60, RED)
t = S(5, "Dann zeigten sie", "Live-Strich", "Kamera fährt: ein Bildschirm mit einem Haus-Umriss", ("geschehen",), "schema")
X, Y = pan(5, 4, t)
b.s(t, 0.4, rect(X - 750, Y - 300, 600, 420), INK, 8)
b.many(t + 0.4, 0.4, [poly((X - 560, Y), (X - 560, Y - 120), (X - 450, Y - 200), (X - 340, Y - 120), (X - 340, Y), closed=True)], INK, 7)
t = S(5, "Manche waren leichter", "Zwei Wege", "Zwei Bilder: links klar gezeichnet LEICHT, rechts verkritzelt SCHWER", ("vergleich",), "schema")
label(b, t, "leicht", X - 450, Y + 220, 64, INK)
b.s(t + 0.3, 0.4, rect(X + 150, Y - 300, 600, 420), INK, 8)
b.many(t + 0.6, 0.6, [poly(*[(X + 450 + 150 * math.sin(i * 2.3), Y - 90 + 120 * math.cos(i * 1.7)) for i in range(12)], n=3)], GREY, 5)
label(b, t + 0.5, "schwer", X + 450, Y + 220, 64, INK)
t = S(5, "Bei den leichteren", "Handgezeichnetes Diagramm", "Unter LEICHT: eine Messkurve schlägt stärker aus (rot), unter SCHWER flach", ("vergleich",), "schema")
wave(b, t, X - 750, Y + 380, 600, 60, 5, RED); wave(b, t + 0.3, X + 150, Y + 380, 600, 15, 5, GREY)
t = S(5, "Kein breites Grinsen", "Pose wechselt", "Kamera fährt: Gesicht mit winzigem Lächeln, Lupe darauf: WINZIG", ("gefuehl",), "schema")
X, Y = pan(5, 5, t)
kopf(t, X - 300, Y, 1.0, face="small", hero=False); lupe(t + 0.6, X - 260, Y + 70, 1.4)
label(b, A(5, "Ein winziges"), "winziges Signal", X + 450, Y - 100, 80, RED)
t = S(5, "Eine zweite Erklärung", "Schlüsselwort erscheint", "Kamera fährt: ERKLÄRUNG 2: ZAJONC", ("erklaerung", "person"), "schema")
X, Y = pan(5, 6, t)
schluesselwort(b, t, X, Y - 380, "Erklärung 2: Zajonc", 100, INK)
t = S(5, "Für unsere Vorfahren", "Zwei Wege", "Board teilt sich: links NEU = RISIKO, rechts BEKANNT = SICHER", ("vergleich",), "schema")
zwei_wege(b, t, X, Y + 60, "neu = Risiko", "bekannt = sicher", 700, 70)
t = S(5, "Ein unbekanntes Tier", "Live-Strich", "Links: ein Busch, aus dem zwei rote Augen schauen", ("geschehen",), "schema")
busch(t, X - 520, Y + 380, 1.0)
t = S(5, "eine fremde Pflanze", "Live-Strich", "Daneben eine seltsame Pflanze mit Fragezeichen", ("geschehen",), "schema")
b.many(t, 0.5, [line(X - 200, Y + 380, X - 200, Y + 150, n=5), circle(X - 200, Y + 110, 40, n=16), line(X - 200, Y + 260, X - 130, Y + 210, n=3)], INK, 7)
b.txt(t + 0.4, 0.2, "?", X - 130, Y + 60, 90, RED)
t = S(5, "Was du aber schon", "Live-Strich", "Rechts: ein bekannter Baum mit Haken, die Hauptfigur ruht darunter", ("geschehen",), "schema")
baum(t, X + 450, Y + 450, 1.0); check(b, t + 0.6, X + 650, Y + 50, 1.0, RED)
t = S(5, "Vertraut heißt", "Schlüsselwort erscheint", "Darüber: VERTRAUT = UNGEFÄHRLICH", ("erklaerung",), "schema")
label(b, t, "vertraut = ungefährlich", X + 450, Y - 140, 56, RED)
t = S(5, "Und ungefährlich", "Pose wechselt", "Die Hauptfigur sitzt entspannt unter dem Baum und lächelt", ("gefuehl",), "schema")
fig(t, X + 230, Y + 450, 0.6, hero=True, face="happy", pose="sit")
t = S(5, "Station Nummer fünf", "Mitmach-Test", "Rückkehr zum Hook: Station 5 LEICHT wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(5, 7, t); stationen(5, t, X, Y)
t = S(5, "Und leicht fühlt", "Schlüsselwort erscheint", "Darunter: LEICHT = RICHTIG", ("erklaerung",), "schema", "antwort:warum")
label(b, t, "leicht = richtig", X, Y + 360, 80, RED)
t = S(5, "Doch genau hier", "Schlüsselwort erscheint", "Kamera fährt: groß in Rot: RICHTIG … = WAHR?", ("erklaerung",), "schema", "frage:wahr")
X, Y = pan(5, 8, t)
schluesselwort(b, t, X, Y - 200, "richtig = wahr?", 150, RED)

# ===================== K6 Gefühlte Wahrheit =====================
t = S(6, "Neunzehnhundertsiebenundsiebzig", "Studien-Karteikarte", "Karteikarte 1977 · Hasher u. a. · Philadelphia · 40 Studierende, Ortsmarke Philadelphia", ("zeit", "ort", "person"), "exakt", num="1977")
X, Y = pan(6, 0, t)
pin(b, t - 0.2, X - 600, Y - 300, "Philadelphia, USA", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "1977", "Hasher u. a.", "40 Studierende")
t = S(6, "Sechzig Stück", "Zahl in Handschrift", "Rechts ein Stapel Zettel, 60 AUSSAGEN eingekreist", ("zahl",), "exakt", num="60 Aussagen")
stapel(t, X + 450, Y + 300, 8, 260); zahl2(t + 0.2, X + 450, Y - 120, "60", 160); label(b, t + 0.6, "Aussagen", X + 450, Y + 70, 60, INK)
t = S(6, "Manche wahr", "Live-Strich", "Kamera fährt: zwei Zettel WAHR und FALSCH – aber man sieht nicht, welcher welcher ist", ("erklaerung",), "schema")
X, Y = pan(6, 1, t)
wortkarte(t, X - 400, Y - 250, "wahr?"); wortkarte(t + 0.4, X + 400, Y - 250, "falsch?")
t = S(6, "Die Studierenden sollen", "Innerer Regler", "Ein Regler FALSCH · WAHR, die Nadel pendelt", ("gefuehl",), "schema")
dial(b, t, X, Y + 150, "falsch  ·  wahr"); dial_needle(b, X, Y + 150, [(t + 0.2, 0.4), (t + 1.2, 0.6), (t + 2.2, 0.5)], t + 0.2)
t = S(6, "Zwei Wochen später", "Studie im Zeitraffer", "Kamera fährt: ein Zeitstrahl mit Sitzung 1, Sitzung 2 nach 2 Wochen", ("zeit",), "exakt", num="2 Wochen")
X, Y = pan(6, 2, t)
wochen(t, X, Y - 150, [(t, "Sitzung 1"), (t + 0.5, "+ 2 Wochen"), (A(6, "Und noch einmal"), "+ 2 Wochen")], 1400)
t = S(6, "Und noch einmal", "Tagesuhr", "Dritte Sitzung auf dem Zeitstrahl, eine Uhr dreht sich vorwärts", ("zeit",), "exakt", num="2 Wochen")
tagesuhr(b, t, X - 550, Y + 280, [(t, 1.0), (t + 2.0, 11.0)], 110)
t = S(6, "Jedes Mal sind", "Zahl in Handschrift", "Rechts: 20 WIEDERHOLT, rot eingekreist", ("zahl",), "exakt", num="20 Aussagen")
zahl2(t + 0.3, X + 300, Y + 260, "20", 150); label(b, t + 0.6, "wiederholt", X + 600, Y + 280, 64, INK)
t = S(6, "Das Ergebnis", "Handgezeichnetes Diagramm", "Kamera fährt: Achsen SITZUNG 1–3 / WIRKT WAHR, eine rote Linie (wiederholt) steigt", ("vergleich",), "schema", "frage:ergebnis")
X, Y = pan(6, 3, t)
achsen(t, X - 650, Y + 300, 1100, 620, "Sitzung 1 – 2 – 3", "wirkt wahr")
kurve(A(6, "Die wiederholten"), X - 650, Y + 300, 1100, 620, [0.35, 0.67, 0.74], RED, 1.4)
label(b, A(6, "Die wiederholten") + 1.2, "wiederholt", X + 550, Y - 220, 56, RED)
t = S(6, "Die neuen nicht", "Handgezeichnetes Diagramm", "Eine graue flache Linie: NEU", ("vergleich",), "schema", "antwort:ergebnis")
kurve(t, X - 650, Y + 300, 1100, 620, [0.25, 0.22, 0.16], GREY, 1.0); label(b, t + 0.8, "neu", X + 550, Y + 140, 56, GREY)
t = S(6, "Und das galt auch", "Schlüsselwort erscheint", "Über dem Diagramm: AUCH DIE FALSCHEN! in Rot", ("erklaerung",), "schema")
label(b, t, "auch die falschen!", X - 100, Y - 400, 80, RED)
t = S(6, "Forscher nennen das", "Schlüsselwort erscheint", "Kamera fährt: WAHRHEITSEFFEKT wird groß geschrieben", ("erklaerung",), "schema", "antwort:wahr")
X, Y = pan(6, 4, t)
schluesselwort(b, t, X, Y - 300, "Wahrheitseffekt", 140, INK); label(b, t + 0.6, "durch Wiederholung", X, Y - 120, 70, GREY)
t = S(6, "Aber wer sich auskennt", "Live-Strich", "Die Hauptfigur mit Buch hinter einem Schild: GESCHÜTZT?", ("gefuehl",), "schema", "frage:wissen")
fig(t, X - 400, Y + 470, 0.9, hero=True, face="neutral"); book(b, t + 0.3, X - 200, Y + 200, "", INK); schild(t + 0.6, X + 300, Y + 220, 1.2)
label(b, t + 0.9, "geschützt?", X + 650, Y + 150, 70, RED)
t = S(6, "Zweitausendfünfzehn testete", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2015 · Fazio u. a. · USA · 2 Experimente", ("zeit", "person"), "exakt", num="2015")
X, Y = pan(6, 5, t)
karteikarte(b, t + 0.1, X - 350, Y - 100, "2015", "Fazio u. a., USA", "2 Experimente")
motion(6, "Ein Beispiel aus", "flip", {"teaser": "Ein Sari ist …", "front": {"icon": "doc", "title": "der kurze Rock der Schotten?"}, "back": {"title": "falsch: das ist der Kilt", "sub": "wirkte wiederholt trotzdem wahrer"}, "at": 2.2}, 4.8,
       "Mythos dreht sich um: EIN SARI IST … DER KURZE ROCK DER SCHOTTEN? dreht sich: FALSCH – DAS IST DER KILT", ("erklaerung",), "schema")
t = S(6, "Falsch, natürlich", "Mythos durchstreichen", "Auf dem Board: ein karierter Faltenrock, darunter SARI durchgestrichen, KILT in Rot", ("erklaerung",), "exakt")
rock(t, X + 450, Y - 120, 1.2); streich(t + 0.3, X + 300, Y + 200, "Sari", 90, t + 0.9)
label(b, A(6, "Das ist der Kilt"), "Kilt", X + 620, Y + 200, 100, RED)
t = S(6, "Trotzdem wirkten", "Ursache-Wirkungs-Kette", "Kamera fährt: EINMAL GELESEN, Pfeil, ETWAS WAHRER", ("erklaerung",), "schema")
X, Y = pan(6, 6, t)
label(b, t, "einmal gelesen", X - 450, Y - 250, 70, INK); arrow(b, t + 0.6, X - 150, Y - 270, X + 150, Y - 270, RED, 7); label(b, t + 1.0, "etwas wahrer", X + 450, Y - 250, 70, RED)
t = S(6, "Sogar bei Menschen", "Innerer Regler", "Die Hauptfigur mit Buch – trotzdem rutscht ihr Regler Richtung WAHR", ("gefuehl",), "schema")
fig(t, X - 500, Y + 470, 0.9, hero=True, face="worried"); book(b, t + 0.2, X - 300, Y + 220, "", INK)
dial(b, t + 0.3, X + 350, Y + 200, "falsch  ·  wahr"); dial_needle(b, X + 350, Y + 200, [(t + 0.5, 0.2), (t + 1.8, 0.4)], t + 0.5)
t = S(6, "Wissen schützt also", "Live-Strich", "Ein Schild mit rotem Riss: NUR ZUM TEIL", ("erklaerung",), "schema", "antwort:wissen")
schild(t, X + 750, Y - 150, 0.9, halb=True); label(b, t + 0.6, "nur zum Teil", X + 750, Y + 70, 60, RED)
t = S(6, "Und im Netz", "Live-Strich", "Kamera fährt: ein gezeichnetes Handy mit Schlagzeilen-Balken", ("geschehen",), "schema", "frage:netz")
X, Y = pan(6, 7, t)
handy(t, X - 500, Y, 1.8)
for i in range(3): b.s(t + 0.4 + i * 0.15, 0.15, line(X - 570, Y - 120 + i * 60, X - 430, Y - 120 + i * 60, n=4), GREY, 6)
t = S(6, "Zweitausendachtzehn zeigten", "Studien-Karteikarte", "Karteikarte 2018 · Pennycook u. a. · Yale · 949 Menschen", ("zeit", "ort", "person"), "exakt", num="2018, 949")
karteikarte(b, t + 0.1, X + 250, Y - 150, "2018", "Pennycook u. a., Yale", "949 Menschen")
t = S(6, "Falschmeldungen, die", "Live-Strich", "Unter der Karte: ECHTE FALSCHMELDUNGEN AUS SOZIALEN NETZWERKEN", ("erklaerung",), "schema")
label(b, t, "echte Falschmeldungen aus dem Netz", X + 250, Y + 220, 56, INK)
t = S(6, "Schon ein einziges", "Zahl in Handschrift", "Auf dem Handy: 1x GESEHEN, rot eingekreist", ("zahl",), "exakt", num="1x")
zahl2(t, X - 500, Y + 330, "1x", 110)
motion(6, "Der Anteil derer", "bars", {"label": "PENNYCOOK U. A. 2018", "title": "hielten Falschmeldungen für richtig", "unit": " %", "bars": [["nie gesehen", 4.0, False], ["1x gesehen", 7.7, True]]}, 4.8,
       "Schraffur-Balken: NIE GESEHEN 4,0 %, 1x GESEHEN 7,7 % (rot) – Pennycook u. a. 2018", ("vergleich", "zahl"), "exakt", "antwort:netz", num="2018, 4 Prozent, 7,7 Prozent")
t = S(6, "Der Effekt ist", "Live-Strich", "Kamera fährt: KLEIN, daneben ein Kalender, 7 Tage werden abgehakt: NOCH NACH 1 WOCHE", ("zeit",), "exakt", num="1 Woche")
X, Y = pan(6, 8, t)
label(b, t, "klein …", X - 450, Y - 250, 80, GREY)
b.s(t + 0.3, 0.4, rect(X + 50, Y - 350, 700, 200), INK, 7)
for i in range(7): b.s(A(6, "eine Woche") + i * 0.12, 0.1, line(X + 80 + i * 95, Y - 320, X + 130 + i * 95, Y - 180, n=3), RED, 7)
label(b, A(6, "eine Woche"), "noch nach 1 Woche messbar", X + 400, Y - 50, 56, RED)
t = S(6, "Station Nummer sechs", "Mitmach-Test", "Rückkehr zum Hook: Station 6 WAHR wird rot abgehakt", ("zahl",), "exakt", "teaser:stationen")
X, Y = pan(6, 9, t); stationen(6, t, X, Y)
t = S(6, "Heißt das, Wiederholung", "Schlüsselwort erscheint", "Kamera fährt: groß WIRKT ES IMMER?", ("erklaerung",), "schema", "frage:immer")
X, Y = pan(6, 10, t)
schluesselwort(b, t, X, Y - 250, "Wirkt es immer?", 140, INK)
t = S(6, "Nein.", "Pose wechselt", "Darunter NEIN in Rot, die Hauptfigur reißt die Arme hoch: GUTE NACHRICHT", ("gefuehl",), "schema")
label(b, t, "Nein.", X - 300, Y + 50, 120, RED); fig(A(6, "Und das ist vielleicht"), X + 400, Y + 470, 0.9, hero=True, face="happy", pose="arms_up")
label(b, A(6, "beste Nachricht"), "gute Nachricht!", X + 400, Y + 50, 70, INK)

# ===================== K7 Wann es kippt =====================
t = S(7, "Wiederholung hat eine", "Live-Strich", "Eine gezeichnete Mauer quer übers Board: GRENZE", ("erklaerung",), "schema")
X, Y = pan(7, 0, t)
for r in range(3):
    for c in range(6): b.s(t + 0.05 * (r * 6 + c), 0.1, rect(X - 700 + c * 230 + (r % 2) * 110, Y + 250 - r * 90, 220, 85), INK, 6)
label(b, t + 0.6, "Grenze", X, Y - 100, 110, RED)
t = S(7, "Zweitausendvier, Toronto", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2004 · Szpunar u. a. · Toronto · Orchester-Ausschnitte, Ortsmarke Toronto", ("zeit", "ort", "person"), "exakt", num="2004")
X, Y = pan(7, 1, t)
pin(b, t - 0.2, X - 600, Y - 300, "Toronto, Kanada", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "2004", "Szpunar u. a., Toronto", "Orchester-Ausschnitte")
t = S(7, "spielte Menschen", "Live-Strich", "Rechts ein Lautsprecher, Noten fliegen heraus", ("geschehen",), "schema")
radio(t, X + 450, Y + 100, 0.9); klang(t + 0.6, X + 400, Y - 200, 3)
t = S(7, "Manche zweimal", "Studie im Zeitraffer", "Kamera fährt: drei Spalten mit Zählstrichen: 2x, 8x, 32x erscheinen nacheinander", ("zahl",), "exakt", num="2x")
X, Y = pan(7, 2, t)
for i, (ph, n_) in enumerate((("Manche zweimal", 2), ("manche achtmal", 8), ("manche zweiunddreißigmal", 32))):
    tt = A(7, ph); xx = X - 550 + i * 550
    b.txt(tt, 0.3, f"{n_}x", xx, Y - 300, 110, RED if i == 2 else INK)
    for j in range(min(n_, 32)):
        b.s(tt + 0.02 * j, 0.03, line(xx - 200 + (j % 8) * 50, Y - 150 + (j // 8) * 110, xx - 200 + (j % 8) * 50, Y - 70 + (j // 8) * 110, n=2), INK, 6)
S(7, "manche achtmal", "Zahl in Handschrift", "Mittlere Spalte: 8x mit acht Zählstrichen", ("zahl",), "exakt", num="8x")
S(7, "manche zweiunddreißigmal", "Studie im Zeitraffer", "Rechte Spalte: 32x in Rot, 32 Zählstriche", ("zahl",), "exakt", num="32x")
t = S(7, "Wer genau zuhörte", "Pose wechselt", "Kamera fährt: die Hauptfigur hört konzentriert zu und lächelt bei 8x", ("gefuehl",), "schema")
X, Y = pan(7, 3, t)
fig(t, X - 500, Y + 470, 1.0, hero=True, face="happy"); klang(t + 0.4, X - 400, Y - 80, 2)
label(b, t + 0.6, "8x: am liebsten (Tendenz)", X + 300, Y - 250, 66, INK)
t = S(7, "Aber nach zweiunddreißig", "Zahl in Handschrift", "32x wird geschrieben und rot eingekreist", ("zahl",), "exakt", num="32x")
zahl2(t, X + 300, Y - 30, "32x", 150)
t = S(7, "Da gefielen die", "Pose wechselt", "Die Hauptfigur schaut gelangweilt: NICHT BESSER ALS NEU", ("gefuehl",), "schema")
fig(t, X - 500, Y + 470, 1.0, hero=True, face="neutral", w=10); label(b, t + 0.3, "nicht besser als neu", X + 300, Y + 220, 70, RED)
t = S(7, "Die Kurve steigt", "Handgezeichnetes Diagramm", "Kamera fährt: Achsen WIE OFT / GEFALLEN, eine Kurve steigt und fällt wieder", ("erklaerung",), "schema", "antwort:immer")
X, Y = pan(7, 4, t)
achsen(t, X - 650, Y + 300, 1100, 620, "wie oft gehört", "gefällt")
kurve(t + 0.3, X - 650, Y + 300, 1100, 620, [0.2, 0.55, 0.78, 0.85, 0.72, 0.45, 0.25], RED, 2.2)
t = S(7, "Wie ein umgedrehtes", "Schlüsselwort erscheint", "Über der Kurve: UMGEDREHTES U", ("erklaerung",), "schema")
label(b, t, "umgedrehtes U", X + 350, Y - 380, 80, RED)
motion(7, "Eine große Übersichtsarbeit", "stack", {"label": "FORSCHUNGSLAGE", "cards": [["Brickman u. a.", "1972"], ["Szpunar u. a.", "2004"], ["Montoya u. a.", "2017"]], "symbol": "?", "question": "Wann kippt es?"}, 4.6,
       "Studien-Stapel: Karten Brickman u. a. 1972, Szpunar u. a. 2004, Montoya u. a. 2017 stapeln sich, Frage WANN KIPPT ES?", ("zeit",), "exakt", num="2017")
t = S(7, "Erst wächst", "Handgezeichnetes Diagramm", "Auf dem Board: zwei Pfeile an der Kurve – erst hoch, dann runter, VOR ALLEM BEI BILDERN", ("erklaerung",), "schema")
arrow(b, t, X - 450, Y + 50, X - 250, Y - 150, INK, 6); arrow(b, A(7, "irgendwann sinkt"), X + 250, Y - 150, X + 450, Y + 50, RED, 6)
label(b, t + 0.5, "vor allem bei Bildern", X, Y + 450, 54, GREY)
t = S(7, "Ein Grund, den", "Live-Strich", "Kamera fährt: ein gähnender Kopf mit ZZZ: LANGEWEILE", ("gefuehl",), "schema")
X, Y = pan(7, 5, t)
kopf(t, X - 400, Y, 0.9, face="neutral", hero=True); zzz(b, t + 0.6, X - 200, Y - 200, INK)
label(b, A(7, "Langeweile"), "Langeweile", X + 400, Y - 100, 100, RED)
t = S(7, "Das kennst du", "Live-Strich", "Ein Ohrwurm mit Noten kriecht aus einem Einkaufswagen: ZUM 20. MAL", ("geschehen",), "schema")
wurm(t, X + 300, Y + 300, 1.0); label(b, A(7, "zum zwanzigsten"), "zum 20. Mal …", X + 300, Y + 470, 64, INK)
t = S(7, "Und es gibt noch", "Schlüsselwort erscheint", "Kamera fährt: GRENZE 2 wird groß geschrieben", ("erklaerung",), "schema")
X, Y = pan(7, 6, t)
schluesselwort(b, t, X, Y - 380, "Grenze 2", 120, INK)
t = S(7, "Schon neunzehnhundertzweiundsiebzig", "Studien-Karteikarte", "Karteikarte 1972 · Brickman u. a. · der erste Eindruck zählt", ("zeit", "person"), "exakt", num="1972")
karteikarte(b, t + 0.1, X - 450, Y + 50, "1972", "Brickman u. a.", "erster Eindruck zählt")
t = S(7, "Wiederholung macht Dinge", "Zwei Wege", "Rechts teilt sich das Board: NEUTRAL/POSITIV → MEHR GEMOCHT, STÖREND → NICHT BESSER", ("vergleich",), "schema")
label(b, t, "neutral / positiv:", X + 450, Y - 180, 56, INK); label(b, t + 0.4, "mehr gemocht", X + 450, Y - 100, 64, RED); heart(b, t + 0.8, X + 750, Y - 120, 2.0)
t = S(7, "Etwas, das dich", "Live-Strich", "Darunter: STÖRT VON ANFANG AN – kein Herz, ein Blitz", ("vergleich",), "schema")
label(b, t, "stört von Anfang an:", X + 450, Y + 120, 56, INK); label(b, A(7, "nicht automatisch"), "nicht automatisch besser", X + 450, Y + 200, 60, RED)
b.s(t + 0.5, 0.3, poly((X + 780, Y + 40), (X + 740, Y + 110), (X + 790, Y + 110), (X + 750, Y + 190), n=3), RED, 8)
t = S(7, "Den Kollegen, der", "Pose wechselt", "Kamera fährt: Büro – ein Kollege macht Lärm-Striche, die Hauptfigur schaut genervt: JEDEN TAG", ("geschehen", "gefuehl"), "schema")
X, Y = pan(7, 7, t)
fig(t, X + 300, Y + 470, 1.0); for_lines = [line(X + 380 + i * 30, Y + 120 - i * 40, X + 440 + i * 30, Y + 100 - i * 40, n=3) for i in range(3)]
b.many(t + 0.5, 0.3, for_lines, RED, 6)
fig(t + 0.3, X - 400, Y + 470, 1.0, hero=True, face="worried"); label(b, A(7, "jeden Tag"), "jeden Tag", X, Y - 300, 70, GREY)
t = S(7, "Station Nummer sieben", "Mitmach-Test", "Rückkehr zum Hook: Station 7 KIPPT wird rot abgehakt – alle Stationen geschafft", ("zahl",), "exakt", "antwort:stationen")
X, Y = pan(7, 8, t); stationen(7, t, X, Y)
t = S(7, "Und was fängst", "Schlüsselwort erscheint", "Kamera fährt: abgedeckte Karte 3 DINGE FÜR DICH: ???", ("geschehen",), "schema", "frage:tipps")
X, Y = pan(7, 9, t)
deckkarte(t, X, Y, "3 Dinge für dich: ???", 760, 220)

# ===================== K8 Was du damit machst =====================
t = S(8, "Drei Dinge", "Schlüsselwort erscheint", "Groß: 3 DINGE, die Karte wird aufgedeckt", ("zahl",), "exakt", "antwort:tipps", num="3 Dinge")
X, Y = pan(8, 0, t)
schluesselwort(b, t, X, Y - 300, "3 Dinge", 160, INK)
t = S(8, "Erstens: Gib", "Pose wechselt", "Darunter: 1. GIB NEUEM MEHR ALS EINE CHANCE, die Hauptfigur winkt etwas Neuem zu", ("erklaerung",), "schema")
label(b, t, "1. Gib Neuem mehr als eine Chance", X, Y - 80, 70, RED); fig(t + 0.4, X, Y + 470, 0.8, hero=True, face="happy", pose="arms_up")
t = S(8, "In einer Studie", "Studien-Karteikarte", "Kamera fährt: Karteikarte 2003 · Wardle u. a. · London · Grundschulkinder, Ortsmarke London", ("zeit", "ort", "person"), "exakt", num="2003")
X, Y = pan(8, 1, t)
pin(b, t - 0.2, X - 600, Y - 300, "London, UK", RED, 60)
karteikarte(b, t + 0.2, X - 350, Y + 80, "2003", "Wardle u. a., London", "Grundschulkinder")
t = S(8, "an acht Tagen", "Studie im Zeitraffer", "Rechts erscheinen 8 Tageskästchen, in jedem ein kleines Stück roter Paprika", ("zahl", "zeit"), "exakt", num="8 Tage")
for i in range(8):
    xx = X + 150 + (i % 4) * 190; yy = Y - 200 + (i // 4) * 230
    b.s(t + i * 0.18, 0.15, rect(xx - 80, yy - 90, 160, 180), INK, 5); paprika(t + i * 0.18 + 0.1, xx, yy, 0.45)
label(b, t + 1.6, "8 Tage probieren", X + 430, Y + 350, 64, RED)
motion(8, "Danach mochten sie", "flow", {"label": "WARDLE U. A. 2003", "nodes": [{"icon": "doc", "label": "roter Paprika: neu"}, {"icon": "clock", "label": "8 Tage probiert"}, {"icon": "happy", "label": "mehr gemocht"}], "packet": "doc"}, 4.8,
       "Gedankenwolken-Ablauf: ROTER PAPRIKA NEU → 8 TAGE PROBIERT → MEHR GEMOCHT (Wardle u. a. 2003)", ("erklaerung",), "exakt", num="2003, 8 Tage")
t = S(8, "Das gilt nicht", "Live-Strich", "Kamera fährt: drei neue Dinge – Noten (Album), eine Figur (Kollegin), Häuser (Stadt)", ("geschehen",), "schema")
X, Y = pan(8, 2, t)
notes(b, A(8, "Album"), X - 700, Y - 150, 3, INK); fig(A(8, "Kollegin"), X, Y + 150, 0.7, face="happy")
tt = A(8, "Stadt"); building(b, tt, X + 620, Y + 260)
t = S(8, "Beim ersten Mal", "Pose wechselt", "Die Hauptfigur schaut skeptisch: 1. MAL – FREMD", ("gefuehl",), "schema")
fig(t, X - 450, Y + 470, 0.8, hero=True, face="worried"); label(b, t + 0.2, "1. Mal: fremd", X - 450, Y + 100, 60, GREY)
t = S(8, "Gib ihm ein", "Live-Strich", "Ein roter Kreispfeil um die drei Dinge: EIN PAAR RUNDEN", ("erklaerung",), "schema")
b.s(t, 0.8, circle(X, Y + 20, 820, ry=330, turns=0.9), RED, 6); label(b, t + 0.6, "ein paar Runden", X, Y - 400, 70, RED)
t = S(8, "Zweitens: Wenn", "Schlüsselwort erscheint", "Kamera fährt: 2. – groß in Handschrift", ("erklaerung",), "schema")
X, Y = pan(8, 3, t)
b.txt(t, 0.3, "2.", X - 750, Y - 300, 140, RED)
t = S(8, "Weiß ich das", "Schlüsselwort erscheint", "WEISS ICH DAS – ODER KENNE ICH ES NUR? wird geschrieben und unterstrichen", ("erklaerung",), "schema")
schluesselwort(b, t, X, Y - 300, "Weiß ich das – oder kenne ich es nur?", 80, INK)
t = S(8, "Das fühlt sich", "Zwei Wege", "Darunter zwei Kästen: WISSEN und KENNEN – fühlt sich gleich an, ist nicht dasselbe", ("vergleich",), "schema")
zwei_wege(b, t, X, Y + 150, "wissen", "kennen", 500, 80)
label(b, A(8, "nicht dasselbe"), "nicht dasselbe!", X, Y + 470, 64, RED)
motion(8, "Gerade bei Nachrichten", "phone", {"label": "BEVOR DU TEILST", "app": "NACHRICHTEN", "messages": [["Schon 5x gelesen …", False], ["Und die Quelle?", True]]}, 4.6,
       "Gezeichnetes Handy: SCHON 5x GELESEN … – Antwort UND DIE QUELLE?", ("geschehen",), "schema")
t = S(8, "bevor du sie", "Live-Strich", "Auf dem Board: eine rote Lupe über dem Wort QUELLE", ("erklaerung",), "schema")
label(b, t, "Quelle", X + 600, Y + 160, 70, INK); lupe(t + 0.3, X + 600, Y + 140, 1.3)
t = S(8, "Drittens", "Schlüsselwort erscheint", "Kamera fährt: 3. IRGENDWIE – groß und rot unterstrichen", ("erklaerung",), "schema")
X, Y = pan(8, 4, t)
b.txt(t, 0.3, "3.", X - 750, Y - 300, 140, RED); schluesselwort(b, A(8, "irgendwie"), X, Y - 300, "„irgendwie“", 130, INK)
t = S(8, "Wenn dir eine Marke", "Live-Strich", "Drei Dinge entstehen: eine Einkaufstüte ohne Logo, ein Mensch, eine Glühbirne (Idee)", ("geschehen",), "schema")
tuete(A(8, "Marke"), X - 600, Y + 100); fig(A(8, "Mensch"), X, Y + 300, 0.7); bulb(b, A(8, "Idee"), X + 600, Y + 80, INK)
t = S(8, "dann frag dich", "Schlüsselwort erscheint", "Darüber: WARUM? in Rot", ("erklaerung",), "schema")
label(b, t, "warum?", X, Y - 120, 90, RED)
t = S(8, "Vielleicht ist sie", "Zwei Wege", "Kamera fährt: links WIRKLICH GUT mit Haken, rechts NUR OFT GESEHEN mit Auge", ("vergleich",), "schema")
X, Y = pan(8, 5, t)
zwei_wege(b, t, X, Y + 50, "wirklich gut?", "nur oft gesehen?", 600, 70)
check(b, t + 0.5, X - 450, Y + 150, 1.5, INK); eye(b, A(8, "nur oft gesehen"), X + 450, Y + 150, 1.6, RED)
t = S(8, "Viele Werbekampagnen", "Live-Strich", "Kamera fährt: dreimal dasselbe Plakat WERBUNG nebeneinander", ("geschehen",), "schema")
X, Y = pan(8, 6, t)
for i in range(3): plakat(t + i * 0.35, X - 600 + i * 600, Y - 100)
label(b, t + 1.3, "Wiederholung", X, Y + 330, 80, RED)
t = S(8, "Du musst den", "Innerer Regler", "Kamera fährt: ein Regler mit AUS-Stellung – die Nadel bleibt in der Mitte: ABSCHALTEN GEHT NICHT", ("gefuehl",), "schema")
X, Y = pan(8, 7, t)
dial(b, t, X - 400, Y, "aus  ·  an"); dial_needle(b, X - 400, Y, [(t + 0.2, 0.5), (t + 0.8, 0.1), (t + 1.6, 0.5)], t + 0.2)
label(b, A(8, "Das kann niemand"), "abschalten? geht nicht", X - 400, Y + 300, 56, GREY)
t = S(8, "Aber wenn du ihn", "Schlüsselwort erscheint", "Rechts: ein großes Auge, darunter BEMERKEN in Rot", ("erklaerung",), "schema")
eye(b, t, X + 450, Y - 100, 2.0, INK); schluesselwort(b, A(8, "bemerken"), X + 450, Y + 200, "bemerken", 110, RED)

# ===================== K9 Schluss =====================
t = S(9, "Erinnerst du dich", "Live-Strich", "Rückkehr zum Hook: das Kofferradio vom Anfang, Noten fliegen heraus", ("geschehen",), "schema", "antwort:lied")
X, Y = pan(9, 0, t)
radio(t, X - 300, Y + 80, 1.1); klang(t + 0.8, X - 170, Y - 260, 3)
t = S(9, "Es ist nicht besser", "Mythos durchstreichen", "Daneben: BESSER GEWORDEN wird rot durchgestrichen, darunter NUR ÖFTER BEGEGNET", ("erklaerung",), "schema", "antwort:kopf")
streich(t, X + 450, Y - 200, "besser geworden", 70, t + 0.9)
label(b, A(9, "Du bist ihm"), "nur öfter begegnet", X + 450, Y - 50, 70, RED)
motion(9, "Und das ist kein", "flow", {"label": "DAS MUSTER", "nodes": [{"icon": "eye", "label": "oft gesehen"}, {"icon": "brain", "label": "vertraut, leicht"}, {"icon": "heart", "label": "mag ich, halt ich für wahr"}], "packet": "doc"}, 4.8,
       "Gedankenwolken-Ablauf: OFT GESEHEN → VERTRAUT, LEICHT → MAG ICH, HALT ICH FÜR WAHR", ("erklaerung",), "schema")
t = S(9, "Nur manchmal führt", "Zwei Wege", "Kamera fährt: zwei Wege – HILFT MEISTENS (gerade), MANCHMAL IN DIE IRRE (verschlungen)", ("vergleich",), "schema")
X, Y = pan(9, 1, t)
zwei_wege(b, t - 1.5, X, Y + 50, "hilft meistens", "manchmal Irrweg", 600, 70)
b.s(t - 1.0, 0.5, line(X - 650, Y + 400, X - 250, Y - 100, n=8), INK, 8)
b.s(t, 0.8, poly(*[(X + 250 + i * 40, Y + 400 - i * 30 + 80 * math.sin(i * 1.2)) for i in range(12)], n=4), RED, 8)
t = S(9, "Jetzt bist du", "Mitmach-Test", "Kamera fährt: ein großes Kommentarfeld wird gezeichnet, darin die Frage", ("geschehen",), "schema")
X, Y = pan(9, 2, t)
comment_box(b, t, X, Y - 80)
label(b, A(9, "Welches Lied"), "Welches Lied, Essen,", X, Y - 140, 48, INK); label(b, A(9, "welchen Menschen"), "welcher Mensch –", X, Y - 92, 48, INK)
label(b, A(9, "erst beim"), "erst beim 3. oder 10. Mal?", X, Y - 40, 48, RED)
t = S(9, "Schreib es in", "Pose wechselt", "Die Hauptfigur tippt auf einem Handy: IN DIE KOMMENTARE", ("geschehen",), "schema")
fig(t, X - 600, Y + 470, 0.9, hero=True, face="happy"); handy(t + 0.3, X - 420, Y + 220, 0.8); label(b, t + 0.4, "in die Kommentare", X + 250, Y + 300, 66, INK)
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

# ---------- Zusatz-Einstellungen in langen Sätzen (Bild-Drehbuch: max. 6 s ohne neues Ereignis) ----------
def PX(k, p): return v.P(k, p)
X, Y = PX(2, 0); t = S(2, "Kunst-Wilson zeigen", "Live-Strich", "Unter der Karteikarte schreiben sich die Namen WILLIAM KUNST-WILSON & ROBERT ZAJONC", ("person",), "schema")
label(b, t, "William Kunst-Wilson & Robert Zajonc", X - 350, Y + 380, 50, GREY)
X, Y = PX(3, 1); S(3, "wie andere", "Live-Strich", "Rechts entsteht ein Foto-Rahmen mit dem Gesicht: so sehen dich andere", ("vergleich",), "schema")
X, Y = PX(3, 2); t = S(3, "University of Wisconsin", "Live-Strich", "Unter der Ortsmarke: UNIV. OF WISCONSIN–MILWAUKEE", ("ort",), "exakt")
label(b, t, "Univ. of Wisconsin–Milwaukee", X - 350, Y + 330, 46, GREY)
X, Y = PX(3, 5); t = S(3, "denkst, irgendwas", "Pose wechselt", "Auf dem Board: die Hauptfigur hält ein Foto von sich und schaut skeptisch", ("gefuehl",), "schema")
fig(t, X + 680, Y + 470, 0.7, hero=True, face="worried"); foto(t + 0.3, X + 830, Y + 160, 0.45, face="neutral")
X, Y = PX(4, 5); t = S(4, "desto sympathischer", "Live-Strich", "Über der höchsten Säule: SYMPATHISCHER & ATTRAKTIVER in Rot", ("erklaerung",), "schema")
label(b, t, "sympathischer & attraktiver", X - 50, Y - 420, 60, RED)
X, Y = PX(4, 6); t = S(4, "Wohnsiedlung", "Live-Strich", "Rechts unten: eine lange Baracke mit vielen Türen – WOHNSIEDLUNG", ("ort",), "exakt")
b.many(t, 0.6, [rect(X + 150, Y + 20, 650, 180)] + [rect(X + 190 + i * 125, Y + 90, 60, 110) for i in range(5)], INK, 6)
label(b, t + 0.5, "Wohnsiedlung", X + 475, Y - 20, 54, GREY)
X, Y = PX(6, 0); t = S(6, "Lynn Hasher", "Live-Strich", "Unter der Karte: LYNN HASHER & TEAM, kleine Figuren daneben", ("person",), "schema")
label(b, t, "Lynn Hasher & Team", X - 350, Y + 380, 54, GREY)
X, Y = PX(9, 2); t = S(9, "welches Essen", "Live-Strich", "Im Kommentarfeld-Rand: ein kleiner roter Paprika (Essen)", ("geschehen",), "schema")
paprika(t, X - 520, Y - 350, 0.5)
t = S(9, "Menschen hast", "Live-Strich", "Rechts am Kommentarfeld: eine kleine Figur (Mensch) mit Herz", ("geschehen",), "schema")
fig(t, X + 520, Y - 220, 0.4, face="happy"); heart(b, t + 0.3, X + 600, Y - 380, 1.5)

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
