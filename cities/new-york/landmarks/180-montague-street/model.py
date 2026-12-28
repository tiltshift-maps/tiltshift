"""Montague frontage is local north. Roof levels in metres above grade."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window, ashlar

PLACE = dict(name="180 Montague Apartments", at=[-73.99193363, 40.69389716],
             angle=-20.47419, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 3, 56, 18.28, 44, 163])

FRONT = 12.634
BACK = -4.11
CLAY = brick("ab604e")
STONE = ashlar("d8c7ae")
IRON = metal("403b3b")
SILL = "d9bda2"
PAVING = "bcb5a9"


def edge(y):
    return 14.9204 - .000443*y


def plan(y):
    return [(edge(y)-29.841, y), (edge(y), y),
            (14.915, FRONT), (-14.926, FRONT)]


def lobby(m, face):
    # A barrel awning on thin stanchions, adjacent to the market.
    face.panel(14.92, 4.26, 29.82, 1.78, STONE, .04)
    face.box(14.92, 5.83, 29.82, .24, .21, SILL, .1)
    face.panel(4.25, .08, 6.5, 4, IRON, .06)
    for s in (2, 3.5, 5, 6.5):
        face.panel(s, .14, 1.38, 2.87, glass("445057"), .1)
    for s in (.62, 7.92):
        face.box(s, 2, .27, .25, .86, "fff0cc", .17)
    for s in (1.57, 6.93):
        face.box(s, 0, .095, .095, 2.96, IRON, 3.14)
    cloth = "292a31"
    for i in range(12):
        def point(j, d):
            t = j*pi/12
            return face.pt(4.25 - 2.72*cos(t), 2.94 + 1.43*sin(t), d)
        a, b = point(i, 3.22), point(i+1, 3.22)
        m.quad(a, b, point(i+1, .14), point(i, .14), cloth)
        m.tri(face.pt(4.25, 2.94, 3.22), b, a, cloth)
    for i in range(5):
        s = 10.5 + 4*i
        face.panel(s, .1, 3.68, 3.76, IRON, .05)
        for dx in (-.89, .89):
            face.panel(s+dx, .22, 1.7, 2.66, glass("526967"), .09)
        m.quad(face.pt(s-1.96, 2.93, 1.36), face.pt(s+1.96, 2.93, 1.36),
               face.pt(s+1.96, 3.7, .12), face.pt(s-1.96, 3.7, .12), "23736b")
        face.panel(s, 2.66, 3.92, .28, "195854", 1.36)


def apartments(m, walls):
    rear, east, street, west = walls
    rise = (101.05-6.2)/32
    # Contrasting ribbed central field, narrower center pairs, brick end bays.
    street.panel(14.92, 6.2, 20.9, 94.85, brick("887874"), .035)
    for s in (8.08, 11.5, 14.92, 18.34, 21.76):
        street.panel(s, 6.2, .67, 94.85, "655758", .065)
        if m.detail:
            for dx in (-.21, 0, .21):
                street.panel(s+dx, 6.2, .065, 94.85, "b3a29a", .088)
    for k in range(32):
        z = 6.2 + k*rise
        for w in walls:
            side = w in (east, west)
            front = w is street
            if side and k < 5:
                continue
            if m.detail or front:
                w.panel(w.length/2, z, w.length, .125 if side else .18, SILL, .115)
            if side:
                bays = [(2.28, 3.14), (7.04, 1.06), (9.7, 1.06), (14.46, 3.14)]
            elif front:
                bays = [(2.32, 3.2), (6.04, 2.98), (9.79, 2.46), (13.21, 2.46),
                        (16.63, 2.46), (20.05, 2.46), (23.8, 2.98), (27.52, 3.2)]
            else:
                bays = [(2.2, 3.02), (5.88, 2.86), (9.62, 2.6), (13.1, 2.48),
                        (16.74, 2.48), (20.22, 2.6), (23.96, 2.86), (27.64, 3.02)]
            for s, width in bays:
                if side and width > 2 and k < (8 if w is east else 20):
                    continue
                narrow = width < 2
                sill = z + (.98 if narrow else .72)
                height = 1.41 if narrow else 1.91
                pane = room_window("76919b" if width > 2.9 else "68828f", *w.pt(s, sill))
                if m.detail:
                    w.panel(s, sill-.095, width+.18, height+.19, IRON, .125)
                    if not side:
                        w.panel(s, z+.27, width*.44, .28, "483e3a", .13)
                    if not narrow:
                        offsets = [-width*.28, width*.28] if width > 2.9 else [0]
                        for dx in offsets:
                            w.panel(s+dx, sill, .075, height, IRON, .208)
                w.panel(s, sill, width, height, pane, .165)
    for z, h in ((20.88, .44), (32.73, .46), (100.99, .36)):
        street.box(14.92, z, 29.82, .37, h, STONE, .13)


def roof(m):
    # East lift house and west three-sided screen around tank.
    m.box(7.34, 4.57, 101.4, 7.05, 6.78, 7.3, CLAY, top=PAVING, bottom=False)
    m.box(.51, 4.54, 101.4, 6.6, 6.22, 3.8, CLAY, top="716861", bottom=False)
    for y in (1.27, 7.77):
        m.box(.51, y, 101.4, 6.6, .28, 7.5, CLAY, top=SILL, bottom=False)
    m.box(-2.64, 4.53, 105.2, .3, 6.2, 3.7, CLAY, top=SILL, bottom=False)
    m.column(.58, 4.52, 105.2, 2.55, 2.35, "62554c", 16, cap=False)
    m.column(.58, 4.52, 107.55, 2.75, 1.28, metal("686466"), 16, upper=.08)
    for x, y in [(-10, .2), (-10, 6.9), (-6, 2), (-5, 9), (8, -2), (6, -1)]:
        m.column(x, y, 101.4, .4, .77, "938a80", 8)
        if m.detail:
            m.column(x, y, 102.17, .56, .18, "ded5c4", 8)
    m.box(-4.9, -.88, 101.4, 3.45, 2.8, 1.95, PAVING)
    m.box(-.4, -.95, 101.4, 5.55, 1.14, .95, metal("9b9993"))
    m.box(6.2, 4.5, 108.7, 1.65, 1, .18, "e7dbcd")
    if m.detail:
        # Recessed louvres in the lift enclosure.
        for y in (1.18, 7.96):
            face = m.wall((3.815, y), (10.865, y)) if y < 2 else m.wall((10.865, y), (3.815, y))
            for s in (2.05, 4.95):
                face.panel(s, 104.4, 1.68, 2.12, IRON, .05)
                for i in range(7):
                    face.panel(s, 104.55 + i*.28, 1.62, .09, "94847c", .09)
        for x in (4.12, 10.56):
            m.box(x, 4.57, 108.7, .13, 6.7, .13, SILL)
    for w in m.walls(plan(BACK)):
        w.box(w.length/2, 101.4, w.length, .19, .36, STONE, -.1)
    for i in range(3):
        x = 5.9 + 3.1*i
        m.box(x, -9.45, 6.2, 2.76, 4, 1.86, metal("939b98"))
        for y in (-10.4, -8.5):
            m.column(x, y, 8.06, .8, .13, "454943", 8)
    w = m.walls(plan(-12.633))[0]
    w.box(w.length/2, 6.2, w.length, .22, .8, CLAY, -.12)


def build(m):
    base, tower = plan(-12.633), plan(BACK)
    m.prism(base, 0, 6.2, CLAY, cap=False)
    m.cap([*base[:2], tower[1], tower[0]], 6.2, "89807a")
    m.prism(tower, 6.2, 101.4, CLAY, cap=PAVING)
    lobby(m, m.walls(base)[2])
    apartments(m, m.walls(tower))
    roof(m)
