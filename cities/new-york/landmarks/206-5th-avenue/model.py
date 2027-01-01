"""Two commercial fronts of a through lot on the west side of Fifth."""
from math import sin, cos, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="206 Fifth Avenue", at=[-73.98880021, 40.74321332],
             group="building", angle=-28.25, view=[7, 0, 8.6, 20.15, 66, -45],
             replace=[[0, 0, 1.2, 1.2]])
# South follows command 200 including its roof-house break points.
# North follows 208's actual returns with millimetres of rounding clearance.
PLAN = [(-14.721, -4.989), (-10.387, -5.001), (-5.019, -4.955),
        (17.352, -4.996), (17.342, 2.939), (16.412, 2.938),
        (16.404, 3.359), (-17.699, 3.337)]
stone, cream, shadow = ashlar("d6c5ad"), "ebd9bf", "a3907d"
iron, black = metal("393639"), "26242a"
red, brown = brick("984f46"), "71423b"


def frontage(m, w, fifth):
    c = w.length / 2
    width = w.length - .08
    face = stone if fifth else red

    def block(x, z, span, height, paint, depth=.12, out=.09):
        w.box(c+x, z, span, depth, height, paint, out)

    def pane(x, z, span, height, pair=False, tint="526574"):
        # One room behind both halves of a paired sash.
        mat = room_window(tint, *w.pt(c+x, z-.4 if fifth else z))
        w.panel(c+x, z, span, height, black, .075)
        w.panel(c+x, z+.09, span-.17, height-.18, mat, .105)
        if pair:
            block(x, z, .105, height, iron, .08, .15)
        if m.detail:
            for f in (.36, .7) if fifth else (.57,):
                block(x, z+height*f, span-.12, .052, iron, .065, .145)
            block(x, z-.055, span+.09, .085, shadow if fifth else brown, .21)

    def diamond(x, z, r, color):
        m.quad(*(w.pt(c+x+dx, z+dz, .237) for dx, dz in
                 [(0, -r), (r, 0), (0, r), (-r, 0)]), color)

    block(0, 0, width, 20.95, face, .08, .015)
    # Retail, two separate doors on Fifth, corner entry on Broadway.
    bay = (width-1.04)/3
    block(0, .02, 3*bay, 6.62, iron, .05, .045)
    if fifth:
        for x in (-2.64, 2.83):
            pane(x, .08, 1.08, 2.86, tint="354651")
            if m.detail:
                block(x+.33, .95, .045, .72, cream, .06, .24)
        pane(.09, .51, 4.15, 2.27, True, "445562")
        block(.54, 2.3, 5.72, .64, black, .79, .47)
    else:
        pane(2.97, .06, 1.49, 2.88)
        for x in (-2.44, .62):
            pane(x, .36, 2.99, 2.44, True)
        block(0, 2.76, 3*bay, .62, iron, .82, .47)
    for sign in (-1, 1):
        x = sign*(width/2-.26)
        block(x, 0, .52, 7.2, stone, .21)
        block(x, 0, .54, .58, shadow, .27)
        block(x, 6.48, .55, .29, cream, .39, .16)
        if m.detail:
            for d in (-.15, .15):
                block(x+d, .6, .058, 5.88, cream, .06, .22)
    for j in (-1, 0, 1):
        x = j*bay
        size = (2.98 if not j else (3*bay-2.98)/2) if fifth else bay
        if fifth and j:
            x = j*(1.49+size/2)
        pane(x, 3.55, size-.08, 2.71, not fifth, "425463")
        if m.detail:
            block(x, 5.67, size, .09, black, .12, .19)
    for x in (-1, 1):
        pos = x*(1.49 if fifth else bay/2)
        block(pos, 3.38, .17, 3.09, iron, .28)
        block(pos, 5.97, .26, .45, black, .33, .16)
    block(0, 6.55, width, .7, stone, .23, .153)
    block(0, 7.23, width, .17, cream, .54, .18)
    if m.detail:
        for j in range(-15, 16):
            block(j*.24, 7.055 if fifth else 6.64, .096, .17 if fifth else .5,
                  cream, .13, .29)

    if fifth:
        for k, (z, h) in enumerate([(7.49, 3.12), (11.76, 2.98), (15.89, 2.83)]):
            for j in (-1, 0, 1):
                pane(j*2.43, z, 1.34 if j else 2.59, h, not j,
                     ("607483", "475b68", "768895")[(j+k)%3])
            for x in (-1.54, 1.54):
                block(x, z, .41, h, stone, .18)
            if k < 2:
                for dz in (0, .92):
                    block(0, z+h+dz, 6.53, .12, cream, .28)
                if m.detail:
                    for dz in (.21, .78):
                        block(0, z+h+dz, 6.5, .045, shadow)
                    for x in (-1.54, 1.54):
                        block(x, z+h+.13, .46, .78, shadow)
                        diamond(x, z+h+.5, .2, cream)
        # Swag frieze and modillion cornice below a clipped gable.
        block(0, 18.76, 6.55, .18, cream, .29)
        block(0, 19.04, 7.57, .56, shadow)
        block(0, 19.67, width, .21, cream, .45)
        block(0, 19.88, width, .62, shadow, .26)
        for j in range(-8, 9):
            block(j*.46, 19.9, .17, .57, stone, .44, .28)
            if m.detail:
                block(j*.46, 20.31, .25, .17, cream, .55, .32)
        if m.detail:
            for j in range(-4, 5):
                diamond(j*.86, 19.36, .19, cream)
                if j < 4:
                    path = [w.pt(c+j*.86+t*.215, 19.44-.22*sin(t*pi/4), .21)
                            for t in range(5)]
                    for a, b in zip(path, path[1:]):
                        m.beam(a, b, .046, cream, 4)
        block(0, 20.49, width, .19, cream, .75, .29)
        block(0, 20.68, width, .12, stone, .87, .32)
        block(0, 20.8, width, .2, stone, .29)
        for sign in (-1, 1):
            a, b = sorted((sign*.48, sign*3.22))
            za, zb = (21.79, 20.92) if sign>0 else (20.92, 21.79)
            m.quad(w.pt(c+a, 20.8, .18), w.pt(c+b, 20.8, .18),
                   w.pt(c+b, zb, .18), w.pt(c+a, za, .18), stone)
            m.quad(w.pt(c+b, 20.8, -.13), w.pt(c+a, 20.8, -.13),
                   w.pt(c+a, za, -.13), w.pt(c+b, zb, -.13), stone)
            m.quad(w.pt(c+a, za, .18), w.pt(c+b, zb, .18),
                   w.pt(c+b, zb, -.13), w.pt(c+a, za, -.13), cream)
            m.beam(w.pt(c+a, za, .23), w.pt(c+b, zb, .23), .116, cream, 4)
        block(0, 20.8, .96, 1.14, stone, .26)
        block(0, 21.89, 1.12, .16, cream, .44, .2)
    else:
        # Iron balcony extends across the third-floor openings.
        block(0, 7.39, width-.73, .13, iron, .74, .31)
        for z in (7.6, 8.29):
            block(0, z, width-.8, .06, black, .075, .66)
        for i in range(-20, 21, 1 if m.detail else 4):
            block(i*.195, 7.49, .039, .82, iron, .05, .66)
        for k, z in enumerate((7.64, 11.75, 15.93)):
            for j in (-1, 0, 1):
                if k == 2:
                    if j:
                        pane(j*2.35, z, 2.02, 2.68, True)
                    else:
                        for x in (-.65, .65):
                            pane(x, z, 1.24, 2.68)
                else:
                    pane(j*2.88, z, 1.64 if j else 2.37, 3.12-k*.22, not j)
            for x in ((-3.99, 3.99) if k == 2 else (-3.99, -1.64, 1.64, 3.99)):
                block(x, z-.14, .62, 3.59-k*.2, red, .22)
                block(x, z+3.36-k*.2, .73, .24, brown, .35, .14)
            block(0, z+3.61-k*.2, width, .17, brown, .36)
        block(0, 19.41, width, .14, brown, .4)
        for j in range(-9, 10):
            x = .408*j
            w.panel(c+x, 19.58, .245, .72, brown, .095)
            if m.detail:
                for k in range(6):
                    a, b = k*pi/6, (k+1)*pi/6
                    m.tri(w.pt(c+x, 20.3, .095),
                          w.pt(c+x+.123*cos(a), 20.3+.16*sin(a), .095),
                          w.pt(c+x+.123*cos(b), 20.3+.16*sin(b), .095), brown)
        block(0, 20.67, width, .31, iron, .48, .15)


def build(m):
    m.prism(PLAN, 0, 20.88, brick("986458"), cap="956e66")
    frontage(m, m.wall(PLAN[3], PLAN[4]), True)
    frontage(m, m.wall(PLAN[-1], PLAN[0]), False)
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 20.88, wall.length-.12, .14, .32, brown, -.08)
    # Registered service house, retaining the small re-entrant corner.
    house = [(0.154, -4.943), (6.977, -4.966), (7.014, -1.469),
             (5.169, -1.468), (5.219, -2.221), (.101, -2.204)]
    m.prism(house, 20.88, 23.4, brick("92655a"), cap=metal("777674"))
    m.box(8.08, -4.42, 20.88, .86, .92, 2.27, ashlar("aba298"))
    m.box(8.08, -4.42, 23.15, .98, 1.04, .16, shadow)
    for x, y, length in [(-12.46,-3.41,3.4), (-6.46,-3.27,4.75), (11.44,-3.16,3.4)]:
        m.box(x, y, 20.88, length, 1.85, .31, iron)
        if x < -10:
            for i in (-1, 0, 1):
                m.box(x+i*1.08, y, 21.19, .98, 1.22, .68, metal("a8a49c"))
                m.column(x+i*1.08, y, 21.87, .37, .08, iron, 10)
        else:
            m.box(x, y, 21.19, length-.22, 1.64, .41, glass("71818a"))
            if m.detail:
                for i in range(-2, 3):
                    m.box(x+i*length/5, y, 21.6, .06, 1.67, .06, iron)
    if m.detail:
        for x in (-9, -3, 3, 9):
            m.box(x+.54, 2.46, 20.88, 5.96, .22, .16, shadow)
        for x in (-10, -2, 8, 13):
            m.column(x+.54, .82, 20.88, .18, .53, iron, 8)
            m.column(x+.54, .82, 21.41, .24, .09, shadow, 8)
