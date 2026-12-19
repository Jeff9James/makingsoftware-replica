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
    d = D(2400, 760, 'incell')
    d.text(1200, 50, 'WHERE THE SENSOR LIVES: OUT-CELL, ON-CELL, IN-CELL')
    stacks = [
        ('OUT-CELL', [('COVER GLASS', LCYAN), ('ADHESIVE', '#E8E8E8'), ('SENSOR SHEET', LPINK),
                      ('AIR GAP', '#FFFFFF'), ('DISPLAY', LBLUE)]),
        ('ON-CELL', [('COVER GLASS', LCYAN), ('SENSOR FILM', LPINK), ('DISPLAY', LBLUE)]),
        ('IN-CELL', [('COVER GLASS', LCYAN), ('DISPLAY WITH ELECTRODES', LBLUE)]),
    ]
    for i, (lab, layers) in enumerate(stacks):
        ox = 150 + i * 720
        d.rect(ox, 150, 620, 430, WHITE, INK, 2)
        y = 190
        for name, col in layers:
            h = 34 if name == 'AIR GAP' else 70
            if name == 'DISPLAY WITH ELECTRODES':
                h = 200
            d.rect(ox + 40, y, 540, h, col, INK, 2)
            if name == 'DISPLAY WITH ELECTRODES':
                for k in range(10):
                    d.line(ox + 70 + k * 50, y + 8, ox + 70 + k * 50, y + h - 8, sw=1, stroke='#8C9BD8')
            d.text(ox + 310, y + h / 2 + 5, name, 11)
            y += h + 8
        d.text(ox + 310, 620, lab, 16)
    d.text(1200, 690, 'FEWER LAYERS MEANS THE FINGER IS CLOSER TO THE ELECTRODES, WHICH MEANS A STRONGER SIGNAL', 12)
    f['incell'] = d


    # palm rejection
    d = D(2400, 720, 'palm')
    d.text(1200, 50, 'A FINGER AND A PALM LOOK DIFFERENT IN THE RAW GRID')
    for i, (lab, note, big) in enumerate([('FINGER', 'SMALL ROUND BLOB, SHARP EDGE. KEPT.', False),
                                          ('PALM', 'LARGE FLAT BLOB, SEVERAL CONTACTS. REJECTED.', True)]):
        ox = 160 + i * 1120
        d.rect(ox, 140, 960, 420, WHITE, INK, 2)
        for r in range(6):
            for c in range(8):
                cx = ox + 100 + c * 110
                cy = 200 + r * 60
                d.rect(cx, cy, 90, 44, '#F4F4F4', '#BBBBBB', 1)
        if not big:
            d.circle(ox + 420, 350, 46, fill=LPINK, stroke=INK, sw=2)
        else:
            d.rect(ox + 250, 240, 460, 220, fill=LPINK, stroke=INK, sw=2)
            for k in range(3):
                d.circle(ox + 320 + k * 150, 350, 34, fill='#F3C6D8', stroke=INK, sw=2)
        d.text(ox + 480, 610, lab, 16)
        d.text(ox + 480, 650, note, 12)
    f['palm'] = d

    # water on the glass
    d = D(2400, 700, 'wet')
    d.text(1200, 50, 'WATER IS CONDUCTIVE, SO IT COUPLES ROWS TO COLUMNS')
    d.rect(200, 150, 1000, 400, WHITE, INK, 2)
    for r in range(5):
        d.line(240, 200 + r * 80, 1160, 200 + r * 80, sw=2, stroke='#8FA0E8')
    for c in range(7):
        d.line(280 + c * 130, 180, 280 + c * 130, 520, sw=2, stroke='#E8A0B8')
    d.rect(280, 300, 780, 150, fill='#CDE8F5', stroke='#5FA8CC', sw=2)
    d.text(670, 590, 'A FILM OF WATER LINKS MANY CROSSINGS AT ONCE', 13)
    d.text(1500, 200, 'THE CONTROLLER SEES ONE HUGE', 14, anchor='start')
    d.text(1500, 240, 'FLAT CONTACT, NOT A FINGER.', 14, anchor='start')
    d.text(1500, 320, 'TOO LARGE AND TOO UNIFORM,', 14, anchor='start')
    d.text(1500, 360, 'SO IT IS THROWN AWAY.', 14, anchor='start')
    d.text(1500, 440, 'THAT IS WHY A WET SCREEN', 14, anchor='start')
    d.text(1500, 480, 'OFTEN STOPS WORKING RATHER', 14, anchor='start')
    d.text(1500, 520, 'THAN WORKING BADLY.', 14, anchor='start')
    f['wet'] = d

    return f
