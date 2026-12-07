#!/usr/bin/env python3
# Paneles dark osc[AV]lab para vinilo: una tira 1:1 en mm.
# Salidas: tira-impresion.svg (arte con sangrado), tira-corte.svg (CutContour), tira-completa.svg (las dos capas)
import math, json, sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
H = 128.5            # alto eurorack 3U
BLEED = 2.0          # sangrado del arte
GAP = 6.0            # separación entre placas en la tira
MARGIN = 6.0
TOL = 0.4            # holgura de los agujeros

INK, INK2, LINE, PAPER, MUTE = "#0D0D0C", "#171715", "#3A3833", "#F4F1EA", "#8F8A80"
TURQ, TURQD, TURQS = "#00B3A4", "#007A6F", "#A8E6DF"
SEC = {  # colores de sección (Neutron y donde haga falta)
    "osc": "#00B3A4", "vcf": "#F2A541", "lfo": "#A98BFF", "env": "#7BD389",
    "fx": "#FF6B5A", "vca": "#5AB0FF", "mod": "#E8D44D", "util": "#8F8A80", "midi": "#F4F1EA",
}
TAPE = {"w": (PAPER, INK), "t": (TURQ, INK), "ts": (TURQS, INK)}
FONT_D = "Chakra Petch"
FONT_T = "IBM Plex Sans"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class P:
    """Una placa: arte + agujeros en mm locales."""
    def __init__(self, name, w):
        self.name, self.w, self.art, self.holes, self.top = name, w, [], [], []

    # ---------------- primitivas
    def a(self, s): self.art.append(s)
    def t_(self, s): self.top.append(s)

    def text(self, x, y, s, fs=2.3, fill=PAPER, anchor="middle", weight=600, font=FONT_D, ls=0.15, top=False, rot=0):
        tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ""
        el = (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{font}" font-weight="{weight}" font-size="{fs}" '
              f'letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}"{tr}>{esc(s)}</text>')
        (self.t_ if top else self.a)(el)

    def hole_c(self, x, y, d):
        self.holes.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{(d + TOL) / 2:.2f}"/>')

    def hole_r(self, x, y, w, h, rx=0.6):
        w, h = w + TOL, h + TOL
        self.holes.append(f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}"/>')

    def screw(self, x, y):
        # agujero de montaje alargado (como el riel), cubre tornillos de 3 mm
        self.holes.append(f'<rect x="{x - 3.0:.2f}" y="{y - 1.75:.2f}" width="6.0" height="3.5" rx="1.75"/>')

    # ---------------- controles
    def knob(self, x, y, label=None, ly=None, col=PAPER, r=6.0, hole=7.0, ticks=11, lfs=2.2):
        # escala de 300° con marcas + anillo; el pote queda en el centro
        R = r + 1.6
        for i in range(ticks):
            ang = math.radians(120 + i * 300 / (ticks - 1))
            x1, y1 = x + R * math.cos(ang), y + R * math.sin(ang)
            x2, y2 = x + (R + (1.3 if i in (0, ticks - 1, ticks // 2) else 0.8)) * math.cos(ang), y + (R + (1.3 if i in (0, ticks - 1, ticks // 2) else 0.8)) * math.sin(ang)
            self.a(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" stroke-width="0.35" stroke-linecap="round"/>')
        self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{INK2}" stroke="{LINE}" stroke-width="0.3"/>')
        self.hole_c(x, y, hole)
        if label:
            self.text(x, ly if ly is not None else y + r + 4.6, label, lfs, col)

    def jack(self, x, y, label=None, ly=None, col=PAPER, out=False, lfs=2.0, hole=6.0, ring=4.3, chip=False):
        if out:
            self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{ring:.2f}" fill="{col}"/>')
            self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{ring - 0.9:.2f}" fill="{INK}"/>')
        else:
            self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{ring:.2f}" fill="none" stroke="{col}" stroke-width="0.55"/>')
        self.hole_c(x, y, hole)
        if label:
            yy = ly if ly is not None else y + ring + 2.6
            if chip:
                w = max(4.0, len(label) * lfs * 0.56 + 1.6)
                if out:
                    self.a(f'<rect x="{x - w / 2:.2f}" y="{yy - lfs * 0.95:.2f}" width="{w:.2f}" height="{lfs * 1.3:.2f}" rx="0.5" fill="{col}"/>')
                    self.text(x, yy, label, lfs, INK, weight=700)
                else:
                    self.text(x, yy, label, lfs, col, weight=700)
            else:
                self.text(x, yy, label, lfs, col)

    def led(self, x, y, col=PAPER, d=3.0):
        self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{d / 2 + 0.7:.2f}" fill="none" stroke="{col}" stroke-width="0.3" opacity="0.8"/>')
        self.hole_c(x, y, d)

    def btn_sq(self, x, y, s=8.2, label=None, ly=None, col=PAPER, lfs=2.1):
        self.a(f'<rect x="{x - s / 2 - 0.8:.2f}" y="{y - s / 2 - 0.8:.2f}" width="{s + 1.6:.2f}" height="{s + 1.6:.2f}" rx="1.2" fill="none" stroke="{col}" stroke-width="0.4"/>')
        self.hole_r(x, y, s, s, 0.8)
        if label:
            self.text(x, ly if ly is not None else y + s / 2 + 3.4, label, lfs, col)

    def btn_c(self, x, y, d, label=None, ly=None, col=PAPER, lfs=2.1, ring=True):
        if ring:
            self.a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{d / 2 + 0.9:.2f}" fill="none" stroke="{col}" stroke-width="0.4"/>')
        self.hole_c(x, y, d)
        if label:
            self.text(x, ly if ly is not None else y + d / 2 + 3.3, label, lfs, col)

    def window(self, x0, y0, x1, y1, col=LINE):
        self.a(f'<rect x="{x0 - 0.8:.2f}" y="{y0 - 0.8:.2f}" width="{x1 - x0 + 1.6:.2f}" height="{y1 - y0 + 1.6:.2f}" rx="0.8" fill="none" stroke="{col}" stroke-width="0.35"/>')
        self.holes.append(f'<rect x="{x0 - TOL / 2:.2f}" y="{y0 - TOL / 2:.2f}" width="{x1 - x0 + TOL:.2f}" height="{y1 - y0 + TOL:.2f}" rx="0.4"/>')

    def frame(self, x0, y0, x1, y1, col, title=None, tx=None, ty=None, tfs=2.4):
        self.a(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="1.6" fill="{col}" fill-opacity="0.07" stroke="{col}" stroke-width="0.4"/>')
        if title:
            tx = tx if tx is not None else x0 + 2.0
            ty = ty if ty is not None else y0
            w = len(title) * tfs * 0.62 + 2.4
            self.a(f'<rect x="{tx:.2f}" y="{ty - tfs * 0.7:.2f}" width="{w:.2f}" height="{tfs * 1.4:.2f}" rx="0.5" fill="{col}"/>')
            self.text(tx + w / 2, ty + tfs * 0.36, title, tfs, INK, weight=700, ls=0.25)

    def tape(self, x, y, s, kind="w", fs=2.2, rot=None):
        fill, ink = TAPE[kind]
        w, h = len(s) * fs * 0.6 + 2.0, fs + 1.4
        k = len(self.top)
        rot = rot if rot is not None else ((k * 37) % 5 - 2) * 0.6
        self.t_(f'<g transform="rotate({rot:.2f} {x:.2f} {y:.2f})">'
                f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.25" fill="{fill}"/>'
                f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="0.35" fill="#000" opacity="0.12"/>'
                f'<text x="{x:.2f}" y="{y + fs * 0.36:.2f}" font-family="{FONT_T}" font-weight="700" font-size="{fs}" fill="{ink}" text-anchor="middle">{esc(s)}</text></g>')

    def zcaron(self, x, y, fs, kind="w"):
        # la cinta de firma «ž»
        fill, ink = TAPE[kind]
        w, h = fs * 0.85 + 1.6, fs * 1.25 + 1.0
        self.t_(f'<g transform="rotate(-2.5 {x:.2f} {y:.2f})"><rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.25" fill="{fill}"/>'
                f'<text x="{x:.2f}" y="{y + fs * 0.36:.2f}" font-family="{FONT_T}" font-weight="700" font-size="{fs}" fill="{ink}" text-anchor="middle">ž</text></g>')

    def base(self):
        return f'<rect x="{-BLEED}" y="{-BLEED}" width="{self.w + 2 * BLEED:.2f}" height="{H + 2 * BLEED:.2f}" fill="{INK}"/>'

    def mark(self, x, y):
        # firma osc[AV]lab pequeña
        self.text(x, y, "osc[AV]lab", 1.9, MUTE, weight=500, ls=0.2)


# ====================================================================== NEUTRON 80 HP
def neutron():
    p = P("Neutron", 406.0)
    C = SEC
    # secciones (fondo y título arriba)
    p.frame(2.0, 21.5, 94.8, 126.5, C["osc"], "OSC 1 · OSC 2", ty=21.5)
    p.frame(95.6, 3.0, 127.5, 126.5, C["vcf"], "VCF", ty=3.0)
    p.frame(128.5, 3.0, 181.0, 62.0, C["lfo"], "LFO", ty=3.0)
    p.frame(128.5, 63.0, 153.5, 126.5, C["vca"], "MIX", ty=63.0)
    p.frame(154.5, 63.0, 257.5, 94.0, C["env"], "ENVELOPE 1", ty=63.0)
    p.frame(154.5, 95.0, 257.5, 126.5, C["env"], "ENVELOPE 2", ty=95.0)
    p.frame(182.0, 3.0, 257.5, 31.5, C["fx"], "DELAY", ty=3.0)
    p.frame(182.0, 32.5, 257.5, 62.0, C["fx"], "OVERDRIVE", ty=32.5)
    p.frame(258.5, 3.0, 307.0, 31.5, C["vca"], "OUTPUT", ty=3.0)
    p.frame(258.5, 32.5, 307.0, 62.0, C["mod"], "SAMPLE & HOLD", ty=32.5)
    p.frame(258.5, 63.0, 307.0, 94.0, C["mod"], "SLEW", ty=63.0)
    p.frame(258.5, 95.0, 307.0, 126.5, C["mod"], "ATTENUATORS", ty=95.0)
    # logo
    p.text(5.0, 12.5, "neutron", 7.2, PAPER, anchor="start", weight=500, ls=0.6)
    p.text(5.2, 17.6, "osc[AV]lab · analog synthesizer", 2.0, TURQ, anchor="start", weight=600, ls=0.3)
    p.text(94.5, 8.0, "G = VCF MODE mantenido", 1.8, MUTE, anchor="end", weight=500)
    p.text(94.5, 11.0, "OSC SYNC + RANGE = qué sale por ASSIGN", 1.8, MUTE, anchor="end", weight=500)
    p.text(94.5, 14.0, "KEY SYNC + RANGE = modo LFO (6 = DIGI)", 1.8, MUTE, anchor="end", weight=500)
    p.text(94.5, 17.0, "PARAPHONIC + guardar = P+", 1.8, MUTE, anchor="end", weight=500)
    o = C["osc"]
    p.knob(19.4, 38.6, "TUNE", 55.0, o, r=10.5)
    p.knob(51.2, 27.6, "OSC MIX", 37.8, o, r=5.6)
    p.knob(71.9, 39.6, "TUNE", 55.0, o, r=10.5)
    p.text(51.0, 50.0, "OCTAVE", 2.2, o, weight=700)
    for (x, y), n in zip([(44.4, 55.9), (57.1, 55.9), (44.4, 63.8), (57.1, 63.8), (44.4, 71.5), (57.1, 71.5)], [8, 8, 16, 16, 32, 32]):
        p.led(x, y, o)
    for y, n in [(55.9, "8"), (63.8, "16"), (71.5, "32")]:
        p.text(50.75, y + 0.8, n, 2.2, PAPER)
    p.btn_sq(42.5, 82.1, label="RANGE", ly=76.2, col=o)
    p.btn_sq(57.5, 82.1, label="RANGE", ly=76.2, col=o)
    p.knob(20.6, 76.4, "SHAPE", 86.8, o)
    p.knob(73.1, 76.4, "SHAPE", 86.8, o)
    waves = ["⊓", "⊓", "/|", "/\\", "~"]
    for i, y in enumerate([63.5, 71.0, 78.8, 86.5, 94.4]):
        p.led(13.1, y, o); p.led(87.5, y, o)
    for i, s in enumerate(["SQR", "PUL", "SAW", "TRI", "SIN"]):
        y = [63.5, 71.0, 78.8, 86.5, 94.4][i]
        p.text(7.2, y + 0.7, s, 1.7, MUTE, weight=600)
        p.text(93.4, y + 0.7, s, 1.7, MUTE, weight=600)
    p.btn_sq(49.6, 97.5, label="OSC SYNC", ly=104.3, col=o)
    p.btn_sq(49.4, 111.6, label="PARAPHONIC", ly=118.4, col=o)
    p.knob(18.8, 107.6, "WIDTH", 122.8, o)
    p.knob(71.0, 107.6, "WIDTH", 122.8, o)
    # VCF
    v = C["vcf"]
    p.btn_sq(99.6, 13.4, s=6.6, label="MODE", ly=20.2, col=v, lfs=1.9)
    for y, s in [(25.5, "LP"), (31.7, "BP"), (37.9, "HP")]:
        p.led(99.6, y, v)
    p.knob(114.3, 16.0, "FREQ", 27.0, v)
    p.knob(114.3, 45.8, "RESO", 56.8, v)
    p.btn_sq(114.6, 65.0, s=6.6, label="KEY TRK", ly=71.6, col=v, lfs=1.8)
    p.knob(114.3, 82.0, "MOD DEPTH", 93.0, v)
    p.knob(114.3, 107.6, "ENV DEPTH", 118.6, v)
    # MIX
    m = C["vca"]
    p.knob(141.0, 76.4, "NOISE", 87.4, m)
    p.knob(141.0, 107.6, "VCA BIAS", 118.6, m)
    # LFO
    l = C["lfo"]
    p.btn_sq(141.6, 15.0, s=6.6, label="KEY SYNC", ly=21.8, col=l, lfs=1.9)
    p.led(154.1, 14.0, l)
    p.knob(167.0, 16.0, "RATE", 27.0, l)
    p.knob(154.6, 43.0, None, None, l, r=7.0)
    p.text(154.6, 59.6, "SHAPE", 2.2, l)
    for x, y in [(154.0, 32.3), (141.9, 41.6), (166.3, 41.6), (146.5, 55.4), (161.8, 55.4)]:
        p.led(x, y, l)
    # ENV
    e = C["env"]
    for (x, n) in [(166.8, "A"), (192.4, "D"), (220.2, "S"), (245.6, "R")]:
        p.knob(x, 77.0, n, 88.6, e)
        p.knob(x, 108.6, n, 120.2, e)
    # DELAY / OD
    f = C["fx"]
    for x, n in [(192.4, "TIME"), (220.2, "REPEATS"), (245.6, "MIX")]:
        p.knob(x, 15.6, n, 26.6, f)
    for x, n in [(192.4, "DRIVE"), (220.2, "TONE"), (245.6, "LEVEL")]:
        p.knob(x, 45.6, n, 56.6, f)
    p.led(204.6, 43.3, f)
    # OUTPUT / S&H / SLEW / ATT
    p.knob(271.5, 15.6, "VOLUME", 26.6, m); p.led(281.0, 13.8, m)
    p.hole_c(293.8, 18.8, 15.4)
    p.a(f'<circle cx="293.8" cy="18.8" r="8.9" fill="none" stroke="{m}" stroke-width="0.45"/>')
    p.text(293.8, 30.0, "MIDI IN", 2.0, m)
    d = C["mod"]
    p.knob(271.5, 45.6, "RATE", 56.6, d); p.led(281.0, 43.1, d); p.knob(298.3, 45.6, "GLIDE", 56.6, d)
    p.knob(271.5, 77.0, "SLEW", 88.6, d); p.knob(298.3, 77.0, "PORTA", 88.6, d)
    p.knob(271.5, 108.6, "1", 120.2, d); p.knob(298.3, 108.6, "2", 120.2, d)
    # patchbay
    cols = [315.0, 328.9, 343.0, 357.1, 371.2, 385.3, 399.4]
    rows = [18.1, 31.3, 44.4, 57.5, 71.0, 84.4, 97.8, 111.2]
    P_ = [
        [("OSC 1", "osc"), ("OSC 2", "osc"), ("OSC 1+2", "osc"), ("INV IN", "util"), ("OSC 1", "osc"), ("OSC 2", "osc"), ("OSC MIX", "osc")],
        [("SHAPE 1", "osc"), ("SHAPE 2", "osc"), ("PW 1", "osc"), ("PW 2", "osc"), ("VCF 1", "vcf"), ("VCF 2", "vcf"), ("DRIVE", "fx")],
        [("VCF IN", "vcf"), ("FREQ MOD", "vcf"), ("RES", "vcf"), ("OD IN", "fx"), ("VCA", "vca"), ("OUTPUT", "vca"), ("NOISE", "vca")],
        [("VCA IN", "vca"), ("VCA CV", "vca"), ("DELAY IN", "fx"), ("DLY TIME", "fx"), ("ENV 1", "env"), ("ENV 2", "env"), ("INVERT", "util")],
        [("E.GATE 1", "env"), ("E.GATE 2", "env"), ("S&H IN", "mod"), ("S&H CLK", "mod"), ("LFO", "lfo"), ("LFO UNI", "lfo"), ("S&H", "mod")],
        [("LFO RATE", "lfo"), ("LFO SHAPE", "lfo"), ("LFO TRIG", "lfo"), ("MULT", "util"), ("MULT 1", "util"), ("MULT 2", "util"), ("MIDI GATE", "midi")],
        [("ATT 1 IN", "mod"), ("ATT 1 CV", "mod"), ("ATT 2 IN", "mod"), ("SLEW IN", "mod"), ("ATT 1", "mod"), ("ATT 2", "mod"), ("SLEW", "mod")],
        [("SUM 1A", "util"), ("SUM 1B", "util"), ("SUM 2A", "util"), ("SUM 2B", "util"), ("SUM 1", "util"), ("SUM 2", "util"), ("ASSIGN", "midi")],
    ]
    p.a(f'<rect x="364.4" y="3.0" width="41.0" height="123.5" rx="1.6" fill="{PAPER}" fill-opacity="0.06" stroke="{LINE}" stroke-width="0.35"/>')
    p.text(309.0, 7.6, "IN", 2.4, PAPER, anchor="start", weight=700, ls=0.3)
    p.text(402.5, 7.6, "OUT", 2.4, PAPER, anchor="end", weight=700, ls=0.3)
    for r, y in enumerate(rows):
        for c, x in enumerate(cols):
            lab, sec = P_[r][c]
            p.jack(x, y, lab, y + 6.1, SEC[sec], out=c >= 4, lfs=1.75, ring=4.1, chip=True)
    # leyenda de colores
    lx = 309.0
    for k, n in [("osc", "OSC"), ("vcf", "VCF"), ("lfo", "LFO"), ("env", "ENV"), ("fx", "FX"), ("vca", "VCA"), ("mod", "MOD")]:
        p.a(f'<rect x="{lx:.2f}" y="122.2" width="2.2" height="2.2" rx="0.4" fill="{SEC[k]}"/>')
        p.text(lx + 2.8, 124.0, n, 1.6, MUTE, anchor="start", weight=600)
        lx += 8.0
    # tornillos (caja del Neutron)
    for x, y in [(8.1, 2.4), (162.1, 3.0), (247.8, 3.0), (401.9, 125.4), (247.5, 125.4), (160.0, 125.4), (3.8, 125.6)]:
        pass  # los tornillos del Neutron sujetan la placa: se recorta alrededor
    for x, y in [(8.1, 2.6), (162.1, 3.4), (247.8, 3.4), (160.0, 125.0), (247.5, 125.0), (401.9, 125.0)]:
        p.hole_c(x, y, 5.6)
    # ---- cintas
    p.tape(99.6, 46.0, "GEN", "w", fs=2.0)
    p.tape(103.4, 65.0, "G: MODO", "t", fs=1.9, rot=0)
    p.tape(141.6, 26.0, "G: PLAY", "t", fs=1.9)
    p.tape(42.5, 89.6, "G: ANT", "t", fs=1.9)
    p.tape(57.5, 89.6, "G: SIG", "t", fs=1.9)
    p.tape(37.6, 97.5, "G: ESCALA", "t", fs=1.9)
    p.tape(62.4, 97.5, "P+ GUARDAR", "ts", fs=1.9)
    p.tape(36.6, 111.6, "G: CONGELAR", "t", fs=1.9)
    p.tape(167.0, 31.4, "G: TURING", "t", fs=1.9)
    p.tape(170.0, 50.0, "G: LARGO", "t", fs=1.9)
    p.tape(298.3, 92.0, "G: BURST", "t", fs=1.9)
    p.tape(399.4, 116.7, "ASSIGN·CLK", "w", fs=1.7, rot=0)
    p.tape(371.2, 76.5, "LFO·DIGI14", "w", fs=1.7, rot=0)
    return p


# ====================================================================== JUST FRIENDS 14 HP
def jf():
    p = P("Just Friends", 70.8)
    p.text(35.4, 7.6, "JUST FRIENDS", 5.0, PAPER, weight=500, ls=0.5)
    p.knob(18.6, 20.0, "INTONE", 31.0, PAPER, r=6.4)
    p.knob(53.0, 25.0, "TIME", 41.5, PAPER, r=10.5)
    p.text(40.0, 34.5, "60s", 1.9, MUTE); p.text(65.0, 34.5, "60Hz", 1.9, MUTE)
    p.knob(10.8, 45.0, "RAMP", 56.0, PAPER, r=6.4)
    p.knob(37.0, 51.5, "FM", 62.5, TURQ, r=5.6)
    p.text(30.5, 44.0, "INTONE", 1.7, MUTE); p.text(44.0, 44.0, "LINEAR", 1.7, MUTE)
    p.knob(60.5, 63.5, "CURVE", 74.5, PAPER, r=6.4)
    p.hole_c(18.6, 65.5, 6.0); p.a(f'<circle cx="18.6" cy="65.5" r="3.9" fill="none" stroke="{PAPER}" stroke-width="0.4"/>')
    p.text(18.6, 60.3, "sound", 1.9, PAPER, weight=500); p.text(18.6, 71.6, "shape", 1.9, PAPER, weight=500)
    p.hole_c(5.5, 72.5, 6.0); p.a(f'<circle cx="5.5" cy="72.5" r="3.9" fill="none" stroke="{PAPER}" stroke-width="0.4"/>')
    p.text(5.5, 77.6, "MODE", 1.9, PAPER)
    p.text(9.5, 63.6, "transient", 1.6, MUTE, rot=-35); p.text(10.5, 66.4, "sustain", 1.6, MUTE, rot=-35); p.text(11.5, 69.0, "cycle", 1.6, MUTE, rot=-35)
    for x, y, n in [(30.3, 72.5, "FM"), (17.7, 78.5, "RAMP"), (41.3, 78.5, "V/8 TIME"), (7.4, 84.6, "RUN"), (29.3, 84.6, "INTONE"), (52.7, 84.6, "CURVE")]:
        p.jack(x, y, n, y + 6.9, PAPER, lfs=1.9)
    p.jack(64.3, 84.6, "MIX", 91.5, TURQ, out=True, lfs=1.9)
    xs = [7.2, 18.5, 29.9, 41.2, 52.6, 63.9]
    for i, x in enumerate(xs):
        p.jack(x, 97.5, None, None, PAPER)
        p.led(x, 105.4, TURQ)
        p.jack(x, 115.6, ["IDENTITY", "2N", "3N", "4N", "5N", "6N"][i], 122.4, TURQ, out=True, lfs=1.8)
    p.text(35.4, 109.7, "TRIGGERS ↑   ·   OUTS ↓", 1.5, MUTE)
    p.text(35.4, 127.0, "MANNEQUINS", 2.4, MUTE, weight=500, ls=0.5)
    for x, y in [(7.5, 3.0), (63.3, 3.0), (7.5, 125.5), (63.3, 125.5)]:
        p.screw(x, y)
    return p


# ====================================================================== BRAINŽ 16 HP
def brains():
    W = 80.9
    p = P("brainž", W)
    sx, sy = W / 300.0, H / 468.0
    X = lambda v: v * sx
    Y = lambda v: v * sy
    p.text(X(143), Y(30), "BRAIN", 4.6, PAPER, weight=700, ls=1.1)
    p.zcaron(X(181), Y(25.0), 4.4)
    p.mark(X(270), Y(150) + 1.4)
    # USB
    p.window(X(25), Y(48), X(55), Y(76)); p.text(X(40), Y(40), "USB", 1.9)
    # pantalla
    p.window(X(110), Y(43), X(190), Y(85))
    # iconos de modelos + leds
    p.text(X(73), Y(116), "A", 2.4, "#FF6B5A", weight=700); p.text(X(73), Y(145), "B", 2.4, TURQ, weight=700)
    for i in range(10):
        x = 88 + i * 13.7
        p.a(f'<rect x="{X(x - 6):.2f}" y="{Y(107):.2f}" width="{X(12):.2f}" height="{Y(11):.2f}" rx="0.4" fill="none" stroke="#FF6B5A" stroke-width="0.3"/>')
        p.a(f'<rect x="{X(x - 6):.2f}" y="{Y(137):.2f}" width="{X(12):.2f}" height="{Y(11):.2f}" rx="0.4" fill="none" stroke="{TURQ}" stroke-width="0.3"/>')
        p.led(X(x), Y(127), PAPER, d=2.0)
    # botones
    p.btn_c(X(40), Y(127), 8.0, None, None, PAPER)
    p.btn_c(X(259), Y(127), 8.0, None, None, PAPER)
    for x, y, n, ly in [(40, 196, "TIMBRE", 167), (259, 196, "MORPH", 167), (113, 244, "HARMONICS", 215), (186, 244, "FREQ", 215)]:
        p.knob(X(x), Y(y), n, Y(ly), PAPER, r=6.0)
    for x, y, n, ly in [(40, 261, "TIMBRE amt", 293), (259, 261, "MORPH amt", 293), (186, 309, "FM", 291)]:
        p.knob(X(x), Y(y), n, Y(ly), MUTE, r=2.9, hole=7.0, ticks=7, lfs=1.8)
    for x, y in [(40, 311), (259, 311), (113, 359), (186, 359)]:
        p.jack(X(x), Y(y), None, None, MUTE)
    p.jack(X(40), Y(359), None, None, TURQ, out=True)
    p.jack(X(259), Y(359), None, None, TURQ, out=True)
    for x, n in [(40, "MODEL"), (113, "V/OCT")]:
        p.jack(X(x), Y(407), n, Y(390), PAPER, lfs=1.9)
    for x in [186, 259]:
        p.jack(X(x), Y(407), None, None, PAPER)
    for y in [12, 454]:
        for x in [31, 268]:
            p.screw(X(x), Y(y))
    # cintas (las del manual)
    tw = [(40, 100, "SHIFT"), (259, 100, "MODEL·BANK"), (186, 389, "TRIG 1"), (259, 389, "TRIG 2"), (40, 343, "OUT V1"), (259, 343, "OUT V2"),
          (77, 311, "TIMB CV"), (222, 322, "MORPH CV"), (113, 337, "HARM CV"), (150, 362, "FM CV")]
    for x, y, s in tw:
        p.tape(X(x), Y(y), s, "w", fs=1.7)
    tt = [(40, 233, "SH: ATAQUE"), (113, 282, "SH: COLOR"), (186, 278, "SH: RANGO"), (259, 233, "SH: DECAY"), (40, 279, "SH: FUENTE V2"), (186, 336, "SH: MOD DEC"), (259, 279, "SH: INTERVALO")]
    for x, y, s in tt:
        p.tape(X(x), Y(y), s, "t", fs=1.5)
    for x, y, s in [(222, 300, "M: SC"), (80, 252, "M: REL")]:
        p.tape(X(x), Y(y), s, "ts", fs=1.5)
    return p


# ====================================================================== QUANTIŽER 10 HP
def quantizer():
    W = 50.5
    p = P("quantižer", W)
    sx, sy = W / 300.0, H / 750.0
    X = lambda v: v * sx
    Y = lambda v: v * sy
    p.text(X(120), Y(32), "Quanti", 4.2, PAPER, anchor="end", weight=500)
    p.zcaron(X(120) + 2.7, Y(25), 4.0)
    p.text(X(120) + 5.4, Y(32), "er", 4.2, PAPER, anchor="start", weight=500)
    p.mark(X(250), Y(46))
    for x, y, n, ly, col, out in [(45, 87, "NOTE CV", 58, PAPER, 0), (114, 87, "SCALE CV", 58, PAPER, 0), (36, 165, "1V/Oct OUT", 135, TURQ, 1),
                                  (114, 165, "RESET IN", 135, PAPER, 0), (77, 233, "CLOCK IN", 203, PAPER, 0)]:
        p.jack(X(x), Y(y), n, Y(ly), col, out=bool(out), lfs=1.7)
    bt = [("major", 25, 246, "Major", 228), ("minor", 131, 246, "Minor", 228), ("reset", 25, 289, "Reset", 273), ("record", 131, 289, "Record", 273),
          ("force", 25, 334, "Force 0V", 318), ("clear", 78, 355, "Clear", 341), ("s1", 175, 271, "S1", 255), ("s2", 175, 315, "S2", 299)]
    for _, x, y, n, ly in bt:
        p.btn_c(X(x), Y(y), 3.4, n, Y(ly), PAPER, lfs=1.6)
    for x, y in [(58, 284), (95, 284), (77, 321)]:
        p.led(X(x), Y(y), PAPER)
    p.btn_c(X(24), Y(377), 3.4, None, None, TURQ)
    p.text(X(40), Y(381), "KEYBOARD", 1.7, TURQ, anchor="start", weight=700)
    for y, n in [(413, "Keys"), (441, "Scale Edit"), (470, "Transpose"), (498, "Input Range")]:
        p.led(X(24), Y(y), TURQ); p.text(X(38), Y(y) + 0.6, n, 1.6, PAPER, anchor="start")
    p.btn_c(X(22), Y(535), 3.4, None, None, TURQ)
    p.text(X(38), Y(539), "SLIDER", 1.7, TURQ, anchor="start", weight=700)
    for y, n in [(571, "Notes"), (600, "Portamento"), (629, "Transpose"), (658, "Octave"), (687, "Input Range")]:
        p.led(X(24), Y(y), TURQ); p.text(X(38), Y(y) + 0.6, n, 1.6, PAPER, anchor="start")
    p.text(X(180), Y(60), "Octave", 1.7, PAPER)
    for n, y in zip([5, 4, 3, 2, 1], [84, 112, 148, 180, 210]):
        p.led(X(182), Y(y), PAPER); p.text(X(166), Y(y) + 0.6, str(n), 1.6, MUTE)
    # slider
    p.a(f'<rect x="{X(140):.2f}" y="{Y(360):.2f}" width="{X(30):.2f}" height="{Y(330):.2f}" rx="2.5" fill="none" stroke="{TURQ}" stroke-width="0.35"/>')
    p.holes.append(f'<rect x="{X(155) - 1.6:.2f}" y="{Y(368):.2f}" width="3.2" height="{Y(682) - Y(368):.2f}" rx="1.6"/>')
    KEYS = [("B", "Save"), ("Bb", "Load"), ("A", "Trig"), ("Ab", "KeyQ"), ("G", ""), ("Gb", "16th"), ("F", "DIN"), ("E", "DAW"), ("Eb", "Sync"), ("D", "+/-5v"), ("Db", "+5v"), ("C", "+10v")]
    KY = [82, 137, 190, 245, 299, 354, 409, 464, 519, 572, 628, 684]
    for (n, side), y in zip(KEYS, KY):
        negra = len(n) > 1
        p.a(f'<rect x="{X(205):.2f}" y="{Y(y - 22):.2f}" width="{X(92):.2f}" height="{Y(44):.2f}" rx="{Y(22):.2f}" fill="{TURQ if negra else "none"}" fill-opacity="{0.25 if negra else 0}" stroke="{TURQ}" stroke-width="0.3"/>')
        if side:
            p.text(X(197), Y(y) + 0.5, side, 1.5, MUTE, rot=-90)
        p.text(X(242), Y(y + 3), n, 1.7, PAPER, weight=700)
        p.led(X(223), Y(y), PAPER, d=3.0)
        p.btn_c(X(270), Y(y), 3.4, None, None, PAPER)
    for y in [18, 735]:
        p.screw(X(38), Y(y))
    # cintas
    for x, y, s in [(131, 306, "FRASES B"), (175, 334, "FRASES A"), (36, 303, "DESHACER"), (33, 350, "LIGA (KEYS)"), (95, 424, "PASO A PASO"), (100, 582, "PROB·PATRÓN"), (118, 698, "LARGO")]:
        p.tape(X(x), Y(y), s, "w", fs=1.5)
    p.tape(X(75), Y(394), "SIN LED = MODOS", "t", fs=1.5)
    for n, s in [("C", "CUANT+"), ("Db", "TURING"), ("D", "VARIAC"), ("Eb", "ARP"), ("E", "ARMON"), ("F", "MARKOV")]:
        y = KY[[k for k, _ in KEYS].index(n)]
        p.tape(X(246), Y(y + 15), s, "t", fs=1.4)
    p.text(X(150), Y(740), "TIPTOP audio", 1.8, MUTE, weight=500)
    return p


# ====================================================================== ORN8 12 HP
def orn8():
    W = 60.6
    p = P("ORN8", W)
    sx, sy = W / 300.0, H / 640.0
    X = lambda v: v * sx
    Y = lambda v: v * sy
    G = "#C9A24A"
    p.text(X(140), Y(36), "O_C", 4.6, PAPER, weight=700)
    p.text(X(178), Y(24), "T4.1", 1.8, G, weight=700)
    p.text(X(150), Y(53), "Phažerville O.R.N.8", 2.2, G, weight=700)
    p.window(X(60), Y(80), X(200), Y(156))
    for n, x, y in [("A", 34, 94), ("B", 226, 94), ("X", 30, 165), ("Y", 226, 167)]:
        p.btn_c(X(x), Y(y), 4.6, n, Y(y + 28), PAPER, lfs=2.0)
    p.btn_c(X(127), Y(214), 4.6, None, None, G)
    p.a(f'<path d="M{X(130):.2f} {Y(232):.2f} l-1.6 2.8 h1.2 l-0.8 2.4 l2.2 -3.4 h-1.2 l0.8 -1.8 z" fill="{G}"/>')
    p.knob(X(46), Y(236), None, None, G, r=5.6)
    p.knob(X(196), Y(236), None, None, G, r=5.6)
    p.jack(X(275), Y(80), "MIDI IN", Y(80) + 6.2, PAPER, lfs=1.5)
    p.jack(X(275), Y(142), "MIDI OUT", Y(142) + 6.2, PAPER, lfs=1.5)
    p.window(X(275) - 2.9, Y(226) - 5.6, X(275) + 2.9, Y(226) + 5.6, col=MUTE)
    p.text(X(275), Y(266), "USB HOST", 1.4, PAPER)
    p.text(X(140), Y(312), "CV IN", 2.2, PAPER, weight=700); p.text(X(276), Y(312), "TR IN", 2.0, PAPER, weight=700)
    p.text(X(130), Y(424), "CV OUT", 2.2, G, weight=700)
    for i, (x, y) in enumerate([(25, 344), (88, 344), (151, 344), (214, 344), (25, 392), (88, 392), (151, 392), (214, 392)]):
        p.jack(X(x), Y(y), None, None, PAPER)
    for i, y in enumerate([344, 392, 452, 500]):
        p.jack(X(276), Y(y), None, None, PAPER)
    for i, (x, y) in enumerate([(22, 452), (86, 452), (151, 452), (215, 452), (22, 500), (86, 500), (151, 500), (215, 500)]):
        p.jack(X(x), Y(y), None, None, G, out=True)
    for x, y, s_ in [(56, 347, "1/2"), (183, 347, "3/4"), (56, 395, "5/6"), (183, 395, "7/8"), (54, 455, "A/B"), (183, 455, "C/D"), (54, 503, "E/F"), (183, 503, "G/H")]:
        p.text(X(x), Y(y) + 0.3, s_, 1.6, G if y > 420 else PAPER, weight=700)
    p.text(X(128), Y(538), "AUDIO", 2.0, PAPER, weight=700)
    for x, l, gold in [(20, "IN", 0), (85, "OUT", 1), (150, "IN", 0), (215, "OUT", 1)]:
        p.jack(X(x), Y(566), l, Y(596), G if gold else PAPER, out=bool(gold), lfs=1.6, ring=3.4)
    p.text(X(52), Y(612), "L", 2.4, PAPER, weight=700); p.text(X(183), Y(612), "R", 2.4, PAPER, weight=700)
    p.window(X(278) - 1.8, Y(560) - 4.6, X(278) + 1.8, Y(560) + 4.6, col=MUTE)
    p.text(X(278), Y(605), "USB", 1.4, PAPER)
    for y in [14, 626]:
        for x in [36, 264]:
            p.screw(X(x), Y(y))
    # cintas
    for x, y, s in [(276, 372, "RELOJ"), (276, 420, "RESET"), (276, 480, "REMATE"), (276, 528, "ESTILO"), (214, 372, "PRESET"), (275, 284, "HUB A-D")]:
        p.tape(X(x), Y(y), s, "w", fs=1.5)
    for x, y, s in [(52, 546, "MEZCLA"), (183, 546, "MÁSTER")]:
        p.tape(X(x), Y(y), s, "w", fs=1.5)
    for x, y, s in [(275, 104, "LIVE·CH7"), (275, 166, "PAM·CYC·TT")]:
        p.tape(X(x), Y(y), s, "w", fs=1.3)
    for x, y, s in [(30, 140, "REM·ANT"), (226, 140, "RÁF·SIG"), (226, 66, "MANT: FILL"), (127, 270, "PRESET/GUARDA"), (46, 286, "MANT: NUEVO"), (196, 286, "MANT: MENÚ")]:
        p.tape(X(x), Y(y), s, "t", fs=1.5)
    for x, y, s in [(127, 186, "X+Y AUDIO"), (127, 66, "A+B RELOJ")]:
        p.tape(X(x), Y(y), s, "ts", fs=1.4)
    return p


# ====================================================================== PAMELA'Ž 8 HP + PEXP-1 4 HP
def pam():
    p = P("Pamela'ž", 40.3)
    p.text(4.0, 8.4, "Pamela'", 4.6, PAPER, anchor="start", weight=500)
    p.zcaron(21.9, 6.9, 4.4)
    p.text(25.0, 8.4, "NEW", 2.6, TURQ, anchor="start", weight=700)
    p.text(4.0, 12.4, "Workout", 2.6, PAPER, anchor="start", weight=500)
    p.mark(31.0, 12.4)
    for x, n in [(5.0, None), (15.1, None), (25.2, "CV 1"), (35.3, "CV 2")]:
        p.jack(x, 20.0, n, 26.6, PAPER, lfs=1.9)
    p.window(8.7, 33.3, 33.5, 40.5)
    p.a(f'<circle cx="32.0" cy="52.0" r="8.4" fill="none" stroke="{TURQ}" stroke-width="0.5"/>'); p.hole_c(32.0, 52.0, 7.0)
    p.text(3.0, 50.6, "Program", 2.6, PAPER, anchor="start", weight=600)
    p.btn_c(32.0, 69.0, 10.0, None, None, PAPER)
    p.text(3.0, 69.8, "Start / Stop", 2.4, PAPER, anchor="start", weight=600)
    p.a(f'<line x1="2.5" y1="75.4" x2="38.5" y2="75.4" stroke="{LINE}" stroke-width="0.35"/>')
    p.text(3.0, 79.6, "Outputs", 2.4, PAPER, anchor="start", weight=600)
    xs = [6.1, 16.2, 26.4, 36.3]
    for i, x in enumerate(xs):
        p.led(x, 82.6 + 0.4, TURQ); p.jack(x, 91.0, None, None, TURQ, out=True); p.text(x + 3.6, 86.6, str(i + 1), 1.9, PAPER)
        p.led(x, 99.2, TURQ); p.jack(x, 108.0, None, None, TURQ, out=True); p.text(x + 3.6, 103.0, str(i + 5), 1.9, PAPER)
    p.a(f'<line x1="2.5" y1="114.6" x2="38.5" y2="114.6" stroke="{LINE}" stroke-width="0.35"/>')
    p.screw(7.5, 3.0); p.screw(7.5, 125.5)
    # cintas
    p.tape(5.2, 26.2, "CLK·MIDI", "w", fs=1.45)
    p.tape(30.2, 30.0, "CV: PASA EL MÁX", "w", fs=1.45)
    p.tape(11.6, 55.0, "MANT: SET/VIEW", "t", fs=1.6)
    p.tape(11.0, 73.0, "+ENC: FASE 1", "t", fs=1.6)
    return p


def pexp():
    p = P("Pexp-1", 20.0)
    p.hole_c(10.4, 22.5, 15.4); p.a(f'<circle cx="10.4" cy="22.5" r="8.9" fill="none" stroke="{PAPER}" stroke-width="0.45"/>')
    p.text(10.0, 35.6, "Din Out", 2.2, PAPER, weight=500)
    p.hole_c(10.4, 49.0, 15.4); p.a(f'<circle cx="10.4" cy="49.0" r="8.9" fill="none" stroke="{PAPER}" stroke-width="0.45"/>')
    p.text(10.0, 61.8, "MIDI Out", 2.2, PAPER, weight=500)
    p.a(f'<line x1="1.5" y1="75.4" x2="18.5" y2="75.4" stroke="{LINE}" stroke-width="0.35"/>')
    p.text(2.0, 79.6, "Gates", 2.4, PAPER, anchor="start", weight=600)
    for x, a_, b_ in [(5.4, "x4", "x1"), (15.6, "x2", "/4")]:
        p.led(x, 83.0, TURQ); p.jack(x, 92.0, None, None, TURQ, out=True); p.text(x, 87.8 - 0.0, "", 1.6)
        p.led(x, 99.2, TURQ); p.jack(x, 108.5, None, None, TURQ, out=True)
        p.text(x + (3.3 if x < 10 else -3.3), 87.0, a_, 1.7, PAPER)
        p.text(x + (3.3 if x < 10 else -3.3), 103.2, b_, 1.7, PAPER)
    p.screw(7.5, 3.0); p.screw(7.5, 125.5)
    p.tape(10.0, 70.0, "EXP1-4 EN SET", "ts", fs=1.4)
    p.text(10.0, 122.0, "ALM", 2.2, MUTE, weight=700)
    return p


def pam_run_tape(p):
    # RUN > SET va debajo del jack Run, entre las otras dos
    pass


# ====================================================================== tira
def build(OUT, which):
    if which == "neutron":
        mods = [neutron()]
    else:
        mods = [jf(), brains(), quantizer(), orn8(), pam(), pexp()]
        # cintas que faltan en el Pam (después de construir, para no chocar)
        mods[4].tape(15.6, 26.2, "RUN>SET", "w", fs=1.45)
    os.makedirs(OUT, exist_ok=True)
    total = MARGIN * 2 + sum(m.w for m in mods) + GAP * (len(mods) - 1)
    TH = H + MARGIN * 2
    art, cut, x = [], [], MARGIN
    lay = []
    for m in mods:
        tr = f'translate({x:.2f} {MARGIN:.2f})'
        art.append(f'<g id="{esc(m.name)}" transform="{tr}">{m.base()}' + "".join(m.art) + "".join(m.top) + "</g>")
        cut.append(f'<g transform="{tr}"><rect x="0" y="0" width="{m.w:.2f}" height="{H}" rx="0.6"/>' + "".join(m.holes) + "</g>")
        lay.append({"name": m.name, "x": round(x, 2), "w": m.w})
        x += m.w + GAP
    fonts = (f'<style>@font-face{{font-family:"Chakra Petch";font-weight:500;src:url(fonts/ChakraPetch-Medium.ttf)}}'
             f'@font-face{{font-family:"Chakra Petch";font-weight:600;src:url(fonts/ChakraPetch-SemiBold.ttf)}}'
             f'@font-face{{font-family:"Chakra Petch";font-weight:700;src:url(fonts/ChakraPetch-Bold.ttf)}}'
             f'@font-face{{font-family:"IBM Plex Sans";font-weight:100 900;src:url(fonts/IBMPlexSans.ttf)}}</style>')
    head = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{total:.2f}mm" height="{TH:.2f}mm" viewBox="0 0 {total:.2f} {TH:.2f}">'
    cutg = f'<g id="CutContour" inkscape:groupmode="layer" inkscape:label="CutContour" fill="none" stroke="#FF00FF" stroke-width="0.25">' + "".join(cut) + "</g>"
    artg = f'<g id="Impresion" inkscape:groupmode="layer" inkscape:label="Impresion">' + "".join(art) + "</g>"
    open(os.path.join(OUT, "tira-impresion.svg"), "w").write(head + fonts + artg + "</svg>")
    open(os.path.join(OUT, "tira-corte.svg"), "w").write(head + cutg + "</svg>")
    open(os.path.join(OUT, "tira-completa.svg"), "w").write(head + fonts + artg + cutg + "</svg>")
    json.dump({"ancho_mm": round(total, 1), "alto_mm": TH, "placas": lay}, open(os.path.join(OUT, "tira.json"), "w"), ensure_ascii=False, indent=1)
    # una placa por archivo (para la prueba en papel)
    for m in mods:
        w, h = m.w + 2 * MARGIN, H + 2 * MARGIN
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{h:.2f}mm" viewBox="0 0 {w:.2f} {h:.2f}">' + fonts +
             f'<g transform="translate({MARGIN} {MARGIN})">{m.base()}' + "".join(m.art) + "".join(m.top) +
             f'<g fill="none" stroke="#FF00FF" stroke-width="0.25"><rect x="0" y="0" width="{m.w:.2f}" height="{H}" rx="0.6"/>' + "".join(m.holes) + "</g></g></svg>")
        fn = m.name.replace("'", "").replace("ž", "z").replace(" ", "-").lower()
        open(os.path.join(OUT, f"placa-{fn}.svg"), "w").write(s)
    print(json.dumps({"ancho_mm": round(total, 1), "alto_mm": TH}))


for w in ("neutron", "eurorack"):
    build(os.path.join(OUT, w), w)
