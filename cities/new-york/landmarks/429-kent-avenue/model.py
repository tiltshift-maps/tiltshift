"""The Oosten. Local x runs east along South 8th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Oosten", at=[-73.96776456, 40.70955324],
             angle=-8.72225, group="building", replace=[[0, 0, 5, 5]],
             view=[-6, 8, 10, 17.84, 51, 153])

BLOCK = [(-44.789, -38.063), (52.098, -36.888),
         (53.489, 35.587), (-59.836, 35.587)]
GARDEN = [(-31, -17), (-31, 15), (33, 15), (33, -17)]
H = 22.86
IRON = metal("403b3a")
EDGE = metal("76665b")
PANE = glass("607884")
STONE = "c3b7a7"


def build(m):
    m.sides(BLOCK, 0, BLOCK, H, brick("ac7155"))
    m.sides(GARDEN, 0, GARDEN, H, brick("e3ded2"))
    m.cap(BLOCK, H, "ac9d90", holes=[GARDEN])
    m.cap(GARDEN[::-1], .22, "cbbca5")
    m.box(0, -1, .2, 51, 19, .24, "779352", bottom=False)
    for y in (-11, 9):
        for x in (-20, 0, 20):
            m.box(x, y, .21, 14, 1.7, 1, "546d43", bottom=False)

    def lights(w, s, z, width, height, out):
        assert min(width, height) > .1
        w.panel(s, z, width, height, room_window("7695a5", *w.pt(s, z)), out)

    def curtain_bay(w, start, end, count, first, inner=False):
        # Continuous dark reveal behind separate rooms, bronze vertical blades.
        step = (end-start)/count
        center = (start+end)/2
        base = 3.6 + first*3.18
        w.panel(center, base, end-start, H-base, IRON, .075)
        for j in range(first, 6):
            z = 3.6+j*3.18
            for k in range(count):
                s = start+(k+.5)*step
                lights(w, s, z+.13, step-.17, 2.91, .16)
                if m.detail:
                    w.panel(s, z+.12, .085, 2.94, IRON, .21)
            if m.detail:
                w.panel(center, z+.48, end-start, .074, EDGE, .245)
        if m.detail:
            for k in range(1, count):
                s = start+k*step
                w.box(s, base, .115, .46, H-base-.1, IRON, .18)
            w.box(center, base-.15, end-start, .58, .21, EDGE, .21)
        if not inner:
            w.box(center, H-.08, end-start, .75, .26, EDGE, .27)

    def punched(w, start, end, count, floors):
        step = (end-start)/count
        for k in range(count):
            s = start+(k+.5)*step
            width = min(step*.59, 1.66)
            for j in floors:
                z = 4.08+j*3.18
                if m.detail:
                    w.panel(s, z-.13, width+.24, 2.55, IRON, .09)
                    w.panel(s, z, .085, 2.29, EDGE, .225)
                lights(w, s, z, width, 2.29, .155)

    for side, w in enumerate(m.walls(BLOCK)):
        length = w.length
        corner = (14, 13, 18, 14)[side]
        n = (4, 3, 4, 3)[side]
        pitch = (length-2*corner)/n
        for a in (0, length-corner):
            curtain_bay(w, a, a+corner, 5, 0)
        last = corner
        for i in range(n):
            mid = corner+(i+.5)*pitch
            half = pitch*.29
            punched(w, last, mid-half, 1 if not i else 2, range(6))
            curtain_bay(w, mid-half, mid+half, 4, 2)
            punched(w, mid-half, mid+half, 2, range(2))
            last = mid+half
        punched(w, last, length-corner, 1, range(6))
        # Kent and South 8th vestibules. Keep a masonry plinth on South 9th.
        entrance = side in (2, 3)
        bays = (26, 20, 30, 21)[side]
        step = length/bays
        for k in range(bays):
            s = step*(k+.5)
            if side == 0 and min(s, length-s) < corner:
                continue
            if entrance and abs(s-length/2) < step*1.1:
                continue
            lights(w, s, .24, step-.48, 2.95, .12)
            if m.detail:
                w.panel(s, .23, .11, 2.97, IRON, .19)
        if entrance:
            s = length/2
            span = step*(2 if bays%2 == 0 else 3)
            w.panel(s, .02, span, 3.36, IRON, .09)
            for k in range(4):
                lights(w, s+(k-1.5)*span/4, .08, span/4-.16, 3, .17)
            w.box(s, 3.19, span+.4, 2, .25, EDGE, .93)
        w.panel(length/2, 3.39, length, .19, IRON, .115)
        w.panel(length/2, H-.01, length, .95, PANE, -.22)
        if m.detail:
            w.box(length/2, H+.91, length, .12, .085, EDGE, -.22)

    for i, w in enumerate(m.walls(GARDEN)):
        n = 1 if i%2 == 0 else 3
        pitch = w.length/n
        for j in range(n):
            a = pitch*j
            punched(w, a, a+.22*pitch, 2, range(6))
            curtain_bay(w, a+.22*pitch, a+.78*pitch, 5, 0, True)
            punched(w, a+.78*pitch, a+pitch, 2, range(6))
        for k in range(10):
            lights(w, w.length*(k+.5)/10, .34, w.length/10-.45, 2.95, .14)

    # Four setback suites facing South 8th and their private terraces.
    for i in range(4):
        x = -30+i*18
        m.box(x, 26, H-.05, 14.6, 11, 3.33, IRON, top="e0dbce", bottom=False)
        m.box(x, 26, H+3.27, 15.2, 11.7, .19, "e2ded4", bottom=False)
        for y, sign in ((31.5, 1), (20.5, -1)):
            w = m.wall((x+7*sign, y), (x-7*sign, y))
            for k in range(5):
                lights(w, 1.4+2.8*k, H+.14, 2.65, 2.88, .08)
        if m.detail:
            m.box(x-3, 18, H-.04, 6, 2, .63, "897263", bottom=False)
    # Narrow transverse service enclosures, with open-frame crowns.
    def service(x, y, across=False):
        dx, dy = (9, 3) if across else (3, 13)
        m.box(x, y, H-.06, dx, dy, 3.12, EDGE, top=IRON, bottom=False)
        if m.detail:
            for sign in (-1, 1):
                m.box(x+sign*(dx/2-.1), y, H+3, .17, dy, .57, "c4bfb4", bottom=False)
            for k in (-1, 0, 1):
                m.box(x, y+k*dy*.32, H+3.04, dx-.6, dy*.24, .44, "adaeaa", bottom=False)
    for i in range(5):
        service(-39+18*i, 25)
        service(-30+16*i, -27)
    for x, y in [(-46, 20), (-39, -21), (43, 21), (43, -23)]:
        service(x, y, True)
    if m.detail:
        for x in (-22, -6, 10, 26):
            for i in range(4):
                m.box(x-4.5+i*3, -23, H-.04, 1.2, 4, .4, "847669", bottom=False)
        for y in (-12, -3, 6, 15):
            m.box(-39, y, H-.03, 4, 6, .12, "837c76", bottom=False)
