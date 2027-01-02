"""Fulton Greene. Local +Y faces Fulton Street."""
from art import clear_glass, glass, metal, room_window

PLACE = dict(name="Fulton Greene", group="tower", at=[-73.97983431, 40.68823864],
             angle=-29.325212, replace=[[0, 0, 4, 4]], view=[-1, 3, 37, 18.85, 54, -120], frame=320)

FRONT = 11.046
ROOF = 71.628
STEP = (ROOF - 7.8) / 21
INK = metal("232833")
COPPER = metal("af5940")
ZINC = metal("68727f")
SLAB = "c4b6a4"
GLASS = clear_glass("a0c2cf")


def balcony(m, wall, x, z, width, depth=1.08):
    wall.box(x, z-.19, width, depth+.04, .19, SLAB, depth/2-.02)
    # Frameless glass returns seated directly on the slab.
    a, b = x-width/2+.04, x+width/2-.04
    for l, r in [(wall.xy(a), wall.xy(a, depth-.04)),
                 (wall.xy(a, depth-.04), wall.xy(b, depth-.04)),
                 (wall.xy(b, depth-.04), wall.xy(b))]:
        edge = m.wall(l, r)
        edge.panel(edge.length/2, z, edge.length, 1, GLASS, 0)
    if m.detail:
        wall.box(x, z+.98, width, .055, .05, "76848c", depth-.04)
        for s in (a, x, b):
            wall.panel(s, z, .05, 1, "83959d", depth-.02)


def opening(m, wall, s, z, w, h, balcony_door=False):
    color = room_window("415468", *wall.pt(s, z))
    if m.detail:
        wall.panel(s, z-.09, w+.22, h+.19, INK, .06)
        wall.panel(s, z, w, h, color, .092)
        if w > 1.6:
            for u in ([-w/6, w/6] if w > 2.5 else [0]):
                wall.panel(s+u, z, .07, h, INK, .12)
        if balcony_door:
            wall.box(s, z+h, w+.24, .22, .1, INK, .09)
    else:
        wall.panel(s, z, w, h, color, .07)


def facade(m, wall, z, bays, cool=False):
    wall.panel(wall.length/2, z+STEP-.14, wall.length, .14, INK, .03)
    last = .08
    for x, width, deck in bays + [(wall.length, 0, 0)]:
        if m.detail:
            gap = x-width/2-last-.26
            count = max(0, round(gap/.32))
            for i in range(count):
                s = last+.13+gap*(i+.5)/count
                tones = ("87929e", "505965") if cool else ("da885b", "8d4538")
                wall.panel(s, z, .105, STEP-.16, metal(tones[i%2]), .054)
        if not width:
            break
        last = x+width/2
        opening(m, wall, x, z+(.09 if deck else .36), width,
                2.55 if deck else 2.28, deck)
        if deck:
            balcony(m, wall, x, z, deck)


def build(m):
    # Profile the east flank around the garden, shoulder and projecting fins
    # of 66 Rockwell. Resume the survey line above the shoulder.
    west = [(-15.806, FRONT), (-15.740, -4.891), (-12.818, -7.037)]
    tip = (13.682, -15.378)
    east = (13.537, FRONT)
    base = west + [(13.63, -15.362), (13.535, FRONT)]
    m.prism(base, 0, 7.8, "262933", False)
    m.prism(base, 7.8, 11.7, COPPER, False)
    m.prism(west + [tip, (13.63,-6), (13.51,-5.82), (13.53,8.32), east],
            11.7, 22.3, COPPER, False)
    m.prism(west + [tip, (13.63,-6), (13.37,-5.82), (13.27,8.69),
                    (13.535,8.72), east], 22.3, 46.2, COPPER, False)
    # A staircase of projecting copper rooms in front of the zinc crown.
    shoulder = 7.8+14*STEP
    m.prism(west + [tip, east], 46.2, shoulder, COPPER, "a39d95")
    back = 7.65
    m.prism([(-15.792,back), *west[1:], tip, (13.555,back)],
            shoulder, ROOF, ZINC, "aaa9a5")
    street = m.wall(east, west[0])
    upper = m.wall((east[0], back), (-15.792,back))
    bays = [(2.7,3.18,3.62), (8.65,3,3.45), (12.96,1.48,0),
            (17.22,3,3.5), (21.49,1.52,0), (26.1,3.04,3.62)]
    for i, (x,w,_) in enumerate(bays):
        opening(m, street, x, 4.6, w, 2.85)
        opening(m, street, x, .12, w+.34, 3.75)
        if m.detail:
            street.panel(x, 2.92, w+.34, .1, INK, .135)
            if i in (0,3):
                for d in (-.15,.15):
                    street.box(x+d, .85, .05, .08, 1.05, "bfac8d", .15)
    street.box(2.83, 3.44, 5.25, 1.95, .34, INK, .92)
    if m.detail:
        for i in range(1,6):
            street.panel(14.67, 1.33*i, 29.3, .032, "484c55", .017)
    rear = m.wall(west[2], tip)
    upper_bays = [(3.35,4.75,6), (8,1,0), (9.33,1,0), (12.62,2.68,3.42),
                  (16.13,1,0), (17.94,1,0), (19.3,1,0), (22.65,2.58,3.33),
                  (26.99,1.36,0)]
    for k in range(21):
        z = 7.8+k*STEP
        if k < 14:
            facade(m, street, z, bays)
        else:
            span = [17.85,15.27,10.5,6.76,0,0,0][k-14]
            if span:
                m.box(east[0]-span/2, (FRONT+back)/2, z, span, FRONT-back,
                      STEP, COPPER, top="b4aca0")
                row = [(2,1.15,0),(4.88,1.72,0),(8,1,0),(9.33,1,0),
                       (12.1,1.1,0),(14.16,1,0),(16.45,1,0)]
                facade(m, m.wall(east,(east[0]-span,FRONT)),z,
                       [b for b in row if b[0]+b[1]/2<span])
            facade(m, upper, z, [b for b in upper_bays if b[0]-b[1]/2>span], True)
            end = [29,17.85,15.27,10.5,6.76,0,0][k-14]
            if end:
                street.panel((end+span)/2,z,end-span,.97,GLASS,-.09)
        if k >= 5:
            for j in range(8):
                opening(m, rear, 2+j*3.38, z+.4, 1.55 if j%3==1 else 2.16, 2.15)
            if m.detail:
                rear.panel(rear.length/2,z+STEP-.14,rear.length,.14,INK,.028)
        if k >= 13:
            side = m.wall(tip, east if k==13 else (13.555,back))
            for j in range(5):
                opening(m, side, 2.5+j*4.21, z+.38, 1.85, 2.2)
    # East lift head, service spine and recessed plant on the flat roof.
    m.box(9.6, 1.4, ROOF, 4.65, 6.3, 4.3, "858581", top="b7b6af")
    m.box(2, -1, ROOF, 10.55, 3.7, 2.34, ZINC)
    for x in (-10,-6,-2,2,6):
        m.box(x,-4.6,ROOF,2.75,1.92,1.26,"9a9b99",top="d4d2c8")
        if m.detail:
            for dx in (-.65,.65):
                m.column(x+dx,-4.6,ROOF+1.26,.51,.14,INK,10)
    for edge in m.walls([(-15.792,back), *west[1:], tip, (13.555,back)]):
        edge.panel(edge.length/2,ROOF,edge.length,1.04,GLASS,-.015)
