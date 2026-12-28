"""Fitzroy row, No. 438. Local +Y faces West 23rd Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="438 West 23rd Street", at=[-74.00292037, 40.74692692],
             angle=-29.05, group="building", view=[0, 3, 12.35, 20.25, 43, -158],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-3.375, -.35, .63, 15.96]])

F = 8.338
W = 7.385
iron = metal("302a2b")
bronze = metal("514139")
stone = "e3c7a6"
trim = "f5deba"
base = "b69c82"


def build(m):
    box = m.box
    # The three surveyed roof planes, registered to the photogrammetric plan.
    for a, b, h, roof in [(-F, -2.85, 19.8, "c4bbb0"),
                          (-2.85, 4.74, 23.5, "e7e2d8"),
                          (4.74, F, 20.3, "ad9984")]:
        box(0, (a+b)/2, 0, W, b-a, h, brick("a67c65"), top=roof, bottom=False)
    box(0, F, 0, W, .04, 3.18, base)
    box(0, F, 3.18, W, .04, 16.32, brick("edcfac"))
    box(0, F+.06, 3.12, W, .14, .12, stone)
    if m.detail:
        for i in range(1, 6):
            box(0, F+.022, i*.51, W, .012, .034, "826d5a")

    # Shallow segmental heads, graduated sashes and iron guards.
    def arch(x, y, z, w, rise, paint):
        path = [(x+w*t/2, y, z+rise*(1-t*t)) for t in (-1,-.5,0,.5,1)]
        for a, b in zip(path, path[1:]):
            m.tri((x, y, z-.05), a, b, paint)

    def sash(x, z, h, level):
        w = 1.22 if level else 1.16
        y = F+.064
        pane = room_window("52636a", x, F, z)
        box(x, y, z, w, .08, h, iron)
        box(x, y+.05, z+.09, w-.17, .028, h-.17, pane)
        arch(x, y+.04, z+h, w, .16, iron)
        arch(x, y+.064, z+h-.08, w-.17, .15, pane)
        box(x, y+.065, z-.09, w+.23, .26, .1, trim)
        if not m.detail:
            return
        box(x, y+.09, z+.07, .044, .04, h-.03, iron)
        for t in ((.23,.72) if level == 1 else (.49,)):
            box(x, y+.09, z+h*t, w-.12, .045, .07, iron)
        if level >= 2:
            for i in range(-2, 3):
                box(x+i*.30, y, z+h+.18-.031*i*i, .30, .18, .13, stone)
            box(x, y+.064, z+h+.15, .17, .13, .24, trim)
        if level < 2:
            d = .29 if level else .14
            for i in range(-4, 5):
                box(x+i*.131, y+d, z, .032, .035, .71 if level else h, iron)
                if level:
                    box(x+i*.131, y+d, z+.27, .076, .065, .17, bronze)
            for dz in (.06, .69 if level else h*.62):
                box(x, y+d, z+dz, 1.21, .062, .055, iron)
            if level:
                for s in (-1, 1):
                    box(x+s*.58, y+.17, z+.69, .042, .28, .05, iron)
                box(x, y+.17, z-.05, 1.25, .34, .09, iron)

    for level, (z, h) in enumerate(((1, 1.53), (3.66, 3.53), (8.65, 2.74),
                                     (12.78, 2.37), (16.55, 1.94))):
        for x in (-2.35, 0, 2.35):
            if level or x < 2:
                sash(x, z, h, level)

    # Low entrance with glazed transom and paired sconces.
    box(2.35, F+.08, 0, 1.52, .15, 2.84, iron)
    box(2.35, F+.17, 2.32, 1.31, .03, .39, glass("405059"))
    box(2.35, F+.18, .1, 1.16, .068, 2.12, "49312a")
    box(2.35, F+.21, 0, 1.76, .55, .13, "928675")
    if m.detail:
        for x in (2.09, 2.61):
            for z, h in ((.29,.56), (1.09,.96)):
                box(x, F+.23, z, .43, .04, h, iron)
        box(2.35, F+.26, .94, .4, .05, .09, metal("d9a45f"))
        for x in (1.35, 3.35):
            box(x, F+.11, 2.28, .14, .2, .39, iron)
            box(x, F+.23, 2.37, .11, .07, .21, "ffdf98")

    # Fenced planting bed beside the short entry walk.
    box(-1.11, F+.94, 0, 4.92, .96, .21, base)
    for x in (-2.47, -.07):
        m.column(x, F+.94, .21, .47, 1.06, "506436", 8, .4)
        m.column(x, F+.94, 1.27, .4, .29, "698142", 8, .21)
    for z in (.24, 1.06):
        box(-1.11, F+1.45, z, 4.96, .06, .06, iron)
        for x in (1.36, 3.4):
            box(x, F+.79, z, .05, 1.34, .06, iron)
    for i in range(33 if m.detail else 9):
        x = 1.36-i*(.154 if m.detail else .616)
        box(x, F+1.45, .04, .042, .042, 1.16, iron)
    for x in (1.36, 3.4):
        box(x, F+1.45, 0, .1, .1, 1.28, iron)
        if m.detail:
            for i in range(8):
                box(x, F+.27+i*.15, .03, .04, .04, 1.1, iron)
    m.column(1.36, F+1.45, 1.26, .057, 1.21, iron, 8)
    m.column(1.36, F+1.45, 2.47, .09, .32, "ffe5ae", 8, .19)
    m.column(1.36, F+1.45, 2.79, .23, .21, iron, 8, .03)

    # Projecting dark cornice with a recessed frieze and scroll blocks.
    for z, d, h, color in ((19.29,.29,.14,bronze), (19.43,.21,.52,iron),
                            (19.95,.54,.12,bronze), (20.07,.72,.16,iron),
                            (20.23,.76,.07,bronze)):
        box(0, F+d/2, z, W, d, h, color)
    for i in range(-2, 3):
        x = 1.71*i
        box(x, F+.26, 19.13, .2, .36, .82, bronze)
        if m.detail:
            box(x, F+.36, 19.61, .25, .45, .29, iron)
            box(x, F+.24, 19.16, .26, .39, .12, iron)
    if m.detail:
        for i in range(-14, 15):
            box(i*.25, F+.32, 19.86, .105, .29, .12, stone)

    # Setback apartment and garden elevation.
    for side, y, floors in ((1,4.74,[20.45]), (-1,-2.85,[20.13]),
                            (-1,-F,[.43,4.66,8.69,12.57,16.36])):
        for z in floors:
            for x in (-2.24,0,2.24):
                h = 2.95 if z < 5 else 2.09
                w = 1.85 if z < 5 or z > 20 else 1.28
                box(x,y+side*.035,z,w,.095,h,bronze)
                box(x,y+side*.096,z+.095,w-.18,.032,h-.19,
                    room_window("627880",x,y,z))
                if m.detail:
                    box(x,y+side*.13,z+h*.62,w,.052,.06,iron)
                    box(x,y+side*.13,z,.05,.052,h,iron)
                    box(x,y+side*.11,z-.1,w+.18,.25,.11,stone)
    for z in (4.54,8.57):
        box(0,-F-.58,z,6.48,1.16,.12,bronze)
        box(0,-F-1.14,z+1,6.48,.065,.065,iron)
        for i in range(-16,17,1 if m.detail else 4):
            box(i*.20,-F-1.14,z+.12,.037,.04,.88,iron)
        for s in (-1,1):
            box(s*3.2,-F-.58,z+.12,.08,1.14,.94,"8c6551")

    for s in (-1,1):
        for y, d, h in ((6.54,3.58,20.3),(-5.59,5.48,19.8),(.945,7.59,23.5)):
            box(s*3.59,y,h,.18,d,.19,"d4c7b3")
    box(-1.94,-1.34,23.5,1.91,1.94,.2,bronze)
    box(-1.94,-1.34,23.7,1.68,1.71,.07,glass("51616a"))
    box(1.03,-1.22,23.5,1.13,1.29,.58,"91897c")
    box(1.03,-1.22,24.08,1.22,1.37,.11,"c7bfac")
    for y in (-1.66,-.69):
        box(3.14,y,23.5,.58,.64,.88,brick("936958"))
        box(3.14,y,24.38,.73,.79,.12,stone)
    if m.detail:
        for i in (-1,0,1):
            box(-1.94+.41*i,-1.34,23.77,.042,1.73,.04,bronze)
        m.column(1.03,-1.22,24.19,.4,.04,iron,12)
        for i in range(-3,4):
            box(1.03,-1.22+.09*i,24.23,.54,.034,.03,metal("aeada4"))
