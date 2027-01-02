"""Rhinelander through loft. Local -Y looks out onto Broadway."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="477–479 Broadway", group="building",
             at=[-74.00060774, 40.72162076], angle=57.077,
             replace=[[0, 0, 2, 2]], view=[0, -26, 10, 20.12, 36, -87],
             frame=340)

iron = "e6dcc9"
edge = "fff3da"
shade = "b3a593"
reveal = "796e63"
sash = metal("93887a")
pitch = 2.59


def elevation(m, front):
    side = 1 if front else -1
    face = -30.4 * side

    def pt(x, z, out):
        return (side*x, face-side*out, z)

    def block(x, z, w, h, out, tint, start=-.02):
        assert w > 0 and h > 0 and out > start
        m.box(*pt(x, z, (start+out)/2), w, out-start, h, tint)

    def panel(x, z, w, h, out, tint):
        assert min(w, h) > 0
        a, b = x-w/2, x+w/2
        m.quad(pt(a, z, out), pt(b, z, out), pt(b, z+h, out),
               pt(a, z+h, out), tint)

    def opening(x, z, h, paint):
        # Straight lintel between two quarter-round shoulders. The nested
        # profiles model the dark return and projecting cast archivolt.
        def path(r, out):
            run = .68
            n = 4 if m.detail else 1
            def bend(sign, i):
                t = pi*i/(2*n)
                return pt(x+sign*(run+r*cos(t)), z+h-.30+r*sin(t), out)
            return ([pt(x-run-r, z, out)] +
                    [bend(-1, i) for i in range(n+1)] +
                    [bend(1, i) for i in reversed(range(n+1))] +
                    [pt(x+run+r, z, out)])

        a = path(.30, .035)
        for u, v in zip(a[1:], a[2:]):
            m.tri(a[0], v, u, paint)
        layers = [(.35, .17, reveal), (.41, .18, shade),
                  (.45, .24, edge), (.49, .11, iron)] if m.detail else [(.46, .18, shade)]
        for r, depth, color in layers:
            b = path(r, depth)
            for i in range(len(a)-1):
                m.quad(a[i], a[i+1], b[i+1], b[i], color)
            a = b

    # Recessed shop glazing, flush transoms and twin-leaf entrances.
    block(0, 5.29, 15.94, .63, .24, iron)
    block(0, 5.92, 15.95, .19, .42, edge)
    for j in range(6):
        x = (j-2.5)*pitch
        door = j in ((3, 5) if front else (1, 4))
        sill = .38 if door else .72
        panel(x, sill, 2.32, 5.29-sill, .04, room_window("364651", x, face, .82))
        block(x, 0, 2.31, sill, .13, sash if door else shade)
        block(x, 4.11, 2.32, .15, .16, sash, .02)
        if door:
            block(x, sill, .11, 4.11-sill, .15, sash, .01)
            if m.detail:
                for off in (-.15, .15):
                    block(x+off, 1.02, .045, .55, .21, metal("cfb078"), .01)
        elif m.detail:
            block(x, sill, 2.3, .08, .18, iron, .01)
            panel(x, .14, 1.97, .43, .15, reveal)
    for j in range(7):
        x = (j-3)*pitch
        main = j % 3 == 0
        block(x, 0, .41 if main else .29, 5.29, .32 if main else .23, iron)
        if m.detail and main:
            block(x, .1, .32, .65, .39, shade, .30)
            block(x, .82, .16, 4.16, .37, edge, .29)

    for level, (base, top) in enumerate(((6.11, 10.98), (10.98, 15.12),
                                          (15.12, 18.69), (18.69, 21.95))):
        sill = base+.11
        h = top-sill-.75
        block(0, top-.21, 15.94, .21, .34 if front else .26, shade)
        if m.detail:
            block(0, top-.12, 15.95, .095, .39, edge, .31 if front else .23)
        for j in range(6):
            x = (j-2.5)*pitch
            tint = ("4c606c", "516473", "40525f")[(level+2*j+j//2) % 3]
            pane = room_window(tint, x, face, sill+.2)
            if front:
                opening(x, sill, h, pane)
            else:
                panel(x, sill, 2.11, h, .04, pane)
                if m.detail:
                    block(x, sill+h, 2.22, .11, .19, shade)
            panel(x, sill+.49*h, 2 if front else 2.12, .085, .093, sash)
            if m.detail:
                panel(x, sill, .056, h, .078, iron)
                block(x, base, 2.12, .105, .28, edge)
        for j in range(7):
            x = (j-3)*pitch
            if j % 3 == 0:
                block(x, base, .31, top-base-.21, .29, iron)
                if m.detail:
                    block(x, sill, .115, h, .34, edge, .26)
                    block(x, top-.64, .25, .42, .37, shade, .25)
            elif front:
                neck = sill+h-.34
                m.column(*pt(x, base, .19), .169, neck-base, iron, 10 if m.detail else 6)
                m.column(*pt(x, neck, .19), .17, .27, shade, 8, upper=.25)
                block(x, neck+.27, .48, .10, .43, edge)
                if m.detail:
                    for z in [base+.16, neck-.09]+([sill+.31*h] if level < 2 else []):
                        m.column(*pt(x, z, .19), .199, .07, edge, 10)
                    block(x, top-.51, .24, .29, .27, shade, .08)
            else:
                block(x, base, .27, top-base-.21, .16, iron)

    block(0, 21.95, 15.94, .78, .26, iron)
    block(0, 22.73, 15.95, .27, .88 if front else .52, edge)
    if front:
        block(0, 22.19, 15.93, .11, .41, shade, .23)
        for j in range(-12, 13):
            strong = j % 12 == 0
            block(j*.645, 21.98 if strong else 22.33, .31 if strong else .17,
                  .75 if strong else .4, .82 if strong else .72, iron, .24)
            if m.detail:
                block(j*.645, 22.51, .22, .14, .79, edge, .69)
        if m.detail:
            for j in range(-48, 49):
                block(j*.16, 22.07, .093, .119, .34, edge, .24)


def build(m):
    deck = 22.74
    m.box(0, 0, 0, 15.95, 60.8, deck, brick("90685a"), top="c9c5ba", bottom=False)
    for sign in (-1, 1):
        m.box(0, sign*30.35, 0, 15.948, .14, deck, iron, top=False, bottom=False)
        m.box(sign*7.875, 0, deck, .2, 60.74, .26, "a69989")
    elevation(m, True)
    elevation(m, False)

    # CityGML roof enclosure corrected to the same datum as the walls.
    m.box(5.25, 26.02, deck, 5.43, 2.76, 3.98, "a29886", bottom=False)
    m.box(5.20, 26.02, 26.72, 5.54, 2.90, .18, "ebe4d4")
    for y in (-8, 4):
        m.box(-3.68, y, deck, 3.64, 7.9, .29, metal("827e76"), bottom=False)
        m.box(-3.68, y, 23.03, 3.37, 7.63, .09, glass("465663"))
        if m.detail:
            for i in range(-3, 4):
                m.box(-3.68, y+i*1.06, 23.12, 3.42, .075, .06, metal("aca99f"))
    for y in (-1, 1.45, 3.9, 13.3, 16.1):
        for x in (2.18, 4.42, 6.50):
            if y > 10 and x < 4:
                continue
            m.box(x, y, deck, 1.38, 1.81, .23, "686963", bottom=False)
            m.box(x, y, 22.97, 1.22, 1.63, .85, metal("e2ded1"))
            if m.detail:
                m.column(x, y, 23.82, .48, .06, metal("545c5b"), 10)
                m.column(x, y, 23.88, .14, .04, "a6ada9", 8)
    m.box(6.48, -17, deck, 2.27, 4, 1.45, "968b7e", top="666863")
