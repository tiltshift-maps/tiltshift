"""Swell-front Greek Revival house on the north side of West 16th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="17 West 16th Street House", at=[-73.99398798, 40.7381024],
             angle=-29.07, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -7, 8, 20.05, 56, 41], frame=340)

BOW = [(-5.146, -8.915), (-4.737, -9.083), (-4.078, -9.418),
       (-3.174, -9.739), (-2.484, -9.833), (-1.891, -9.884),
       (-1.323, -9.840), (-.648, -9.689), (-.084, -9.542),
       (.328, -9.215), (.479, -8.918)]
FRONT = BOW + [(5.221, -8.919)]
IRON = metal("293039")
STONE = "947269"
DARK = "453c40"


def build(m):
    box = m.box
    body = FRONT + [(5.227, 6.81), (-5.14, 6.81)]
    m.prism(body, 0, 2.34, STONE, cap=False)
    m.prism(body, 2.34, 16.62, brick("b45340"), cap="b8ada1")
    m.prism([body[-1], body[-2], (5.228, 9.284), (-5.139, 9.288)],
            0, 12.6, brick("995648"), cap="c6beba")

    def ribbon(path, z, projection, h, tint):
        m.prism([(x, y-projection) for x, y in path] +
                [(x, y+.035) for x, y in reversed(path)], z, z+h, tint, bottom=True)

    ribbon(FRONT, 15.54, .09, .63, IRON)
    ribbon(FRONT, 16.17, .44, .26, "45464a")
    ribbon(FRONT, 16.43, .49, .19, metal("627370"))
    ribbon(BOW, 2.29, .96, .16, IRON)
    if m.detail:
        ribbon(FRONT, 15.49, .15, .09, "555054")
        for i in range(24):
            x = -4.96 + .432*i
            y = next(a+(b-a)*(x-u)/(v-u)
                     for (u,a),(v,b) in zip(FRONT, FRONT[1:]) if u <= x <= v)
            box(x, y-.17, 15.95, .16, .32, .22, "645d58")

    def sash(wall, s, z, width, h, triple=False, rear=False):
        assert width > .4 and h > .4
        paint = room_window("547084" if rear else "55778c", *wall.pt(s, z))
        wall.box(s, z-.07, width+.17, .23, h+.14, IRON, .045)
        wall.panel(s, z, width, h, paint, .18)
        wall.box(s, z-.17, width+.35, .35, .14, STONE, .1)
        if not rear:
            wall.box(s, z+h+.04, width+.32, .31, .32, "87655e", .09)
            wall.box(s, z+h+.36, width+.46, .39, .10, "ae897a", .13)
        wall.panel(s, z+h*.51, width, .08, IRON, .21)
        if triple:
            for sign in (-1, 1):
                wall.panel(s+sign*width*.28, z, .105, h, IRON, .235)
        if m.detail:
            for sign in (-1, 1):
                wall.panel(s+sign*width*.155, z, .038, h, IRON, .20)
                wall.panel(s, z+h*(.51+sign*.245), width, .038, IRON, .22)

    for a, b in [(BOW[1], BOW[4]), (BOW[6], BOW[8])]:
        # A chord behind the curve seats the sash, with its glass outside.
        w = m.wall(a, b)
        for z, h in [(.38, 1.42), (2.58, 3.38), (7.54, 2.84), (12.08, 2.32)]:
            sash(w, w.length/2, z, 1.34, h, rear=z < 1)
    east = m.wall(FRONT[-2], FRONT[-1])
    for z, h in [(7.54, 2.84), (12.08, 2.32)]:
        sash(east, 2.35, z, 2.44, h, True)
    back = m.wall((5.228, 9.284), (-5.139, 9.288))
    for s in (1.6, 4.15, 6.52, 8.88):
        for z in (.64, 3.28, 6.82, 10.05):
            sash(back, s, z, 1.13, 1.65, rear=True)
    attic = m.wall(body[-2], body[-1])
    for s in (1.8, 5.16, 8.52):
        sash(attic, s, 13.22, 1.3, 1.78, rear=True)

    # Brownstone portal, transom, sidelights and paneled leaves.
    cx = 2.83
    box(cx, -8.99, 2.32, 2.82, .22, 3.86, DARK)
    box(cx, -9.13, 2.39, 1.76, .14, 2.91, IRON)
    for side in (-1, 1):
        box(cx+side*1.44, -9.10, 2.29, .35, .52, 3.98, STONE)
        box(cx+side*1.105, -9.12, 3.12, .27, .08, 2.14, glass("485865"))
        if m.detail:
            box(cx+side*1.52, -9.375, 2.56, .08, .075, 3.52, "b49080")
            for z,h in [(2.58,.55), (3.3,1.23), (4.68,.39)]:
                box(cx+side*.43, -9.22, z, .67, .06, h, "39404b")
            box(cx+side*.09, -9.26, 3.51, .055, .08, .24, "be9864")
    box(cx, -9.13, 5.39, 2.42, .12, .51, glass("a48462"))
    box(cx, -9.09, 6.15, 3.27, .48, .41, STONE)
    box(cx, -9.2, 6.56, 3.61, .74, .16, "775951")
    if m.detail:
        for i in range(13):
            box(cx+(i-6)*.26, -9.39, 6.43, .12, .18, .15, "ba9382")
        for x in (2.31, 3.35):
            box(x, -9.20, 5.39, .06, .06, .51, IRON)

    def fence(a, b, count, height=.94):
        def up(p):
            return (*p[:2], p[2]+height)
        m.beam(up(a), up(b), .044, IRON, 6)
        for i in range(count+1):
            p = tuple(u+(v-u)*i/count for u,v in zip(a,b))
            m.beam(p, up(p), .033, IRON, 5)

    edge = [(x,y-.86,2.42) for x,y in BOW[::2]]
    edge = [(-5.146,-8.92,2.42)] + edge + [(.479,-8.92,2.42)]
    for a,b in zip(edge, edge[1:]):
        fence(a, b, 4 if m.detail else 2)
        if m.detail:
            for z in (2.57, 3.21):
                m.beam((*a[:2],z), (*b[:2],z), .03, IRON)
            mid = tuple((u+v)/2 for u,v in zip(a,b))
            for p in (a,b):
                for z in (2.57,3.21):
                    m.beam((*p[:2],2.89), (*mid[:2],z), .025, IRON)

    box(cx, -9.47, 0, 3.52, 1.13, 2.4, STONE)
    for i in range(12):
        y = -13.485+i*.30
        box(cx, y, 0, 3.52, .30, .2*(i+1), STONE)
        if m.detail:
            box(cx, y-.11, .2*i+.15, 3.6, .17, .065, "b59886")
    for x in (1.16, 4.50):
        fence((x,-13.55,.14), (x,-10.15,2.39), 12 if m.detail else 6)
        fence((x,-10.15,2.39), (x,-9.04,2.39), 3)
        box(x,-13.55,.1,.15,.15,1.12,IRON)
    fence((-5.06,-13.42,0), (1.07,-13.42,0), 30 if m.detail else 12, 1.13)

    # Low raised curbs and a pair of roof lights.
    for x in (-5.01, 5.09):
        box(x, -1.02, 16.59, .21, 15.55, .30, "937568")
    for x,y,w,d in [(-2.65,-5.34,1.14,2.55), (2.99,-1.03,1.53,1.92)]:
        box(x,y,16.6,w,d,.24,"75665d")
        box(x,y,16.84,w-.16,d-.16,.09,glass("859595"))
        if m.detail:
            for j in (-1,0,1):
                box(x,y+j*d/4,16.92,w-.12,.055,.055,IRON)
    for x,y,h in [(-4.72,-3.6,1.35), (4.7,3.83,1.08), (-.42,.8,.86)]:
        box(x,y,16.59,.63,.87,h,brick("985746"))
        box(x,y,16.59+h,.77,1.01,.15,"76665f")
    box(-1.62,2.68,16.6,.94,.98,.36,"94897f")
    box(-1.62,2.68,16.96,.69,.72,.07,metal("555259"))
