"""The pale eastern factory of the Ironworks group, facing West 25th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Ironworks at 511 West 25th Street", group="building",
             at=[-74.00387586, 40.74951782], angle=-29,
             replace=[[0, 0, 2, 2]], view=[.5, -4, 19, 19.27, 49, -2])

ivory, cast, lip = brick("ddd5c5"), "e6dfcf", "f5eddb"
wash, roof = "b9b2a6", "d2cec1"
iron, recess = metal("30383d"), "464548"


def build(m):
    sw, se = (-14.45, -17.13), (15.59, -17.05)
    ne, nw = (15.55, 9.58), (-14.50, 9.51)
    # The rear annex fills the space beneath the shadowed slot on the block.
    m.prism([nw, ne, (15.82, 13.73), (15.91, 15.50), (-14.53, 15.63)],
            0, 5.6, wash, "777675")
    m.prism([sw, se, ne, nw], 0, 35, ivory, roof)
    m.prism([sw, se, (15.58, -10.34), (-7.55, -10.37), (-7.58, -4.38),
             (-8.42, -4.42), (-8.43, -1.43), (-14.45, -1.40)],
            35, 38.9, ivory, roof)
    m.prism([(-14.47, 3.66), (-11.03, 3.64), (-11.08, 9.54), nw],
            35, 38, wash, roof)

    front = m.wall(sw, se)
    piers = [.34, 5.95, 12, 18.04, 24.09, 29.7]
    for i, x in enumerate(piers):
        h = 41.85 if i in (0, 1, 4, 5) else 39.22
        front.box(x, 0, .6, .39, h, cast, .12)
        front.box(x, h-.36, .71, .54, .36, lip, .15)
        for z in (12.85, 28.94):
            if z > 20 and i in (0, 5):
                continue
            front.box(x, z-.84, .69, .49, .84, cast, .25)
            if m.detail:
                for k in range(3):
                    front.box(x, z-.38+k*.15, .75, .56+.09*k, .09, lip, .28)
                front.panel(x, z-.76, .42, .29, wash, .52)
    for x, z, w in ((15.02, 12.85, 30.1), (15.02, 28.94, 19),
                    (15.02, 38.65, 18.65)):
        front.box(x, z, w, .84, .24, lip, .34)
        if m.detail:
            front.box(x, z-.13, w, .63, .13, wash, .3)
            if z == 28.94:
                for j in range(52):
                    front.box(6.12+j*.349, z-.31, .18, .34, .21, cast, .41)

    # Screen pediments, including the sloping inset field within each crown.
    for x, peak in ((3.14, 43), (26.9, 42.9)):
        front.box(x, 38.9, 5.59, 4.56, peak-40.05, ivory, -2.22, roof)
        for w, z, out, paint in ((2.83, peak-1.17, .18, cast),
                                  (2.26, peak-1.57, .23, wash),
                                  (2.06, peak-1.76, .27, brick("cfc5b4"))):
            front.panel(x, 38.94, 2*w, z-38.94, paint, out)
            a, b, c = (front.pt(x+dx, zz, out) for dx, zz in
                       [(-w, z), (0, z+1.15), (w, z)])
            m.tri(a, c, b, paint)
            if w == 2.83:
                back = [front.pt(x+dx, zz, -4.5) for dx, zz in
                        [(-w, z), (0, z+1.15), (w, z)]]
                m.tri(*back, wash)
                for u, v, p, q in ((a,b,back[0],back[1]), (b,c,back[1],back[2])):
                    m.quad(u, v, q, p, roof)
            if m.detail and w == 2.06:
                for dx in (-.68, .68):
                    front.box(x+dx, 39, .12, .1, z-38.35, cast, .3)

    def sash(wall, x, z, width, n, side=False):
        tint = room_window("496071" if side else "40576a", *wall.pt(x, z))
        for sign in (-1, 1):
            wall.panel(x+sign*(width/2+.055), z, .11, 2.68, recess, .095)
        wall.panel(x, z-.1, width+.22, .1, recess, .095)
        wall.panel(x, z, width, 2.68, tint, .095)
        for j in range(1, n):
            wall.panel(x-width/2+j*width/n, z, .15, 2.7, iron, .215)
        if m.detail:
            wall.box(x, z-.21, width+.39, .35, .15, cast, .12)
            wall.panel(x, z+2.7, width+.2, .14, wash, .14)
            for dz in ((.78, 1.65) if side else (1.21,)):
                wall.panel(x, z+dz, width, .08, iron, .265)
            if side:
                for j in range(n):
                    wall.panel(x-width/2+(j+.5)*width/n, z, .06, 2.68, iron, .21)
            else:
                for j in range(1, n):
                    wall.box(x-width/2+j*width/n, z, .06, .12, 2.68, "73716a", .235)

    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        x, w = (a+b)/2, b-a-.91
        for floor in range(8):
            sash(front, x, 5.55+4.04*floor, w, 3 if i in (0, 4) else 4)
        # Shops flanking the dark lobby recess and loading entrance.
        front.panel(x, .04, w+.25, 4.45, recess, .07)
        entry = i in (0, 3)
        front.panel(x, .12, w-(.7 if entry else .04), 4.12,
                    glass("263b47" if entry else "74929c"), .12)
        front.box(x, 4.47, w+.44, .7, .27, cast, .24)
        front.panel(x, 3.13, w, .15, iron, .19)
        if entry:
            front.box(x, 3.96, w, 1.03, .17, iron, .47)
            for dx in (-1.22, 0, 1.22):
                front.box(x+dx, .05, .12, .19, 3.07, iron, .22)
            if m.detail:
                for dx in (-.21, .21):
                    front.box(x+dx, 1, .055, .08, .83, lip, .36)
        else:
            for j in range(1, 4):
                front.panel(x+(j-2)*w/4, .11, .11, 4.15, iron, .18)
            front.panel(x, .04, w, .33, wash, .2)

    for side, start in ((m.wall(se, ne), 1), (m.wall(nw, sw), 4)):
        for floor in range(start, 8):
            z = 5.55+4.04*floor
            for x in (10.28, 16.42):
                if floor < 7:
                    sash(side, x, z, 5.25, 4, True)
            if m.detail and floor < 7:
                for x in (3.55, 23):
                    side.panel(x, z, 5.36, 2.7, "d6cebf", .05)
    back = m.wall(ne, nw)
    for floor in range(7):
        for x in (3.38, 9.35, 15.32, 21.29, 27.26):
            sash(back, x, 6.04+floor*4.04, 4.78, 4, True)

    # Coped edges of the lower flat roof and the street terrace.
    for x,y,w,d,z in ((2.1,9.4,26.3,.27,35), (15.39,-.47,.26,19.68,35),
                      (-14.29,1.12,.27,5,35), (.56,-16.9,17.8,.23,38.9),
                      (15.4,-13.7,.25,6.5,38.9), (-14.28,-9.25,.26,15.4,38.9)):
        m.box(x, y, z, w, d, .42, wash, top=lip)

    # Flue at the High Line corner, with a dark bore and hoop bands.
    m.column(14.38, 8.42, 5.6, 1.29, 34.8, brick("ad8158"), 16, 1.02)
    m.column(14.38, 8.42, 40.4, 1.16, .28, "c49c75", 16)
    m.column(14.38, 8.42, 40.68, .89, .04, "393431", 16)
    if m.detail:
        for z in (35.3, 38.55, 39.88):
            m.column(14.38, 8.42, z, 1.1, .1, iron, 16)

    # Elevated reservoir above the west service rooms.
    for x in (-9.2, -5.6):
        for y in (1.85, 5.45):
            m.box(x, y, 35, .29, .29, 2.3, iron)
        if m.detail:
            m.beam((x, 1.85, 35), (x, 5.45, 37.3), .08, iron)
            m.beam((x, 5.45, 35), (x, 1.85, 37.3), .08, iron)
    m.box(-7.4, 3.65, 37.3, 4.8, 4.8, .28, iron)
    m.column(-7.4, 3.65, 37.58, 2.35, 4.42, "ad8766", 16)
    m.column(-7.4, 3.65, 42, 2.56, .87, "926c51", 16, .16)
    if m.detail:
        for z in (37.9, 38.6, 39.6, 40.6, 41.76):
            m.column(-7.4, 3.65, z, 2.39, .083, iron, 16)
    for x,y,z in ((-1, 4, 35), (-2, -8, 35),
                  (-11.5, -7, 38.9)):
        m.box(x, y, z, 2.7, 2.18, .52, wash, top=iron)
        if m.detail:
            for j in range(5):
                m.box(x, y-.8+j*.4, z+.52, 2.43, .14, .09, metal("969891"))
    for x, y in ((5, 5), (8, -.5), (9, -6)):
        m.column(x, y, 35, .39, .78, wash, 8)
        m.column(x, y, 35.78, .52, .13, iron, 8)
