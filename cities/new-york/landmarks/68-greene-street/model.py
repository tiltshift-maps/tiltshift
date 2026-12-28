"""Greene Street runs to the left in the local facade view toward Spring."""
from art import brick, glass, metal, room_window

PLAN = [(-4.55446, -13.28996), (4.54927, -13.28996),
        (4.55044, -7.52121), (4.55482, 13.29072),
        (3.03319, 13.29072), (-4.549, 13.29068), (-4.55354, -8.87543)]
PLACE = dict(name="68 Greene Street", group="building",
             at=[-74.00068278, 40.72308551], angle=-122.72454,
             view=[0, -13.4, 13, 20.92, 41, 120],
             frame=320, replace=[[0, 0, 2, 2]],
             buildingCut=[[(-4.553, -12.73), (-3.79, -12.73),
                           (-3.79, 13.28), (-4.548, 13.28)]])

IRON = metal("514844")
EDGE = metal("826c60")
BASE = metal("342f30")
RAIL = metal("34605a")
BRICK = brick("87584b")
SILL = metal("a39481")
ROOF = "ded9c9"
F = -13.29


def build(m):
    m.prism(PLAN, 0, 23.29, BRICK, cap=ROOF)
    box = m.box

    def fascia(x, z, w, h, projection, color):
        box(x, F-projection/2, z, w, projection, h, color)

    def pane(x, y, z, w, h, color):
        a, b = x-w/2, x+w/2
        if y > 0:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    # Iron fronts with shallow segmental shoulders and deep shadow reveals.
    fascia(0, 0, 9.09, 23.28, .055, BASE)
    floors = (5.63, 10.17, 14.41, 18.42, 22.13)
    bays = (-3.21, -1.07, 1.07, 3.21)
    for k, (z, top) in enumerate(zip(floors, floors[1:])):
        sill = z+.36
        h = top-sill-.48
        fascia(0, z-.15, 9.08, .35, .34, IRON)
        fascia(0, z+.13, 9.09, .11, .46, EDGE)
        fascia(0, top-.44, 9.08, .31, .27, IRON)
        for x in (-4.26, -2.14, 0, 2.14, 4.26):
            w = .47 if abs(x)>4 else .32
            fascia(x, z+.24, w, top-z-.63, .29, IRON)
            if m.detail:
                fascia(x, z+.26, w+.1, .19, .36, EDGE)
                fascia(x, top-.94, w+.085, .085, .34, EDGE)
                fascia(x, top-.82, w+.16, .18, .39, EDGE)
                fascia(x, top-.65, w+.22, .075, .42, IRON)
                for t in (-1, 1):
                    fascia(x+t*(w/2-.045), z+.49, .038, top-z-1.45, .32, EDGE)
        for j, x in enumerate(bays):
            tint = room_window(("455762", "51616a", "384853")[(j+2*k)%3], x, F+.09, sill)
            pane(x, F-.085, sill, 1.61, h, tint)
            fascia(x, sill+h*.51, 1.65, .065, .14, BASE)
            if m.detail:
                fascia(x, sill, .052, h, .14, BASE)
                fascia(x, sill-.11, 1.77, .095, .31, SILL)
                for t in (-1, 1):
                    fascia(x+t*.822, sill, .065, h, .15, EDGE)
                    # Short curved haunch between each capital and the lintel.
                    u, v = .94, .54
                    for a, b in ((.87,.246), (.75,.106), (.49,.046), (0,.046)):
                        l, r = x+t*u, x+t*a
                        y, back = F-.275, F-.12
                        p, q = top-.42-v, top-.42-b
                        if t > 0:
                            l, r, p, q = r, l, q, p
                        m.quad((l,y,p),(r,y,q),(r,y,top-.40),(l,y,top-.40),IRON)
                        m.quad((l,y,p),(l,back,p),(r,back,q),(r,y,q),EDGE)
                        u, v = a, b
        escape(m, z, top, k)

    # Shop glazing, transoms, entrance pair and a separate outer loft door.
    for j, x in enumerate(bays):
        pane(x, F-.09, .26, 1.78, 4.82, room_window("47616a", x, F, .26))
        fascia(x, .02, 1.94, .26, .25, BASE)
        fascia(x, 3.6, 1.94, .135, .21, IRON)
        if j in (1,3):
            fascia(x, 2.87, 1.84, .115, .215, BASE)
            fascia(x, .23, .082, 2.7, .19, BASE)
            if m.detail:
                for t in (-1,1):
                    fascia(x+t*.12, 1.02, .037, .76, .244, SILL)
        if m.detail:
            fascia(x, 3.73, .075, 1.38, .2, IRON)
    for x in (-4.27,-2.14,0,2.14,4.27):
        box(x,F-.19,.06,.46,.37,.78,IRON)
        m.column(x,F-.225,.84,.182,4.12,BASE,10,upper=.145)
        box(x,F-.21,4.91,.5,.42,.25,EDGE)
        if m.detail:
            for z in (.83,1,4.67,4.81):
                m.column(x,F-.225,z,.217,.078,EDGE,10)
    fascia(0, 5.08, 9.08, .41, .37, BASE)
    fascia(0, 5.43, 9.08, .105, .55, EDGE)

    # Four inset frieze panels, large consoles and a second row of modillions.
    for z, h, d, c in ((21.99,.13,.4,EDGE),(22.12,1.07,.33,IRON),
                       (22.99,.17,.64,BASE),(23.16,.17,.79,EDGE),
                       (23.33,.16,.87,IRON)):
        fascia(0,z,9.09,h,d,c)
    for x in bays:
        fascia(x,22.26,1.64,.57,.35,BASE)
        if m.detail:
            fascia(x,22.32,1.45,.43,.37,IRON)
            for i in range(-2,3):
                fascia(x+i*.346,22.81,.135,.2,.58,EDGE)
    for x in (-4.27,-2.14,0,2.14,4.27):
        fascia(x,22.19,.235,.8,.51,EDGE)
        fascia(x,22.57,.33,.43,.68,IRON)
    roof(m)
    for k, z in enumerate((.6,6.43,10.97,15.21,19.22)):
        for x in (-2.92,0,2.92):
            pane(x,13.32,z,1.54,2.43,room_window("485862",x,13.32,z))
            if m.detail:
                box(x,13.38,z-.1,1.82,.2,.12,SILL)
                box(x,13.36,z+2.43,1.84,.15,.19,"69463d")
                box(x,13.36,z+1.17,1.55,.1,.072,BASE)


def escape(m, z, top, k):
    y = F-1.32
    m.box(.96,F-.755,z+.22,4.22,1.18,.105,RAIL)
    for h in (.35,1.27):
        m.box(.96,y,z+h,4.25,.06,.057,RAIL)
    for i in range(6):
        x = -1.14+.84*i
        m.box(x,y,z+.32,.055,.065,.98,RAIL)
        if m.detail and i < 5:
            for a,b in ((.39,1.25),(1.25,.39)):
                m.beam((x,y,z+a),(x+.84,y,z+b),.025,RAIL,4)
    for x in (-1.14,3.06):
        m.box(x,y+.55,z+1.27,.06,1.11,.057,RAIL)
        if m.detail:
            m.beam((x,y,z+.26),(x,F-.26,z-.6),.045,RAIL,4)
            for a,b in ((.38,1.25),(1.25,.38)):
                m.beam((x,y,z+a),(x,F-.25,z+b),.027,RAIL,4)
    if k < 3:
        for x in (-.98,-.46):
            m.box(x,y-.055,z+.28,.052,.06,top-z,RAIL)
        if m.detail:
            for i in range(1,14):
                m.box(-.72,y-.055,z+.28+i*(top-z)/14,.52,.05,.04,RAIL)


def roof(m):
    z = 23.29
    for x in (-4.44,4.44):
        m.box(x,0,z,.195,26.56,.32,BRICK,top="b6aca0")
    m.box(0,13.17,z,8.7,.22,.32,BRICK)
    # Brick upstand visible over the shorter neighbor.
    m.box(-4.02,-11.67,z,1.02,2.98,1.36,BRICK)
    m.box(-4.02,-11.67,z+1.36,1.05,3.02,.115,"93877c")
    for x,y in ((-3.65,1.5),(-3.65,7.05),(3.55,11.6)):
        m.column(x,y,z,.19,.54,IRON,8)
        m.column(x,y,z+.54,.26,.12,SILL,8)
    if m.detail:
        for i in range(1,18):
            m.box(0,-13.1+i*1.45,z,8.66,.039,.024,"c4c1b7")
