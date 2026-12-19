"""Extra figures for drawing-curves: the mechanisms the rewritten text describes.

Self-contained so it can be imported from diagrams/drawing-curves.py without a
circular import. Each entry in add(f) is one figure, drawn in the same flat
pastel style as the rest of the book.
"""
import math
from dg import (D, PINK, PURPLE, BLUE, CYAN, GREY, YELLOW, WHITE, BLACK)

INK = BLACK


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0],
            u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1])


def quad(p0, p1, p2, t):
    u = 1 - t
    return (u*u*p0[0] + 2*u*t*p1[0] + t*t*p2[0],
            u*u*p0[1] + 2*u*t*p1[1] + t*t*p2[1])


def curve_pts(fn, n=120):
    return [fn(i / n) for i in range(n + 1)]


def poly(s, pts, **kw):
    kw.setdefault('close', False)
    return s.poly(pts, **kw)


def add(f):
    # De Casteljau: three successive interpolations
    d = D(2400, 900, 'decasteljau')
    p0, p1, p2, p3 = (300, 700), (800, 180), (1600, 820), (2100, 260)
    t = 0.42

    def L(a, b, u):
        return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)

    a1, b1, c1 = L(p0, p1, t), L(p1, p2, t), L(p2, p3, t)
    a2, b2 = L(a1, b1, t), L(b1, c1, t)
    a3 = L(a2, b2, t)
    poly(d, curve_pts(lambda u: bez(p0, p1, p2, p3, u)), sw=5)
    for a, b in ((p0, p1), (p1, p2), (p2, p3)):
        d.line(a[0], a[1], b[0], b[1], dash='6 6')
    for a, b in ((a1, b1), (b1, c1)):
        d.line(a[0], a[1], b[0], b[1], sw=2, stroke=BLUE)
    d.line(a2[0], a2[1], b2[0], b2[1], sw=2, stroke=PURPLE)
    for p in (a1, b1, c1):
        d.circle(p[0], p[1], 9, fill=BLUE, stroke=INK, sw=2)
    for p in (a2, b2):
        d.circle(p[0], p[1], 9, fill=PURPLE, stroke=INK, sw=2)
    d.circle(a3[0], a3[1], 12, fill=PINK, stroke=INK, sw=3)
    for p in (p0, p1, p2, p3):
        d.circle(p[0], p[1], 7, fill=INK, stroke=INK, sw=2)
    d.text(1200, 70, 'DE CASTELJAU: SIX LERPS AND ONE POINT ON THE CURVE', 26)
    d.text(1200, 860, 'EACH LEVEL INTERPOLATES THE LEVEL ABOVE IT AT THE SAME T', 22)
    f['decasteljau'] = d

    # the four Bernstein weights
    d = D(2400, 800, 'bernstein')
    d.axes(220, 120, 1900, 520, 'T', 'WEIGHT')
    for fn, col in (((lambda u: (1 - u) ** 3), CYAN),
                    ((lambda u: 3 * u * (1 - u) ** 2), BLUE),
                    ((lambda u: 3 * u * u * (1 - u)), PURPLE),
                    ((lambda u: u ** 3), PINK)):
        d.plot(220, 120, 1900, 520, fn, 0, 1, 0, 1.05, stroke=col, sw=6)
    d.text(1200, 60, 'THE FOUR BERNSTEIN WEIGHTS, WHICH ALWAYS SUM TO ONE', 26)
    d.text(1200, 720, 'B0 AND B3 PULL THE ENDS, B1 AND B2 PULL THE MIDDLE', 20)
    f['bernstein'] = d

    # quadratic against cubic on the same endpoints
    d = D(2400, 820, 'quadvcubic')
    q0, q1, q2 = (300, 640), (1200, 140), (2100, 640)
    poly(d, [quad(q0, q1, q2, i / 120) for i in range(121)], sw=5, stroke=BLUE)
    c0, c1, c2, c3 = (300, 640), (900, 140), (1500, 140), (2100, 640)
    poly(d, curve_pts(lambda u: bez(c0, c1, c2, c3, u)), sw=5, stroke=PURPLE)
    for p in (q1, c1, c2):
        d.circle(p[0], p[1], 10, fill=WHITE, stroke=INK, sw=2)
    for p in (q0, q2):
        d.circle(p[0], p[1], 8, fill=INK, stroke=INK, sw=2)
    d.text(1200, 60, 'THE SAME ENDPOINTS, ONE QUADRATIC AND ONE CUBIC', 26)
    d.text(700, 760, 'QUADRATIC: ONE HANDLE, NO S SHAPE', 18, fill=BLUE)
    d.text(1700, 760, 'CUBIC: TWO HANDLES, AN S SHAPE', 18, fill=PURPLE)
    f['quadvcubic'] = d

    # C0, C1, C2 side by side
    d = D(2400, 760, 'continuity')
    panels = (('C0: POSITION ONLY', 'A VISIBLE KINK'),
              ('C1: DIRECTION MATCHED', 'SMOOTH OUTLINE, CURVATURE JUMPS'),
              ('C2: CURVATURE MATCHED', 'SMOOTH IN EVERY DERIVATIVE'))
    for i, (title, note) in enumerate(panels):
        ox = 120 + i * 780
        pts = [(ox, 500), (ox + 200, 500), (ox + 340, 330 + i * 40),
               (ox + 520, 330 + i * 40), (ox + 660, 500)]
        poly(d, pts, sw=5)
        d.text(ox + 330, 600, title, 18)
        d.text(ox + 330, 640, note, 14, fill='#555')
    d.text(1200, 60, 'THREE JOINS, THREE AMOUNTS OF CONTINUITY', 26)
    f['continuity'] = d

    # equal steps in t against equal steps along the curve
    d = D(2400, 820, 'arclength')
    P = lambda u: bez((300, 600), (900, 160), (1600, 800), (2100, 300), u)
    poly(d, [P(i / 160) for i in range(161)], sw=4)
    for i in range(11):
        p = P(i / 10)
        d.circle(p[0], p[1], 9, fill=BLUE, stroke=INK, sw=2)
    d.text(1200, 60, 'EQUAL STEPS IN T DO NOT GIVE EQUAL STEPS ALONG THE CURVE', 26)
    d.text(1200, 760, 'THE DOTS BUNCH WHERE THE CURVE IS SLOW AND SPREAD WHERE IT IS FAST', 20)
    f['arclength'] = d

    # offsetting a tight bend
    d = D(2400, 800, 'offset')
    base = [(300, 520), (700, 520), (1100, 300), (1500, 520), (2100, 520)]
    poly(d, base, sw=5)
    poly(d, [(x, y - 90) for x, y in base], sw=3, stroke=BLUE, dash='8 6')
    d.circle(1100, 300, 90, fill='none', stroke=PINK, sw=3)
    d.text(1200, 60, 'THE CURVE AT A FIXED DISTANCE IS NOT A BEZIER', 26)
    d.text(1200, 720, 'AT A TIGHT BEND THE OFFSET PINCHES, WHICH IS WHY A THICK STROKE NARROWS THERE', 18)
    f['offset'] = d

    # the four join types
    d = D(2400, 700, 'joins')
    for i, (name, note) in enumerate((('MITER', 'SHARP, CAN SHOOT OFF'),
                                      ('MITER CLIPPED', 'CUT AT THE LIMIT'),
                                      ('ROUND', 'AN ARC IN THE GAP'),
                                      ('BEVEL', 'A STRAIGHT CUT'))):
        ox = 160 + i * 580
        d.line(ox, 500, ox + 200, 220, sw=14)
        d.line(ox + 200, 220, ox + 400, 500, sw=14)
        if name == 'MITER':
            d.poly([(ox + 140, 300), (ox + 200, 120), (ox + 260, 300)], fill=GREY, stroke=INK)
        if name == 'MITER CLIPPED':
            d.poly([(ox + 150, 320), (ox + 200, 220), (ox + 250, 320)], fill=GREY, stroke=INK)
        if name == 'ROUND':
            d.circle(ox + 200, 262, 60, fill='none', stroke=INK, sw=2)
        if name == 'BEVEL':
            d.line(ox + 152, 300, ox + 248, 300, sw=3)
        d.text(ox + 200, 600, name, 18)
        d.text(ox + 200, 640, note, 14, fill='#555')
    d.text(1200, 60, 'THE FOUR JOIN TYPES AND THE MITER LIMIT', 26)
    f['joins'] = d

    # the pen tool's three gestures
    d = D(2400, 760, 'pentool')
    for i, (title, note) in enumerate((('CLICK', 'A CORNER POINT'),
                                       ('CLICK AND DRAG', 'TWO SYMMETRIC HANDLES'),
                                       ('ALT DRAG', 'A CUSP'))):
        ox = 200 + i * 760
        d.circle(ox + 320, 400, 12, fill=INK)
        if i == 1:
            d.line(ox + 120, 400, ox + 520, 400, dash='6 6')
            d.circle(ox + 120, 400, 9, fill=WHITE, stroke=INK, sw=2)
            d.circle(ox + 520, 400, 9, fill=WHITE, stroke=INK, sw=2)
        if i == 2:
            d.line(ox + 140, 330, ox + 340, 400, dash='6 6')
            d.line(ox + 320, 470, ox + 520, 400, dash='6 6')
            d.circle(ox + 140, 330, 9, fill=WHITE, stroke=INK, sw=2)
            d.circle(ox + 520, 400, 9, fill=WHITE, stroke=INK, sw=2)
        d.text(ox + 320, 600, title, 20)
        d.text(ox + 320, 640, note, 15, fill='#555')
    d.text(1200, 60, 'EVERY PEN TOOL IS THESE THREE GESTURES', 26)
    f['pentool'] = d

    # flattening at two tolerances
    d = D(2400, 820, 'flatten')
    P = lambda u: bez((300, 620), (800, 140), (1600, 760), (2100, 240), u)
    coarse = [P(k / 6) for k in range(7)]
    fine = [P(k / 48) for k in range(49)]
    poly(d, coarse, sw=4, stroke=BLUE)
    poly(d, fine, sw=4, stroke=PINK)
    for p in coarse:
        d.circle(p[0], p[1], 9, fill=BLUE, stroke=INK, sw=2)
    d.text(1200, 60, 'THE SAME CURVE FLATTENED AT A COARSE AND A FINE TOLERANCE', 26)
    d.text(700, 740, 'COARSE: FEW SEGMENTS, VISIBLE FACETING', 17, fill=BLUE)
    d.text(1700, 740, 'FINE: MANY SEGMENTS, SMOOTH EDGE', 17, fill=PINK)
    f['flatten'] = d

    # nonzero against even-odd on two overlapping squares
    d = D(2400, 880, 'fillrule')
    def pair(ox, hole):
        a = (ox, 200, 380, 380)
        b = (ox + 160, 340, 380, 380)
        for (x, y, w, h) in (a, b):
            d.rect(x, y, w, h, fill=BLUE, stroke=INK, sw=3)
        ov = (b[0], b[1], a[0] + a[2] - b[0], a[1] + a[3] - b[1])
        if hole:
            d.rect(ov[0], ov[1], ov[2], ov[3], fill=WHITE, stroke=INK, sw=2)
    pair(320, False)
    pair(1400, True)
    d.text(600, 820, 'NONZERO: THE OVERLAP IS INSIDE', 18)
    d.text(1720, 820, 'EVEN-ODD: THE OVERLAP IS A HOLE', 18)
    d.text(1200, 60, 'TWO OVERLAPPING SQUARES UNDER THE TWO FILL RULES', 24)
    f['fillrule'] = d

    # curvature comb
    d = D(2400, 800, 'comb')
    P = lambda u: bez((300, 600), (800, 180), (1600, 700), (2100, 320), u)
    poly(d, [P(i / 160) for i in range(161)], sw=5)
    for i in range(1, 40):
        u = i / 40
        p = P(u)
        q = P(min(1, u + 0.004))
        r = P(max(0, u - 0.004))
        tx, ty = q[0] - r[0], q[1] - r[1]
        nx, ny = -ty, tx
        m = math.hypot(nx, ny) or 1
        k = 60 + 140 * abs(math.sin(u * math.pi * 2))
        d.line(p[0], p[1], p[0] + nx / m * k, p[1] + ny / m * k, sw=2, stroke=CYAN)
    d.text(1200, 60, 'A CURVATURE COMB: THE SPIKES ARE THE TIGHT BENDS', 26)
    f['comb'] = d

    # a path is segments plus a fill rule
    d = D(2400, 760, 'pathsegs')
    pts = [(300, 520), (700, 300), (1100, 520), (1500, 300), (1900, 520)]
    poly(d, pts, sw=5)
    for i, p in enumerate(pts):
        d.circle(p[0], p[1], 11, fill=YELLOW, stroke=INK, sw=2)
        d.text(p[0], p[1] - 40, 'SEG %d' % i, 15)
    d.text(1200, 60, 'A PATH IS A LIST OF SEGMENTS WITH A FILL RULE AND A STROKE', 24)
    f['pathsegs'] = d

    # a circle as four cubics
    d = D(2400, 760, 'fourcubics')
    cx, cy, r = 700, 420, 260
    k = 0.5523 * r
    segs = [((cx + r, cy), (cx + r, cy + k), (cx + k, cy + r), (cx, cy + r)),
            ((cx, cy + r), (cx - k, cy + r), (cx - r, cy + k), (cx - r, cy)),
            ((cx - r, cy), (cx - r, cy - k), (cx - k, cy - r), (cx, cy - r)),
            ((cx, cy - r), (cx + k, cy - r), (cx + r, cy - k), (cx + r, cy))]
    for a, b, c, e in segs:
        poly(d, curve_pts(lambda u: bez(a, b, c, e, u), 60), sw=5, stroke=PURPLE)
    for a, b, c, e in segs:
        for p in (a, e):
            d.circle(p[0], p[1], 8, fill=WHITE, stroke=INK, sw=2)
    d.text(1800, 380, 'FOUR CUBICS, EACH WITH HANDLES', 20)
    d.text(1800, 430, 'AT 0.5523 TIMES THE RADIUS', 18, fill='#555')
    d.text(1800, 480, 'THE ERROR IS ABOUT ONE PART IN TEN THOUSAND', 16, fill='#555')
    d.text(1200, 60, 'A CIRCLE IS NOT A BEZIER, BUT FOUR OF THEM ARE CLOSE ENOUGH', 24)
    f['fourcubics'] = d

    # a spline through data points
    d = D(2400, 760, 'spline')
    data = [(300, 520), (700, 320), (1100, 560), (1500, 260), (1900, 480)]
    poly(d, data, sw=2, stroke=GREY, dash='6 6')
    smooth = []
    for i in range(len(data) - 1):
        p0 = data[max(0, i - 1)]
        p1 = data[i]
        p2 = data[i + 1]
        p3 = data[min(len(data) - 1, i + 2)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        smooth += curve_pts(lambda u: bez(p1, c1, c2, p2, u), 40)
    poly(d, smooth, sw=5, stroke=BLUE)
    for p in data:
        d.circle(p[0], p[1], 11, fill=YELLOW, stroke=INK, sw=2)
    d.text(1200, 60, 'A CATMULL-ROM SPLINE PASSES THROUGH ITS POINTS', 24)
    d.text(1200, 700, 'THE HANDLES ARE COMPUTED FROM THE NEIGHBOURS, NOT DRAWN BY HAND', 18)
    f['spline'] = d

    return f
