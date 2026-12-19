"""Figures for drawing-curves. Original code-drawn diagrams in Dan's visual style."""
import math
from dg import (D, PINK, PURPLE, BLUE, CYAN, LPINK, LBLUE, LCYAN, LGREEN, LRED,
                GREY, YELLOW, GREEN, ORANGE, WHITE, BLACK)

INK = BLACK
TEXT_SCALE = 1.5

import dg as _dg
_orig_text = _dg.D.text


def _scaled_text(self, x, y, t, size=14, *a, **k):
    return _orig_text(self, x, y, t, size * TEXT_SCALE, *a, **k)


_dg.D.text = _scaled_text


def bez(p0, p1, p2, p3, t):
    """point on a cubic at t"""
    u = 1 - t
    x = u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0]
    y = u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]
    return (x, y)


def quad(p0, p1, p2, t):
    u = 1 - t
    return (u*u*p0[0] + 2*u*t*p1[0] + t*t*p2[0], u*u*p0[1] + 2*u*t*p1[1] + t*t*p2[1])


def curve_pts(fn, n=120):
    return [fn(i / n) for i in range(n + 1)]


def polyline(s, pts, **kw):
    return s.poly(pts, **kw)


def handle(s, anchor, ctrl, r=7):
    """control point with the handle line back to its anchor"""
    s.line(anchor[0], anchor[1], ctrl[0], ctrl[1], dash="6 6")
    s.circle(ctrl[0], ctrl[1], r, fill=WHITE, stroke=INK, sw=2)


def anchor(s, p, r=7, fill=INK):
    s.circle(p[0], p[1], r, fill=fill, stroke=INK, sw=2)


def rounded_path(x, y, w, h, r, n=6):
    """svg path for a rounded rectangle corner, used for the arc diagrams"""
    return (f'M{x+r},{y} L{x+w-r},{y} A{r},{r} 0 0 1 {x+w},{y+r} '
            f'L{x+w},{y+h-r} A{r},{r} 0 0 1 {x+w-r},{y+h} '
            f'L{x+r},{y+h} A{r},{r} 0 0 1 {x},{y+h-r} '
            f'L{x},{y+r} A{r},{r} 0 0 1 {x+r},{y}')


def superellipse_pts(cx, cy, a, b, n, steps=180):
    pts = []
    for i in range(steps + 1):
        th = 2 * math.pi * i / steps
        c, s_ = math.cos(th), math.sin(th)
        x = cx + a * math.copysign(abs(c) ** (2.0 / n), c)
        y = cy + b * math.copysign(abs(s_) ** (2.0 / n), s_)
        pts.append((x, y))
    return pts


# ---------------------------------------------------------------- figures

def figs():
    f = {}

    # 1. hero: the pen tool, one cubic with its two handles
    d = D(2400, 900, 'hero')
    d.text(1200, 60, 'ONE CUBIC BEZIER, DRAWN WITH THE PEN TOOL')
    p0, p1, p2, p3 = (330, 700), (700, 120), (1600, 820), (2070, 250)
    handle(d, p0, p1); handle(d, p3, p2)
    polyline(d, curve_pts(lambda t: bez(p0, p1, p2, p3, t)), sw=5)
    anchor(d, p0); anchor(d, p3)
    d.circle(p1[0], p1[1], 11, fill=BLUE, stroke=INK, sw=2)
    d.circle(p2[0], p2[1], 11, fill=BLUE, stroke=INK, sw=2)
    d.text(p0[0] - 60, p0[1] + 40, 'P0', 20, anchor='end')
    d.text(p3[0] + 60, p3[1] + 40, 'P3', 20, anchor='start')
    d.text(p1[0], p1[1] - 40, 'P1', 20)
    d.text(p2[0], p2[1] + 56, 'P2', 20)
    d.text(1200, 850, 'THE CURVE STARTS AT P0, ENDS AT P3, AND NEVER TOUCHES P1 OR P2')
    f['hero'] = d

    # 2. the circle as a relationship between x and y
    d = D(2400, 780, 'circle')
    cx, cy, r = 480, 400, 220
    d.circle(cx, cy, r, fill=LPINK, stroke=INK, sw=2)
    d.line(cx - r - 40, cy, cx + r + 40, cy, dash='5 5')
    d.line(cx, cy - r - 40, cx, cy + r + 40, dash='5 5')
    d.line(cx, cy, cx + r * math.cos(-0.7), cy + r * math.sin(-0.7), sw=2)
    d.circle(cx, cy, 5, fill=INK)
    d.circle(cx + r * math.cos(-0.7), cy + r * math.sin(-0.7), 8, fill=WHITE, stroke=INK, sw=2)
    d.text(cx - 26, cy + 34, 'H,K', 18)
    d.text(cx + 130, cy - 96, 'R', 18)
    d.text(cx + r * math.cos(-0.7) + 40, cy + r * math.sin(-0.7) - 26, 'X,Y', 18, anchor='start')
    d.text(1150, 180, '(X - H)2 + (Y - K)2 = R2', 30, anchor='start')
    d.text(1150, 260, 'A CIRCLE IS EVERY POINT AT DISTANCE R FROM ITS CENTRE H,K.', 15, anchor='start')
    d.text(1150, 300, 'WE STORE THE DESCRIPTION, NOT THE PIXELS. THE COMPUTER', 15, anchor='start')
    d.text(1150, 340, 'RECREATES IT FOR ANY PARAMETERS WE HAND IT.', 15, anchor='start')
    d.table(1150, 420, [['RADIUS', 'WHAT IT GIVES YOU'],
                        ['0', 'A SHARP CORNER'],
                        ['8', 'A TIGHT CORNER'],
                        ['40', 'A PILLOW'],
                        ['90', 'A QUARTER CIRCLE']], [240, 620], rowh=54, size=14)
    f['circle'] = d

    # 3. rounding a rectangle: three radii
    d = D(2400, 760, 'radius')
    d.text(1200, 54, 'ONE RECTANGLE, THREE RADII')
    for i, (r, lab) in enumerate([(0, 'RADIUS 0'), (40, 'RADIUS 40'), (110, 'RADIUS 110')]):
        x = 190 + i * 760
        d.path(rounded_path(x, 190, 560, 420, r), fill=WHITE, stroke=INK, sw=3)
        d.text(x + 280, 680, lab, 17)
        d.line(x + 560, 190, x + 560 + 70, 190, arrow=True)
        d.line(x + 560, 190, x + 560, 190 + 70, arrow=True)
        d.text(x + 500, 168, 'R', 15)
    f['radius'] = d

    # 4. tangent points and the centre of the rounding circle
    d = D(2400, 800, 'tangent')
    d.text(1200, 54, 'THE CIRCLE IS TANGENT TO BOTH EDGES OF THE CORNER')
    P = (900, 620)
    d.line(300, P[1], 1500, P[1], sw=3)
    d.line(P[0], 620, P[0], 160, sw=3)
    r = 190
    C = (P[0] - r, P[1] - r)
    d.circle(C[0], C[1], r, fill=LPINK, stroke=INK, sw=2)
    T1 = (P[0] - r, P[1]); T2 = (P[0], P[1] - r)
    d.circle(T1[0], T1[1], 9, fill=CYAN, stroke=INK, sw=2)
    d.circle(T2[0], T2[1], 9, fill=CYAN, stroke=INK, sw=2)
    d.circle(C[0], C[1], 7, fill=INK)
    d.line(C[0], C[1], T1[0], T1[1], dash='6 6')
    d.line(C[0], C[1], T2[0], T2[1], dash='6 6')
    d.text(P[0] + 24, P[1] + 34, 'P', 20, anchor='start')
    d.text(T1[0], T1[1] + 44, 'T1', 18)
    d.text(T2[0] - 34, T2[1], 'T2', 18, anchor='end')
    d.text(C[0] - 20, C[1] + 6, 'C', 20, anchor='end')
    d.text(1650, 240, 'T1 AND T2 ARE WHERE THE CIRCLE TOUCHES THE EDGES.', 16, anchor='start')
    d.text(1650, 280, 'AT A TANGENT POINT THE RADIUS IS PERPENDICULAR', 16, anchor='start')
    d.text(1650, 320, 'TO THE EDGE, WHICH IS WHY THE ARC MEETS THE', 16, anchor='start')
    d.text(1650, 360, 'STRAIGHT LINE WITHOUT A KINK.', 16, anchor='start')
    d.text(1650, 450, 'C IS R INSIDE BOTH EDGES FROM P, SO IT SITS ON', 16, anchor='start')
    d.text(1650, 490, 'THE ANGLE BISECTOR OF THE CORNER.', 16, anchor='start')
    f['tangent'] = d

    # 5. d = r / tan(theta/2): the right angle and a wider corner
    d = D(2400, 820, 'distance')
    d.text(1200, 54, 'D = R / TAN(THETA / 2): HOW FAR BACK THE TANGENT POINT SITS')
    for i, (deg, label) in enumerate([(90, 'A RECTANGLE: THETA 90, D = R'), (55, 'A WIDER CORNER: THETA 55, D = 1.92R')]):
        ox = 240 + i * 1150
        P = (ox + 560, 640)
        th = math.radians(deg)
        L = 460
        d1 = (-1.0, 0.0)
        d2 = (-math.cos(th), -math.sin(th))
        d.line(P[0], P[1], P[0] + d1[0] * L, P[1] + d1[1] * L, sw=3)
        d.line(P[0], P[1], P[0] + d2[0] * L, P[1] + d2[1] * L, sw=3)
        r = 140
        dd = r / math.tan(th / 2)
        bis = ((d1[0] + d2[0]) / 2, (d1[1] + d2[1]) / 2)
        bn = math.hypot(*bis)
        bis = (bis[0] / bn, bis[1] / bn)
        cd = r / math.sin(th / 2)
        C = (P[0] + bis[0] * cd, P[1] + bis[1] * cd)
        d.circle(C[0], C[1], r, fill=LBLUE, stroke=INK, sw=2)
        T1 = (P[0] + d1[0] * dd, P[1] + d1[1] * dd)
        T2 = (P[0] + d2[0] * dd, P[1] + d2[1] * dd)
        d.circle(T1[0], T1[1], 8, fill=CYAN, stroke=INK, sw=2)
        d.circle(T2[0], T2[1], 8, fill=CYAN, stroke=INK, sw=2)
        d.circle(C[0], C[1], 6, fill=INK)
        d.line(C[0], C[1], T1[0], T1[1], dash='6 6')
        d.line(P[0] + d1[0] * dd, P[1] + 26, P[0], P[1] + 26, arrow=True, both=True)
        d.text(P[0] + d1[0] * dd / 2, P[1] + 60, 'D', 18)
        d.text(ox + 180, 750, label, 16)
        d.text(P[0] + 22, P[1] + 40, 'P', 18, anchor='start')
        d.text(C[0], C[1] - 18, 'C', 18)
    f['distance'] = d

    # 6. nested rounding: the inner radius has to give up the gap
    d = D(2400, 780, 'nested')
    d.text(1200, 54, 'NESTED CORNERS ONLY RUN PARALLEL IF R INNER = R OUTER - GAP')
    for i, (ri, ok, lab) in enumerate([(120, False, 'SAME RADIUS: THE CURVES PINCH'), (60, True, 'R INNER = 120 - 60: PARALLEL')]):
        x = 240 + i * 1200
        d.path(rounded_path(x, 170, 700, 440, 120), fill=WHITE, stroke=INK, sw=3)
        d.path(rounded_path(x + 60, 230, 580, 320, ri), fill=LGREEN if ok else LRED, stroke=INK, sw=2)
        d.text(x + 350, 690, lab, 15)
    f['nested'] = d

    # 7. ellipse corners: two radii
    d = D(2400, 760, 'ellipse')
    d.text(1200, 54, 'AN ELLIPSE CORNER HAS TWO RADII, RX AND RY')
    x, y, w, h = 260, 170, 820, 440
    d.rect(x, y, w, h, WHITE, INK, 3)
    rx, ry = 260, 110
    d.path(f'M{x+rx},{y} L{x+w-rx},{y} A{rx},{ry} 0 0 1 {x+w},{y+ry} '
           f'L{x+w},{y+h-ry} A{rx},{ry} 0 0 1 {x+w-rx},{y+h} '
           f'L{x+rx},{y+h} A{rx},{ry} 0 0 1 {x},{y+h-ry} '
           f'L{x},{y+ry} A{rx},{ry} 0 0 1 {x+rx},{y}', fill=LBLUE, stroke=INK, sw=3)
    d.line(x + w, y, x + w - rx, y, arrow=True, both=True)
    d.text(x + w - rx / 2, y - 22, 'RX', 17)
    d.line(x + w, y, x + w, y + ry, arrow=True, both=True)
    d.text(x + w + 46, y + ry / 2, 'RY', 17)
    d.text(1420, 240, 'EVERYTHING ELSE IS UNCHANGED. THE DISTANCE D IS', 16, anchor='start')
    d.text(1420, 280, 'COMPUTED SEPARATELY FOR EACH AXIS, SO THE ARC', 16, anchor='start')
    d.text(1420, 320, 'STILL MEETS BOTH EDGES TANGENTIALLY.', 16, anchor='start')
    d.text(1420, 410, 'CSS: BORDER-RADIUS: 260PX 110PX;', 16, anchor='start')
    f['ellipse'] = d

    # 8. the superellipse family
    d = D(2400, 900, 'superellipse')
    d.text(1200, 50, 'THE SAME CORNER AT SIX EXPONENTS')
    for i, n in enumerate([0.2, 0.5, 1, 2, 5, 10]):
        cx = 220 + (i % 3) * 760
        cy = 300 + (i // 3) * 420
        pts = superellipse_pts(cx, cy, 250, 150, n)
        d.poly(pts, fill=LPINK if n < 1 else LBLUE, stroke=INK, sw=3)
        d.text(cx, cy + 240, f'N = {n}', 20)
    f['superellipse'] = d

    # 9. lerp
    d = D(2400, 620, 'lerp')
    d.text(1200, 54, 'LINEAR INTERPOLATION: ONE NUMBER TELLS YOU WHERE YOU ARE')
    A, B = (300, 380), (2100, 380)
    d.line(A[0], A[1], B[0], B[1], sw=3)
    for t in [0, 0.25, 0.5, 0.75, 1]:
        x = A[0] + (B[0] - A[0]) * t
        d.circle(x, A[1], 11, fill=WHITE if 0 < t < 1 else INK, stroke=INK, sw=2)
        d.text(x, A[1] + 60, f'T {t}', 16)
    d.text(A[0] - 20, A[1] - 40, 'P0', 20, anchor='end')
    d.text(B[0] + 20, B[1] - 40, 'P1', 20, anchor='start')
    d.text(1200, 540, 'P = (1 - T) * P0 + T * P1', 22)
    f['lerp'] = d

    # 10. quadratic: a lerp of lerps
    d = D(2400, 880, 'quad')
    d.text(1200, 40, 'A QUADRATIC BEZIER IS A LERP OF LERPS')
    P0, P1, P2 = (330, 780), (1150, 150), (2060, 740)
    t = 0.45
    d.poly([P0, P1, P2], stroke='#999', sw=2, dash='7 7')
    d.poly(curve_pts(lambda u: quad(P0, P1, P2, u)), sw=5)
    Q0 = (P0[0] + (P1[0] - P0[0]) * t, P0[1] + (P1[1] - P0[1]) * t)
    Q1 = (P1[0] + (P2[0] - P1[0]) * t, P1[1] + (P2[1] - P1[1]) * t)
    R = (Q0[0] + (Q1[0] - Q0[0]) * t, Q0[1] + (Q1[1] - Q0[1]) * t)
    d.line(Q0[0], Q0[1], Q1[0], Q1[1], sw=3, stroke=CYAN)
    d.circle(Q0[0], Q0[1], 10, fill=CYAN, stroke=INK, sw=2)
    d.circle(Q1[0], Q1[1], 10, fill=CYAN, stroke=INK, sw=2)
    d.circle(R[0], R[1], 12, fill=PINK, stroke=INK, sw=3)
    anchor(d, P0); anchor(d, P2)
    d.circle(P1[0], P1[1], 11, fill=BLUE, stroke=INK, sw=2)
    d.text(P0[0] - 30, P0[1] + 46, 'P0', 20, anchor='end')
    d.text(P2[0] + 30, P2[1] + 46, 'P2', 20, anchor='start')
    d.text(P1[0], P1[1] - 40, 'P1', 20)
    d.text(Q0[0] - 40, Q0[1] - 18, 'Q0', 18, anchor='end')
    d.text(Q1[0] + 40, Q1[1] - 18, 'Q1', 18, anchor='start')
    d.text(R[0] + 30, R[1] + 40, 'T 0.45', 18, anchor='start')
    d.text(1200, 850, 'LERP P0-P1, LERP P1-P2, THEN LERP THOSE TWO RESULTS', 15)
    f['quad'] = d

    # 11. cubic: three levels of lerp
    d = D(2400, 900, 'cubic')
    d.text(1200, 50, 'A CUBIC BEZIER IS ONE MORE LERP DEEP')
    P0, P1, P2, P3 = (280, 780), (720, 120), (1700, 860), (2120, 230)
    t = 0.4
    d.poly([P0, P1, P2, P3], stroke='#999', sw=2, dash='7 7')
    d.poly(curve_pts(lambda u: bez(P0, P1, P2, P3, u)), sw=5)
    L = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    A0, A1, A2 = L(P0, P1), L(P1, P2), L(P2, P3)
    B0, B1 = L(A0, A1), L(A1, A2)
    C = L(B0, B1)
    for a, b in [(A0, A1), (A1, A2)]:
        d.line(a[0], a[1], b[0], b[1], sw=3, stroke=CYAN)
    d.line(B0[0], B0[1], B1[0], B1[1], sw=3, stroke=PURPLE)
    for p, c in [(A0, CYAN), (A1, CYAN), (A2, CYAN)]:
        d.circle(p[0], p[1], 9, fill=c, stroke=INK, sw=2)
    for p in (B0, B1):
        d.circle(p[0], p[1], 9, fill=PURPLE, stroke=INK, sw=2)
    d.circle(C[0], C[1], 13, fill=PINK, stroke=INK, sw=3)
    anchor(d, P0); anchor(d, P3)
    d.circle(P1[0], P1[1], 11, fill=BLUE, stroke=INK, sw=2)
    d.circle(P2[0], P2[1], 11, fill=BLUE, stroke=INK, sw=2)
    d.text(P0[0] - 30, P0[1] + 44, 'P0', 20, anchor='end')
    d.text(P3[0] + 30, P3[1] + 44, 'P3', 20, anchor='start')
    d.text(P1[0] - 40, P1[1] - 20, 'P1', 20, anchor='end')
    d.text(P2[0] + 40, P2[1] - 20, 'P2', 20, anchor='start')
    d.text(C[0] + 34, C[1] + 40, 'THE POINT ON THE CURVE AT T 0.4', 16, anchor='start')
    f['cubic'] = d

    # 12. the curve stays inside the hull
    d = D(2400, 760, 'hull')
    d.text(1200, 50, 'THE CURVE NEVER LEAVES THE POLYGON OF ITS CONTROL POINTS')
    for i, (pts, lab) in enumerate([([(300, 600), (620, 120), (1200, 620)], 'QUADRATIC'),
                                    ([(1300, 600), (1520, 130), (1980, 130), (2180, 600)], 'CUBIC')]):
        d.poly(pts, fill=LBLUE, stroke='#888', sw=2, dash='7 7')
        fn = (lambda u, pts=pts: quad(*pts, u)) if len(pts) == 3 else (lambda u, pts=pts: bez(*pts, u))
        d.poly(curve_pts(fn), sw=5)
        for p in pts:
            d.circle(p[0], p[1], 10, fill=WHITE, stroke=INK, sw=2)
        d.text(sum(p[0] for p in pts) / len(pts), 700, lab, 17)
    f['hull'] = d

    # 13. t is not arc length
    d = D(2400, 640, 'speed')
    d.text(1200, 50, 'EQUAL STEPS IN T ARE NOT EQUAL STEPS ALONG THE CURVE')
    P0, P1, P2, P3 = (320, 520), (430, 120), (1010, 120), (2080, 520)
    d.poly(curve_pts(lambda u: bez(P0, P1, P2, P3, u)), sw=4)
    for i in range(11):
        p = bez(P0, P1, P2, P3, i / 10)
        d.circle(p[0], p[1], 8, fill=PINK, stroke=INK, sw=2)
    d.text(1200, 600, 'THE DOTS ARE EVENLY SPACED IN T, NOT IN DISTANCE', 15)
    f['speed'] = d

    # 14. chaining: smooth join versus a kink
    d = D(2400, 820, 'chain')
    d.text(1200, 50, 'JOINING TWO CURVES: HANDLES IN LINE GIVE A SMOOTH SEAM')
    for i, (smooth, lab) in enumerate([(False, 'HANDLES NOT IN LINE: A KINK'), (True, 'HANDLES IN LINE: CONTINUOUS')]):
        ox = 170 + i * 1140
        A = (ox, 640)
        B = (ox + 430, 250)   # the shared anchor
        Cend = (ox + 900, 600)
        c1 = (ox + 130, 210)
        # handle leaving B towards the second curve
        h2 = (B[0] + 250, B[1] + 230) if not smooth else (B[0] + 250, B[1] - 70)
        c2 = (Cend[0] - 60, Cend[1] - 330)
        d.poly(curve_pts(lambda u: bez(A, c1, (B[0] - 180, B[1] + 190), B, u)), sw=4)
        d.poly(curve_pts(lambda u: bez(B, h2, c2, Cend, u)), sw=4)
        d.line(B[0] - 180, B[1] + 190, B[0], B[1], dash='6 6')
        d.line(B[0], B[1], h2[0], h2[1], dash='6 6')
        d.circle(B[0] - 180, B[1] + 190, 8, fill=WHITE, stroke=INK, sw=2)
        d.circle(h2[0], h2[1], 8, fill=WHITE, stroke=INK, sw=2)
        d.circle(B[0], B[1], 10, fill=PINK, stroke=INK, sw=2)
        d.text(B[0], B[1] - 30, 'SHARED POINT', 14)
        d.text(ox + 450, 730, lab, 15)
    f['chain'] = d

    # 15. a glyph outline
    d = D(2400, 880, 'glyph')
    d.text(1200, 50, 'EVERY LETTER YOU ARE READING IS A CHAIN OF THESE CURVES')
    cx, cy = 620, 470
    outer = superellipse_pts(cx, cy, 300, 330, 2.6)
    inner = superellipse_pts(cx, cy, 160, 190, 2.6)
    d.poly(outer, fill=LPINK, stroke=INK, sw=3)
    d.poly(inner, fill=WHITE, stroke=INK, sw=3)
    for p in outer[::20]:
        d.circle(p[0], p[1], 7, fill=INK)
    for p in inner[::20]:
        d.circle(p[0], p[1], 7, fill=INK)
    d.text(1080, 260, 'OUTLINES ARE CLOSED PATHS OF CURVES.', 16, anchor='start')
    d.text(1080, 300, 'THE FILLED POINTS ARE ON-CURVE, THE OTHERS', 16, anchor='start')
    d.text(1080, 340, 'ARE CONTROL POINTS. MOVE ONE AND THE', 16, anchor='start')
    d.text(1080, 380, 'GLYPH CHANGES SHAPE, NOT STRUCTURE.', 16, anchor='start')
    d.text(1080, 470, 'A 96 DPI SCREEN AT 16PX GIVES YOU 16 PIXELS', 16, anchor='start')
    d.text(1080, 510, 'OF HEIGHT TO WORK WITH, SO THE CURVES ARE', 16, anchor='start')
    d.text(1080, 550, 'HINTED TO LAND ON THE PIXEL GRID.', 16, anchor='start')
    f['glyph'] = d

    # 16. svg path commands
    d = D(2400, 820, 'path')
    d.text(1200, 50, 'THE PATH STRING IN AN SVG IS JUST THESE CURVES WITH NUMBERS')
    rows = [['COMMAND', 'MEANING'],
            ['M 40 200', 'MOVE TO A POINT'],
            ['C 140 40 260 340 360 180', 'CUBIC: TWO CONTROLS, ONE END'],
            ['S 460 20 560 160', 'SMOOTH CUBIC: FIRST CONTROL MIRRORED'],
            ['Q 660 320 760 160', 'QUADRATIC: ONE CONTROL'],
            ['L 900 160', 'STRAIGHT LINE'],
            ['Z', 'CLOSE THE PATH']]
    d.table(100, 150, rows, [520, 700], rowh=72, size=15)
    # the same path, drawn
    ox, oy, sc = 1440, 120, 1.25
    P = lambda x, y: (ox + x * sc, oy + y * sc)
    d.poly(curve_pts(lambda u: bez(P(40, 200), P(140, 40), P(260, 340), P(360, 180), u)), sw=4)
    d.poly(curve_pts(lambda u: bez(P(360, 180), P(460, 20), P(560, 20), P(660, 160), u)), sw=4)
    d.poly(curve_pts(lambda u: quad(P(660, 160), P(660, 320), P(760, 160), u)), sw=4)
    d.line(P(760, 160)[0], P(760, 160)[1], P(900, 160)[0], P(900, 160)[1], sw=4)
    d.line(P(900, 160)[0], P(900, 160)[1], P(40, 200)[0], P(40, 200)[1], sw=1, dash='5 5')
    for x, y, lab in [(40, 200, 'M'), (360, 180, 'C'), (560, 160, 'S'), (760, 160, 'Q'), (900, 160, 'L')]:
        p = P(x, y)
        d.circle(p[0], p[1], 8, fill=WHITE, stroke=INK, sw=2)
        d.text(p[0], p[1] - 24, lab, 16)
    d.text(1520, 740, 'READING A PATH IS READING THE CONSTRUCTION:', 15, anchor='start')
    d.text(1520, 780, 'MOVE, DRAW, SMOOTH, CLOSE.', 15, anchor='start')
    f['path'] = d

    # 17. the centre sits on the angle bisector
    d = D(2400, 760, 'bisector')
    d.text(1200, 50, 'THE CENTRE HAS TO SIT ON THE ANGLE BISECTOR')
    P = (900, 620)
    d.line(P[0], P[1], P[0] - 700, P[1], sw=3)
    d.line(P[0], P[1], P[0], P[1] - 520, sw=3)
    d.line(P[0], P[1], P[0] - 520, P[1] - 520, dash='8 8', stroke='#888')
    r = 130
    d.circle(P[0] - r, P[1] - r, r, fill=LGREEN, stroke=INK, sw=2)
    d.circle(P[0] - r, P[1] - r, 7, fill=INK)
    d.circle(P[0] - r, P[1], 7, fill=CYAN, stroke=INK, sw=2)
    d.circle(P[0], P[1] - r, 7, fill=CYAN, stroke=INK, sw=2)
    d.line(P[0] - r, P[1] - r, P[0] - r, P[1], dash='5 5')
    d.line(P[0] - r, P[1] - r, P[0], P[1] - r, dash='5 5')
    d.text(P[0] - r, P[1] - r - r - 30, 'CENTRE ON THE BISECTOR: TANGENT TO BOTH', 15)
    d.text(P[0] + 26, P[1] + 34, 'P', 20, anchor='start')
    d.text(1560, 240, 'A CIRCLE TANGENT TO BOTH EDGES IS THE SAME', 16, anchor='start')
    d.text(1560, 280, 'DISTANCE FROM BOTH, WHICH IS WHAT THE ANGLE', 16, anchor='start')
    d.text(1560, 320, 'BISECTOR MEANS. ONE PLACE THE CENTRE CAN GO.', 16, anchor='start')
    d.text(1560, 420, 'ALONG THE BISECTOR THE DISTANCE IS R / SIN(THETA / 2).', 16, anchor='start')
    f['bisector'] = d

    # 18. the four steps, in a row
    d = D(2400, 700, 'arc')
    d.text(1200, 46, 'ROUNDING A CORNER, IN FOUR STEPS')
    for i in range(4):
        ox = 90 + i * 585
        d.rect(ox, 110, 500, 440, WHITE, INK, 2)
        P = (ox + 440, 480)
        r = 150
        d.line(P[0], P[1], P[0] - 300, P[1], sw=2)
        d.line(P[0], P[1], P[0], P[1] - 300, sw=2)
        if i >= 1:
            d.circle(P[0] - r, P[1] - r, r, fill=LPINK, stroke=INK, sw=2)
        if i >= 2:
            d.circle(P[0] - r, P[1], 8, fill=CYAN, stroke=INK, sw=2)
            d.circle(P[0], P[1] - r, 8, fill=CYAN, stroke=INK, sw=2)
            d.line(P[0] - r, P[1] - r, P[0] - r, P[1], dash='5 5')
            d.line(P[0] - r, P[1] - r, P[0], P[1] - r, dash='5 5')
        if i >= 3:
            d.path(f'M{P[0] - 300},{P[1]} L{P[0] - r},{P[1]} A{r},{r} 0 0 1 {P[0]},{P[1] - r} L{P[0]},{P[1] - 300}', sw=5)
        d.text(ox + 250, 620, ['1. THE CORNER', '2. A CIRCLE OF RADIUS R', '3. THE TANGENT POINTS', '4. THE ARC BETWEEN THEM'][i], 15)
    f['arc'] = d

    try:
        import os as _os, sys as _sys
        _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
        _sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
        import dc_extra
        dc_extra.add(f)
    except Exception as _e:
        print('extra figures failed:', _e)
    return f
