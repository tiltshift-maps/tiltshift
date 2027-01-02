"""Montague Street, looking south across the two-storey shop window."""
from art import ashlar, brick, glass, metal, room_window, window

F = 10.271
STEP = -5.30
PLACE = dict(name="Lassen & Hennigs · 114 Montague Street",
             at=[-73.99493794, 40.69476433], angle=-20.05516, group="building",
             view=[0, 8, 9.6, 21.05, 51, -147], frame=365,
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-3.797, -10.27), (-3.34, -10.27),
                           (-3.39, 9.44), (-3.805, 9.44)]])

iron = metal("353134")
sash = metal("443b36")
stone = ashlar("b68c79")
edge = "d1aa90"
shade = "785547"
common = brick("9b6550")
tin = metal("827e79")


def build(m):
    box = m.box

    def block(y, end, base, top):
        def ends(t):
            return -.0002 - .00042*t
        ring = [(ends(y)-3.8025, y), (ends(y)+3.8025, y),
                (ends(end)+3.8025, end), (ends(end)-3.8025, end)]
        m.prism(ring, base, top, common, cap="948e86", bottom=base > 0)

    # Step back the ground floor core to form two real soffits.
    block(-F, STEP, 0, 7.60)
    block(STEP, F-.72, 0, 3.45)
    block(STEP, F, 3.45, 16.34)

    def front(x, z, w, h, paint, depth, start=0):
        box(x, F+start+depth/2, z, w, depth, h, paint)

    front(0, 3.45, 7.60, 12.89, stone, .05)
    for x in (-3.53, 3.53):
        front(x, 0, .54, 3.45, stone, .77, -.72)
        front(x, 0, .56, .25, shade, .12, .05)

    # On the viewer's right the tall stair door sits behind the shop line.
    front(-2.65, 0, 1.22, 3.45, iron, .08, -.72)
    front(-2.65, .18, 1.02, 2.50, "765440", .05, -.64)
    front(-2.65, 2.82, 1.02, .5, glass("455054"), .05, -.64)
    front(-2.65, 0, 1.22, .07, "a99581", .76, -.68)
    front(-1.02, 0, 1.52, 3.45, sash, .75, -.72)
    front(2.02, 0, 2.48, 3.45, sash, .75, -.72)
    front(.26, 0, 1.04, 3.45, iron, .42, -.72)
    front(.26, 0, 1.04, .06, "aba196", .75, -.72)
    for x in (.01, .51):
        front(x, .16, .44, 2.37, window("625a4b"), .04, -.30)
        if m.detail:
            front(x, .91, .44, .06, sash, .04, -.26)
            front(x-.14, .78, .035, .46, edge, .06, -.22)
    front(.26, 2.64, 1.04, .81, iron, .36, -.30)
    front(.26, 2.71, .94, .66, glass("766b57"), .04, .06)

    for x, w, pane in [(-1.02, 1.35, "455255"), (1.42, 1.14, "566264"),
                       (2.62, 1.14, "4c5d62")]:
        front(x, .31, w, 3.07, glass(pane), .05, .03)
        if m.detail:
            front(x, .22, w+.03, .09, tin, .1, .03)
            for z in (.74, 1.18, 1.62):
                front(x, z, w, .035, "98816a", .04, .08)
            front(x, 2.65, w, .05, iron, .04, .08)
    for x in (-1.91,):
        front(x, 0, .26, 3.45, iron, .84, -.72)

    # Projecting cream fascia and leaded outer lights around clear central panes.
    front(0, 3.45, 6.76, .87, iron, .32, .05)
    front(0, 3.53, 6.55, .71, "f8e5af", .04, .37)
    front(0, 4.32, 6.46, 2.76, iron, .12, .05)
    for i, x in enumerate((-2.4, -.8, .8, 2.4)):
        front(x, 4.43, 1.49, 2.09, glass("486072" if i in (1, 2) else "41525a"), .04, .17)
        front(x, 6.60, 1.49, .36, glass("596c74"), .04, .17)
        if i in (0, 3):
            front(x, 4.43, .06, 2.09, iron, .07, .21)
            if m.detail:
                for sign in (-1, 1):
                    for d in (.17, .58):
                        front(x+sign*d, 4.43, .024, 2.09, "bfae88", .03, .21)
                    for z in (4.65, 6.21):
                        front(x+sign*.385, z, .69, .026, "bfae88", .03, .24)
    front(0, 7.08, 6.78, .19, iron, .38, .05)

    for z, h in ((7.95, 2.85), (12.17, 2.38)):
        for x in (-2.27, 0, 2.27):
            front(x, z, 1.45, h, shade, .07, .05)
            front(x, z, 1.25, h, iron, .04, .12)
            pane = room_window("4e626b", x, F, z)
            front(x, z+.09, 1.08, h-.18, pane, .04, .16)
            front(x, z+h*.48, 1.10, .08, sash, .06, .20)
            front(x, z-.15, 1.61, .15, edge, .32, .05)
            for dx in (-.53, .53):
                front(x+dx, z-.38, .2, .23, shade, .21, .05)
                if m.detail:
                    front(x+dx, z-.26, .27, .11, stone, .30, .05)
            for dx in (-.69, .69):
                front(x+dx, z, .13, h, "c29981", .1, .12)
            # Shallow segmented hood over a double-hung sash.
            for j in range(-2, 3):
                front(x+j*.32, z+h, .32, .34-.045*j*j, edge, .24, .05)
            if m.detail:
                front(x, z+h-.06, 1.56, .06, shade, .22, .05)
                front(x, z+h, .22, .4, stone, .09, .29)
                front(x, z+.09, .036, h-.18, sash, .04, .20)
                front(x, z-.13, 1.67, .055, "a97a65", .07, .37)

    for z, w, d, h, tint in [(15.36, 7.59, .18, .13, shade),
                              (15.49, 7.59, .12, .56, sash),
                              (16.05, 7.6, .45, .16, iron),
                              (16.21, 7.6, .56, .18, sash)]:
        front(0, z, w, h, tint, d, .05)
    for i in range(13):
        x = (i-6)*.595
        front(x, 15.55, .17, .5, "644c40", .23, .17)
        if m.detail:
            front(x, 15.89, .25, .16, shade, .14, .40)
            front(x, 15.73, .17, .16, sash, .08, .40)

    # Yard and upper rear wall.
    for y, levels in ((-F, (.87, 4.45)), (STEP, (8.44, 12.44))):
        for z in levels:
            for x in (-2.21, 0, 2.21):
                box(x, y-.04, z, 1.15, .08, 2.04, sash)
                box(x, y-.10, z+.08, .98, .04, 1.88, room_window("506268", x, y, z))
                box(x, y-.11, z-.12, 1.36, .22, .12, "ba9981")
                if m.detail:
                    box(x, y-.14, z+.94, .99, .04, .075, iron)
                    box(x, y-.08, z+2.04, 1.32, .16, .18, shade)

    for y, end, z in ((-F, STEP, 7.60), (STEP, F, 16.34)):
        for x in (-3.7, 3.7):
            box(x, (y+end)/2, z, .18, end-y, .26, shade)
            if m.detail:
                box(x, (y+end)/2, z+.26, .20, end-y, .045, tin)
        box(0, y+.09, z, 7.22, .18, .26, shade)
    box(0, F-.09, 16.34, 7.22, .18, .26, sash)
    for y in (6.54, 6.91):
        box(0, y, 16.34, 7.2, .14, .10, "b9b5aa")
    for x, y, z, w, d in ((-2.57, .48, 16.34, .94, 1.83),
                           (1.67, 2.84, 16.34, 1, 1.23),
                           (1.87, -1.25, 16.34, 1.1, 1.1),
                           (-2.3, -7.46, 7.6, 1.45, 1.58),
                           (.11, -8.45, 7.6, 1.8, 1.1),
                           (2.33, -7.36, 7.6, 1.25, 1.6)):
        box(x, y, z, w+.16, d+.16, .16, sash)
        box(x, y, z+.16, w, d, .56, tin)
        box(x, y, z+.72, w+.05, d+.05, .08, "c0bdb3")
        if m.detail:
            m.column(x, y, z+.8, .35, .05, iron, 12)
            for i in range(-2, 3):
                box(x, y+i*.104, z+.85, .52, .038, .035, tin)
    for x, y in ((.5, .2), (3.17, -4.25), (2.88, -4.39)):
        m.column(x, y, 16.34, .12, .91, iron, 8)
        m.column(x, y, 17.25, .18, .10, tin, 8)
