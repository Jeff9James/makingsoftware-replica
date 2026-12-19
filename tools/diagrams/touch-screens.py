"""Figures for touch-screens. Original code-drawn diagrams in Dan's visual style."""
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


def arrow_both(s, x1, y1, x2, y2, **k):
    s.line(x1, y1, x2, y2, arrow=True, both=True, **k)


def figs():
    f = {}

    # stylus
    d = D(2400, 760, 'stylus')
    d.text(1200, 50, 'AN ACTIVE STYLUS IS A TINY TRANSMITTER')
    d.rect(300, 300, 1500, 70, WHITE, INK, 2)
    d.poly([(1800, 300), (1960, 335), (1800, 370)], fill=WHITE, stroke=INK, sw=2)
    d.circle(600, 335, 26, fill=LPINK, stroke=INK, sw=2)
    d.text(600, 420, 'BATTERY AND CIRCUIT', 13)
    d.circle(1400, 335, 22, fill=LBLUE, stroke=INK, sw=2)
    d.text(1400, 420, 'TIP ELECTRODE', 13)
    for k in range(4):
        d.path(f'M{1900 + k * 70},{300 - k * 20} q40,60 0,120', sw=2, stroke='#8FA0E8')
    d.text(1990, 200, 'SENDS ITS OWN SIGNAL', 14, anchor='start')
    d.text(1990, 240, 'THE SENSOR JUST LISTENS', 14, anchor='start')
    d.text(1200, 600, 'A PASSIVE STYLUS IS A CONDUCTIVE ROD. AN ACTIVE ONE SENDS A CODED SIGNAL, WHICH IS HOW THE', 14)
    d.text(1200, 640, 'SCREEN KNOWS PRESSURE, TILT AND WHICH STYLUS IT IS.', 14)
    f['stylus'] = d

    # integration
    d = D(2400, 700, 'incell')
    d.text(1200, 50, 'WHERE THE SENSOR LIVES: OUT-CELL, ON-CELL, IN-CELL')
    for i, (lab, note) in enumerate([('OUT-CELL', 'SEPARATE SENSOR SHEET GLUED ON TOP'),
                                     ('ON-CELL', 'SENSOR DEPOSITED ON THE GLASS'),
                                     ('IN-CELL', 'SENSOR BUILT INTO THE DISPLAY')]):
        ox = 150 + i * 720
        d.rect(ox, 180, 620, 380, WHITE, INK, 2)
        if i == 0:
            d.rect(ox + 40, 220, 540, 60, LCYAN, INK, 2)
            d.rect(ox + 40, 300, 540, 220, LBLUE, INK, 2)
        elif i == 1:
            d.rect(ox + 40, 220, 540, 60, LCYAN, INK, 2)
            d.rect(ox + 40, 285, 540, 30, LPINK, INK, 2)
            d.rect(ox + 40, 320, 540, 200, LBLUE, INK, 2)
        else:
            d.rect(ox + 40, 220, 540, 60, LCYAN, INK, 2)
            d.rect(ox + 40, 285, 540, 235, LBLUE, INK, 2)
            for k in range(9):
                d.line(ox + 60 + k * 60, 300, ox + 60 + k * 60, 500, sw=1, stroke='#9AA9E0')
        d.text(ox + 310, 600, lab, 15)
        d.text(ox + 310, 640, note, 12)
    f['incell'] = d

    return f
