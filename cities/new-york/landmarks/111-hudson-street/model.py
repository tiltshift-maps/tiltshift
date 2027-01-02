"""111 Hudson. Local east faces the street, north runs toward North Moore."""
from art import brick, glass, metal, room_window

S, N = -7.19, 8.04
E, W = 12.90, -14.22
PLAN = [(W, S), (E, S), (E, N), (-5.84, N), (-5.84, 4.79), (W, 4.79)]
PLACE = dict(name="111 Hudson Street", at=[-74.00894876, 40.71969644],
             group="building", angle=-6.91, view=[10, .42, 13.6, 20.36, 63, -91],
             replace=[[0, 0, 3, 3]])

buff = brick("c5ad89")
sand = "dbc49f"
cream = "eedbb7"
shadow = "93795e"
iron = metal("383636")
copper = metal("508071")
slate = metal("515558")


def hudson(m):
    # Distances on Hudson measured from the Powell end.
    f = m.wall(PLAN[1], PLAN[2])
    mid = f.length / 2
    bays = (mid-4.73, mid, mid+4.73)
    piers = (.515, mid-2.365, mid+2.365, f.length-.515)

    def block(s, z, w, h, depth, tint):
        f.box(s, z, w, depth+.06, h, tint, (depth-.06)/2)

    # Commercial glazing and paired doors under an exposed steel lintel.
    block(6.03, .02, 11.9, 3.93, .055, iron)
    for i, (s, w) in enumerate(((1.62, 2.74), (4.53, 2.78), (6.56, 1.04),
                                (7.70, 1.04), (10.04, 3.38))):
        block(s, .26, w, 2.54, .09, glass("394748"))
        block(s, 2.94, w, .9, .09, glass("637371"))
        if m.detail and i in (2, 3):
            block(7.13+(i-2.5)*.37, 1, .055, .66, .16, "bea678")
    block(13.59, .01, 3.02, 3.95, .075, "49332a")
    block(13.97, .11, 1.94, 3.63, .118, iron)
    for s in (13.52, 14.42):
        block(s, .48, .79, 2.14, .16, glass("526264"))
    block(13.97, 2.85, 1.7, .73, .165, glass("727c77"))
    block(12.5, .02, .62, 3.87, .19, sand)
    block(mid, 3.96, 15.18, .58, .2, metal("70473a"))
    block(mid, 4.54, 15.18, .79, .092, brick("d9bf98"))
    block(mid, 5.33, 15.2, .16, .24, cream)
    if m.detail:
        for z in (3.97, 4.43):
            block(mid, z, 15.12, .074, .27, "493731")
        for i in range(18):
            block(.39+i*.85, 4.22, .075, .075, .235, "382b27")

    # Rusticated piers with stepped corbels, carved shields and attic pilasters.
    for s in piers:
        block(s, 5.49, .99, 13.91, .165, sand)
        if m.detail:
            for j in range(29):
                block(s, 5.56+.44*j, .96, .39, .207, buff)
        for z, w, h, d, paint in ((18.36, .46, .32, .27, shadow),
                                  (18.68, .77, .5, .34, sand),
                                  (19.18, 1.03, .28, .42, cream),
                                  (19.85, .97, 2.55, .23, sand)):
            block(s, z, w, h, d, paint)
        if m.detail:
            block(s, 20.17, .46, 1.72, .29, cream)
            for z, d in ((19, .38), (22, .3)):
                for dx in (-.29, .29):
                    m.beam(f.pt(s+dx, z, d-.1), f.pt(s+dx, z, d+.1), .157, cream, 8)
                block(s, z-.18, .29, .35, d+.13, shadow)
                block(s, z-.11, .18, .22, d+.18, cream)

    for j, (z, h) in enumerate(((5.57, 3.12), (9.68, 2.62), (13.23, 2.51),
                                (16.69, 2.21), (20.03, 2.14))):
        attic = j == 4
        for i, s in enumerate(bays):
            panes = room_window(("44565a", "526268", "475657")[(i+j)%3], *f.pt(s, z+h/2, -.1))
            block(s, z, 3.73, h, .058, iron)
            block(s, z-.117, 3.79, .117, .21, cream)
            for k in (-1, 0, 1):
                x = s+1.205*k
                block(x, z+.103, 1.06 if attic else 1.114, h-.206, .092, panes)
                if m.detail:
                    block(x, z+(h-.69 if j == 0 else h*.51), 1.12, .067, .123, iron)
            for dx in (-.6025, .6025):
                if attic:
                    block(s+dx, z, .196, h, .21, sand)
                    block(s+dx, z+h-.23, .31, .23, .26, cream)
                elif m.detail:
                    block(s+dx, z+.01, .088, h-.02, .139, iron)
                    block(s+dx, z+h+.29, .36, .33, .097, sand)
                    block(s+dx, z+h+.34, .246, .224, .12, "bea47e")
            if m.detail and j == 0:
                ac = s+1.205*(1 if i == 0 else -1)
                block(ac, 8.05, .82, .57, .59, "c8bfb0")
                block(ac, 8.13, .68, .4, .62, iron)

    for z, h, d, tint in ((19.46, .16, .45, shadow), (19.62, .23, .52, cream),
                           (22.4, .34, .29, sand), (22.74, .26, .4, cream),
                           (23, .24, .48, "35443c"), (23.24, .24, .67, copper),
                           (23.48, .32, .38, "729889")):
        block(mid, z, 15.21, h, d, tint)
    if m.detail:
        for i in range(47):
            block(.25+i*.32, 23.03, .14, .17, .55, "8d9a7b")
        for s in bays:
            for dx in (-1.2, 0, 1.2):
                block(s+dx, 19.28, .18, .18, .17, shadow)


def roof(m):
    # Parapet returns around the light court. No projection into 117.
    for a, b in zip(PLAN[2:]+PLAN[:1], PLAN[3:]+PLAN[:2]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 23.8, wall.length, .2, .44, "967962", -.1,
                 top="c8b9a3")
    m.box(7.78, 4.32, 23.8, 4.5, 7.44, 2, "796e64", top="aaa59b")
    for x in (6.72, 8.78):
        m.box(x, 4.6, 25.8, 1.45, 2.54, .39, slate, top="b4b6af")
        if m.detail:
            for y in (4.05, 5.15):
                m.column(x, y, 26.19, .455, .096, iron, 10)
    # Glass room on the southern side of the terrace.
    m.box(2, -4.2, 23.8, 6.6, 4.5, 2.41, glass("46606a"))
    m.box(2, -4.2, 26.21, 6.82, 4.72, .16, slate)
    for i in range(7):
        x = -1.24+i*1.08
        m.box(x, -4.2, 26.37, .074, 4.64, .06, "9baba9")
        if m.detail:
            m.box(x, -1.95, 23.8, .084, .12, 2.41, iron)
    for i in range(5):
        y = -6.4+i*1.1
        m.box(2, y, 26.37, 6.7, .082, .078, "9baba9")
        if m.detail:
            m.box(5.3, y, 23.8, .12, .085, 2.41, iron)
    m.box(-6.6, -1.24, 23.8, 8.9, 9.8, .09, "987c63")
    for y in (-5.55, 3.04):
        m.box(-7.34, y, 23.89, 6.2, .77, .5, "755748")
        for j in range(6):
            m.column(-9.88+j, y, 24.39, .51, .6+(j%3)*.18,
                     ("586740", "728252")[j%2], 7, upper=.36)
    if m.detail:
        for i in range(19):
            m.box(-10.8+i*.46, -1.24, 23.89, .028, 9.7, .015, "745d4c")


def build(m):
    m.prism(PLAN, 0, 23.8, brick("997360"), cap="756e66")
    m.wall(PLAN[1], PLAN[2]).panel(7.615, 0, 15.23, 23.8, buff, .012)
    hudson(m)
    for a, b, count in ((PLAN[5], PLAN[0], 5), (PLAN[4], PLAN[5], 3)):
        wall = m.wall(a, b)
        for z in (5.7, 9.8, 13.35, 16.81, 20.15):
            for i in range(count):
                s = (i+.5)*wall.length/count
                wall.box(s, z, 1.43, .13, 2.14, room_window("465359", *wall.pt(s, z)))
                if m.detail:
                    wall.box(s, z-.13, 1.63, .38, .13, sand)
                    wall.box(s, z+1.08, 1.45, .19, .08, iron)
    roof(m)
