"""Through loft, Broadway to Mercer. Local -Y faces Broadway."""
from math import cos, sin, pi
from art import brick, glass, room_window, metal

PLACE = dict(name="447 Broadway", at=[-74.00147926, 40.72059504],
             angle=57.088372, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -30, 12, 20.38, 48, -64], frame=360)

PLAN = [(-3.5882, -30.4911), (3.5735, -30.4911), (3.5837, 10.2802),
        (3.5886, 30.4904), (-3.5731, 30.4903), (-3.5805, .3114)]
STONE, LIGHT, SHADE = "c6a588", "e4c7a6", "99765e"
IRON = metal("302f34")


def opening(m, wall, x, z, h, rear, floor):
    # Elliptical heads, with the whole sash sharing one room state.
    r, rise = (.55, .18) if rear else (.704, .62)
    spring = z + h - rise
    n = 10 if m.detail else 5
    pane = room_window(("607984", "506775", "73909c")[floor % 3], *wall.pt(x, z))
    jamb = "ad967c" if rear else LIGHT

    def arc(i, extra, depth):
        a = i*pi/n
        return wall.pt(x+(r+extra)*cos(a), spring+(rise+extra)*sin(a), depth)

    wall.box(x, z, 2*r, .1, h-rise, pane)
    for i in range(n):
        m.tri(wall.pt(x, spring, .05), arc(i, 0, .05), arc(i+1, 0, .05), pane)
        for a, b, d, color in [(0, .075, .095, IRON), (.075, .19, .145, jamb)]:
            m.quad(arc(i,a,d), arc(i,b,d), arc(i+1,b,d), arc(i+1,a,d), color)
            if m.detail:
                m.quad(arc(i,b,d), arc(i,b,0), arc(i+1,b,0), arc(i+1,b,d), color)
                m.quad(arc(i,a,0), arc(i,a,d), arc(i+1,a,d), arc(i+1,a,0), color)
    for side in (-1, 1):
        wall.box(x+side*(r+.0375), z, .075, .19, h-rise, IRON)
        if m.detail:
            wall.box(x+side*(r+.1325), z, .115, .29, h-rise, jamb)
            if not rear:
                wall.box(x+side*(r+.14), spring-.12, .24, .39, .135, STONE)
    wall.box(x, z+h*.44, 2*r, .22, .084, IRON)
    if rear:
        wall.box(x, z-.12, 1.48, .41, .12, jamb)
        if m.detail:
            wall.box(x, z, .048, .16, h, "897960")
    else:
        wall.box(x, z+h-.1, .22, .45, .49, STONE)
        if m.detail:
            wall.box(x, z+h, .31, .38, .36, LIGHT)
            if floor == 3:
                for side in (-1, 1):
                    p = wall.pt(x+side*.64, z+h+.29)
                    m.beam(p, wall.pt(x+side*.64, z+h+.29, .105), .176, SHADE, 12)
                    m.beam(p, wall.pt(x+side*.64, z+h+.29, .15), .12, LIGHT, 10)


def broadway(m, w):
    # Three-part shop window and separate raised office door.
    w.box(3.58, 0, 7.15, .18, 5.75, SHADE)
    for x, width in [(1.55, 2.24), (3.43, 1.39), (4.78, 1.17)]:
        w.box(x, .18, width, .3, 3.1, glass("374953"))
        w.box(x, 0, width, .36, .19, IRON)
        if m.detail:
            w.box(x, 2.68, width, .37, .09, IRON)
    for x in (.39, 2.7, 3.43, 4.16, 5.42):
        w.box(x, .16, .085, .4, 3.18, IRON)
    w.box(6.07, .35, 1.18, .31, 2.95, "85502c")
    w.box(6.02, .77, .61, .38, 2.12, glass("34414a"))
    w.box(6.07, 0, 1.29, .79, .18, IRON, .29)
    w.box(6.07, .18, 1.28, .51, .18, IRON, .18)
    w.box(2.91, 3.31, 5.1, .43, 1.22, "25262b")
    w.box(6.07, 3.32, 1.2, .28, 1.2, glass("354451"))
    for x in (.18, 6.98):
        w.box(x, 0, .35, .42, 4.6, STONE)
        if m.detail:
            for i in range(8):
                w.box(x, .57*i, .36, .54, .53, STONE)
    w.box(3.58, 4.54, 7.16, .57, .87, STONE)
    w.box(3.58, 5.38, 7.16, .86, .23, LIGHT)
    for f, (base, top, height) in enumerate([(5.61,10.51,3.81), (10.51,14.8,3.09),
                                               (14.8,18.82,2.78), (18.82,22.41,2.33)]):
        for x in (1.36, 3.58, 5.8):
            opening(m, w, x, base+.1, height, False, f)
        w.box(3.58, top-.19, 7.16, .62, .19, LIGHT)
        if m.detail:
            w.box(3.58, top-.32, 7.15, .46, .13, SHADE)
            w.box(3.58, top-.76, 7.14, .28, .07, LIGHT)
        for x in (.25, 2.47, 4.69, 6.91):
            w.box(x, base, .36, .38, top-base-.2, STONE)
            w.box(x, top-.65, .49, .59, .25, LIGHT)
            if m.detail:
                w.box(x, base+.28, .205, .42, top-base-1.31, SHADE)
                w.box(x, base+.33, .145, .46, top-base-1.41, STONE)
                w.box(x, base, .44, .56, .21, LIGHT)
                for dx in (-.125, 0, .125):
                    w.box(x+dx, top-.94, .085, .49, .29, LIGHT)
    w.box(3.58, 22.41, 7.16, .48, 1.83, STONE)
    w.box(3.58, 23.28, 7.16, .84, .16, SHADE)
    w.box(3.58, 24.16, 7.16, 1.25, .42, LIGHT)
    w.box(3.58, 24.58, 7.16, 1.52, .32, STONE)
    for i in range(15):
        w.box(.5+.44*i, 23.6, .21, 1.05, .56, LIGHT)
    for x in (.2, 6.96):
        w.box(x, 22.42, .39, 1.14, 1.74, LIGHT)
    if m.detail:
        for i in range(45):
            w.box(.5+.14*i, 23.05, .09, .69, .23, LIGHT)
            w.box(.5+.14*i, 5.16, .09, .7, .22, LIGHT)


def build(m):
    m.prism(PLAN, 0, 24.89, brick("957564"), cap="d2d0c5")
    front, rear = m.wall(*PLAN[:2]), m.wall(*PLAN[3:5])
    broadway(m, front)
    rear.box(3.58, 0, 7.15, .055, 24.88, "bba893")
    for x in (1.36, 3.58, 5.8):
        rear.box(x, .26, 1.82, .21, 4.49, glass("47484a"))
        rear.box(x, .38, 1.47, .29, 3, "754939")
        rear.box(x, .99, 1.21, .35, 2.16, glass("536465"))
        for f, (z,h) in enumerate([(5.99,3.6), (11,2.74), (15.26,2.62), (19.28,2.22)]):
            opening(m, rear, x, z, h, True, f)
    for x in (.25, 2.47, 4.69, 6.91):
        rear.box(x, 0, .36, .46, 4.78, LIGHT)
        rear.box(x, 4.46, .49, .63, .29, STONE)
    for z,d,h in [(4.78,.71,.67),(5.45,.98,.22),(23.85,.84,.44),(24.29,1.09,.42)]:
        rear.box(3.58,z,7.16,d,h,LIGHT)

    for side in (-1,1):
        m.box(3.45*side, 0, 24.89, .19, 60.25, .29, "afa296")
    # Light membrane with a central service head and grouped plant toward Mercer.
    m.box(-.94, .85, 24.89, 3.54, 5.8, 1.95, "92897e", top="bbb8ac")
    m.box(-.94, .85, 26.84, 3.7, 5.96, .14, "c9c6bb")
    for x,y in [(-1.9,25), (.18,25), (2,20), (.18,20), (1.83,-27)]:
        m.box(x,y,24.89,1.47,2.04,.79,metal("8e9291"),top="b3b7b6")
        if m.detail:
            for dy in (-.46,.46):
                m.column(x,y+dy,25.68,.385,.065,IRON,10)
                m.column(x,y+dy,25.745,.16,.035,"797f80",8)
    if m.detail:
        for i in range(12):
            m.box(0,-23+i*4,24.89,6.66,.055,.025,"bbb9ae")
