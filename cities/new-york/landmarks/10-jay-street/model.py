"""Arbuckle refinery conversion on the John Street lawn."""
from art import brick, glass, metal, room_window

PLACE = dict(name="10 Jay Street", group="building",
             at=[-73.987061909, 40.704619684], angle=-2.562,
             replace=[[0, 0, 4, 4]], view=[0, 0, 20, 18.45, 62, -144])

X, Y = 30.0395, 13.6655
MASON = brick("ad6650")
PIER = brick("a45b44")
IRON = metal("303943")
SILL = "bba897"
DECK = "c6bdae"
LEVELS = [0, 5, 8.65, 12.3, 15.95, 19.6, 23.25, 27.55, 31.85, 36.35, 40]


def opening(m, wall, s, floor, width, door=False, freight=False):
    base, top = LEVELS[floor:floor+2]
    z = base + (.1 if not floor else .76)
    h = top - z - (.87 if floor else 1.07)
    pane = room_window("48606b", *wall.pt(s, z))
    if freight:
        pane = metal("515458")
    if not m.detail:
        wall.panel(s, z, width, h, pane, .063)
        return
    # Three chords across each segmental head, set in a dark reveal.
    r = width/2
    rise = .14 if floor else .31
    for trim, depth, paint in ((.095, .04, "503737"), (0, .083, pane)):
        w = r + trim
        wall.panel(s, z, 2*w, h+trim, paint, depth)
        def crown(u, lift):
            return wall.pt(s+w*u, z+h+trim+lift, depth)
        m.quad(crown(-1, 0), crown(1, 0), crown(.36, rise), crown(-.36, rise), paint)
    if floor:
        wall.box(s, z-.105, width+.31, .27, .105, SILL, .064)
    else:
        wall.panel(s, z, width, .48, IRON, .117)
    for j in ((0,) if floor else (-.5, 0, .5)):
        wall.panel(s+j*r, z, .059, h+.08, IRON, .13)
    for k in ((.5,) if floor else (.42, .7, .88)):
        wall.panel(s, z+k*h, width, .086, IRON, .153)
    if door:
        for dx in (-.22, .22):
            wall.box(s+dx, 1.05, .05, .12, .79, SILL, .19)


def factory(m, wall, side):
    long = side == "John"
    count = 13 if long else 6
    span = wall.length
    pitch = (span-1)/(12.5 if long else 6)
    start = .5
    for bay in range(count):
        single = long and bay == 6
        w = pitch*(.5 if single else 1)
        s = start+w/2
        if bay:
            wall.box(start, 0, .74, .27, 15.93, PIER, .08)
            if m.detail:
                wall.box(start, .85, .85, .34, .14, SILL, .1)
        opening(m, wall, s, 0, w*.66, side == "Jay" and bay in (2, 3),
                (side == "Jay" and bay == 0) or (side == "Pearl" and bay == 4))
        for floor in range(1, 10):
            if floor == 9 and (side == "Pearl" or (long and s < 10.4)
                               or (side == "Jay" and s > span-8.75)):
                continue
            for delta in ((0,) if single else (-1, 1)):
                opening(m, wall, s+delta*w*.185, floor, 1.12)
        start += w
    wall.box(span/2, 15.93, span, .43, .24, PIER, .065)
    if m.detail:
        wall.box(span/2, 16.17, span, .32, .09, SILL, .07)
        for f in (6, 8):
            wall.panel(span/2, LEVELS[f]-.12, span, .14, PIER, .045)
    if side == "Jay":
        mid = span/2
        wall.box(mid, 4.52, 10.1, 2.56, .18, glass("79949c"), 1.26)
        wall.box(mid, 4.49, 10.24, .16, .31, IRON, 2.57)
        for i in (-5, 0, 5):
            m.wire(wall.pt(mid+i, 4.72, 2.57), wall.pt(mid+i, 6.21), .035, "434651")
        if m.detail:
            for i in range(-5, 6):
                wall.box(mid+i, 4.46, .095, 2.54, .12, IRON, 1.24)


def crystals(m, wall):
    # The fold line walks from the center to either edge over successive
    # floors. Alternating diagonal seams break the reflection at each crease.
    pitch = (wall.length-1)/17
    blues = ["7295af", "aac8d6", "52728d", "90afc7", "c0d2dc"]
    for i in range(17):
        s = .5+i*pitch
        wall.box(s, 0, .16, .39, 36.85, IRON, .16)
        for f in range(9):
            lo, hi = LEVELS[f:f+2]
            flip = (i+f)%2
            def vertex(j, upper):
                raised = j == 1 and (upper == flip)
                return wall.pt(s+j*pitch/2, hi if upper else lo, .77 if raised else .12)
            for j in range(2):
                a, b = vertex(j, 0), vertex(j+1, 0)
                d, c = vertex(j, 1), vertex(j+1, 1)
                mid = s+(j+.5)*pitch/2
                pane = room_window(blues[(i+2*f+3*j)%5], *wall.pt(mid, lo+.7))
                shade = glass("26374a") if j == i%2 else glass(blues[(2*i+j+f)%5])
                if flip == j:
                    m.tri(a, b, c, pane)
                    m.tri(a, c, d, shade)
                    seam = a, c
                else:
                    m.tri(a, b, d, shade)
                    m.tri(b, c, d, pane)
                    seam = b, d
                if m.detail:
                    m.wire(*seam, .047, "283341")
                    m.wire(a, b, .041, "333d48")
                    if j:
                        m.wire(a, d, .045, "313d48")
                    if 4 <= f <= 6 and (i+j)%2:
                        def shift(p, height):
                            return p[0], p[1]+.058, p[2]+height
                        m.quad(shift(a, 0), shift(b, 0), shift(b, .34),
                               shift(a, .34), metal("914e3e"))
    for z in (15.95, 31.85, 36.35):
        wall.box(wall.length/2, z-.13, wall.length-.82, .95, .34, IRON, .41)


def roof(m):
    # Continuous coping with a lower L-shaped terrace around the tenth floor.
    for z, left, north in ((36.9, -X, Y), (40.4, -X+10.4, Y-8.75)):
        width, depth = X-left, north+Y
        mid = (left+X)/2
        for y in (-Y+.16, north-.16):
            m.box(mid, y, z-.02, width, .32, .32, PIER, top=SILL)
        for x in (left+.16, X-.16):
            m.box(x, (north-Y)/2, z-.02, .32, depth-.64, .32, PIER, top=SILL)
    m.box(5, -6, 40.4, 14, 6.4, 4.2, metal("626066"), top="c8c6b9")
    m.box(7, -.95, 40.4, 24, 2.55, 2.55, metal("555459"))
    m.box(-5, -6, 40.4, 5.9, 6, .56, IRON)
    m.box(-5, -6, 40.96, 2, 4, 1.8, "bdb7a7")
    for x, width, n in ((15.6, 5.6, 1), (22, 5.5, 3)):
        for y in (-4.2, -8.6):
            m.box(x, y, 40.4, width, 3.86, 2.82, metal("696d71"), top="b1b3ad")
            for j in range(n):
                for k in range(1 if n == 1 else 2):
                    m.column(x+(j-1)*1.55 if n==3 else x, y+(k-.5)*1.5 if n==3 else y,
                             43.22, .59 if n==3 else 1.58, .21, IRON, 10 if m.detail else 6)
    if m.detail:
        for i in range(9):
            m.box(-15+5*i, -12.1, 40.4, 3.75, .91, .52, "756455", top="647150")
        for i in range(6):
            m.box(-16, -10+i*1.55, 40.4, 4, .58, .55, "947356")


def build(m):
    m.box(0, 0, 0, X*2, Y*2, 36.9, MASON, top=DECK, bottom=False)
    m.box(5.2, -4.375, 36.9, X*2-10.4, Y*2-8.75, 3.5, MASON, top=DECK, bottom=False)
    factory(m, m.wall((-X, -Y), (X, -Y)), "John")
    factory(m, m.wall((X, -Y), (X, Y)), "Jay")
    factory(m, m.wall((-X, Y), (-X, -Y)), "Pearl")
    crystals(m, m.wall((X, Y), (-X, Y)))
    roof(m)
