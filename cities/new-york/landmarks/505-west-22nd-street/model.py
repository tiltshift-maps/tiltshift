"""West end of Highline 22. Local south faces West 22nd Street."""
from art import brick, glass, metal, room_window

# Preserve the survey vertex where the two avenue lots meet.
plan = [(-3.97345, -7.46243), (3.97187, -7.46243), (3.97255, -.37750),
        (3.97336, 7.46251), (-3.97193, 7.46243)]
PLACE = dict(name="505 West 22nd Street", at=[-74.0049953, 40.74734146],
             angle=-28.422292, group="building", view=[0, -1, 10, 20.24, 41, 22],
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[(3.90, -7.46243), plan[1], plan[2], (3.90, -.37750)]])

iron = metal("263035")
edge = metal("485157")
stone = "d6d2c3"
brown = "935946"
clay = brick("b86650")
slate = "48464a"


def build(m):
    m.prism(plan, 0, 19.81, clay, cap=slate)
    street = m.wall(*plan[:2])
    back = m.wall(*plan[3:])
    park = m.wall(plan[-1], plan[0])
    park.panel(7.46, .03, 14.91, 19.77, brick("b27863"))
    park.panel(7.46, .05, 14.91, 7.35, "aa9e8f", .066)

    def sash(wall, x, z, width, height, front=True, bars=False):
        pane = room_window("55727a" if front else "526571", *wall.pt(x, z))
        wall.panel(x, z-.05, width+.16, height+.13, "392f2a", .052)
        wall.panel(x, z, width, height, pane, .084)
        wall.box(x, z-.12, width+.23, .19, .10, stone if bars else brown, .076)
        if m.detail:
            wall.panel(x, z+height*.49, width, .062, iron, .12)
            wall.box(x, z+height+.06, width+.31, .14, .19, stone if bars else brown, .056)
            if bars:
                for j in range(5):
                    wall.panel(x+(j-2)*width/5, z, .032, height, iron, .155)
                wall.panel(x, z+.65, width, .046, iron, .16)

    def vent(x, z):
        street.box(x, z, .75, .17, .43, "bcad91", .085)
        street.panel(x, z+.045, .66, .34, edge, .195)
        if m.detail:
            for i in range(4):
                street.panel(x, z+.09+i*.077, .66, .027, "98978b", .22)

    # Paired barred windows beside the pale rectangular portal.
    street.panel(3.97, .02, 7.94, 1.03, stone)
    street.panel(3.97, 2.83, 7.94, .21, stone)
    for x in (1.55, 6.39):
        street.panel(x, 2.98, 2.1, .68, stone)
        for dx in (-.46, .46):
            sash(street, x+dx, 1.13, .7, 2.14, bars=True)
    vent(1.09, .52)
    street.box(3.97, 0, 2.32, .26, 3.87, stone, .104)
    street.box(3.97, 3.41, 2.46, .38, .13, "bbb5aa", .135)
    street.panel(3.97, .02, 1.36, 2.97, "282626", .256)
    street.panel(3.97, .23, 1.04, 2.08, glass("36494a"), .29)
    street.panel(3.97, 2.48, 1.04, .35, glass("6b705e"), .29)
    if m.detail:
        street.panel(3.97, .74, 1.06, .08, iron, .324)
        street.box(4.36, .91, .046, .08, .41, metal("ba9b61"), .34)
        street.box(3.97, 0, 1.67, .5, .12, "89837b", .43)

    for floor in range(5):
        sill = 1.14+3.73*floor
        for x in (1.04, 2.93, 5.01, 6.90):
            sash(back, x, sill, .89, 1.87, False)
        if not floor:
            continue
        for x in (1.11, 3.01, 4.93, 6.83):
            sash(street, x, sill, .94, 2.14)
            if x in (1.11, 6.83):
                vent(x, sill-.6)
        if m.detail:
            for h in (sill+.51, sill+1.8):
                street.panel(3.97, h, 7.93, .14, "ab6451", .028)
        escape(m, street, sill-.32, floor)

    # Small changes in parapet height along the park.
    for start, end, rise in ((0, 3.7, .15), (3.7, 11, .35), (11, 14.92, .52)):
        x = (start+end)/2
        park.box(x, 19.81, end-start, .21, rise, clay, -.105)
        park.box(x, 19.81+rise, end-start, .29, .075, edge, -.09)
        railing(m, park, start, end, 19.86+rise, -.18)
    for wall, rise in ((street, .52), (back, .15)):
        wall.box(3.97, 19.81, 7.52, .22, rise, clay, -.11)
        wall.box(3.97, 19.81+rise, 7.92, .34, .08, edge, -.06)
        railing(m, wall, .25, 7.69, 19.87+rise, -.18)
    m.box(3.86, 0, 19.81, .21, 14.92, .35, clay, top=edge)
    # Raised central roof hatch with a smaller skylight.
    m.box(-.48, .25, 19.81, 2.46, 3.28, 1.54, brick("825142"))
    m.box(-.48, .25, 21.35, 2.63, 3.42, .13, edge)
    m.box(-.48, .25, 21.48, 1.0, 1.81, .16, metal("99938c"), top=glass("778993"))
    if m.detail:
        m.box(-.48, .25, 21.64, .99, .06, .04, edge)
    m.column(-3.51, -.24, 19.81, .105, 1.94, iron, 8)
    m.column(-3.51, -.24, 21.75, .15, .1, edge, 8)


def railing(m, wall, a, b, z, out):
    wall.box((a+b)/2, z+.72, b-a, .057, .059, iron, out)
    n = round((b-a)/(.36 if m.detail else 1.8))
    for i in range(n+1):
        wall.box(a+(b-a)*i/n, z, .037, .043, .72, iron, out)


def escape(m, wall, z, floor):
    wall.box(3.97, z, 3.58, 1.11, .13, iron, .59)
    wall.box(3.97, z+.08, 3.61, .09, .11, edge, 1.15)
    railing(m, wall, 2.19, 5.75, z+.17, 1.15)
    for x in (2.19, 5.75):
        wall.box(x, z+.89, .055, 1.12, .055, iron, .59)
        wall.box(x, z-.36, .082, .17, .38, iron, .18)
        if m.detail:
            m.beam(wall.pt(x, z-.41, .12), wall.pt(x, z, 1.02), .05, iron, 4)
    if floor > 1:
        for out in (.57, 1.07):
            m.beam(wall.pt(3.06, z-3.6, out), wall.pt(5.22, z+.12, out), .064, edge, 4)
        if m.detail:
            for j in range(1, 15):
                wall.box(3.06+2.16*j/15, z-3.6+3.72*j/15, .19, .56, .05, iron, .82)
    elif m.detail:
        for x in (5.25, 5.66):
            wall.box(x, z-1.92, .046, .06, 2.78, edge, 1.23)
        for j in range(9):
            wall.box(5.45, z-1.82+.31*j, .42, .05, .039, iron, 1.23)
