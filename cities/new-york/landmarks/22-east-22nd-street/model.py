"""Converted dwelling on the south side of East 22nd. Local +Y faces the street."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="22 East 22nd Street", group="building",
             at=[-73.98840337, 40.73996223], angle=-29.438,
             replace=[[0, 0, 2, 2]], view=[0, 8, 10, 20.85, 51, -155])

def build(m):
    box = m.box
    masonry = brick("a65946")
    iron = metal("323436")
    coping = "b9a99a"
    roof = 17.773
    box(0, 0, 0, 8.004, 20.034, roof, masonry, top="999993", bottom=False)

    # Low brick attic with a simple metal flashing. No projecting loft cornice.
    for side in (-1, 1):
        box(0, side*9.887, roof, 8, .26, .49, masonry)
        box(0, side*9.887, roof+.49, 8, .31, .09, coping)
        box(side*3.89, 0, roof, .22, 19.51, .32, masonry)
        box(side*3.89, 0, roof+.32, .22, 19.51, .08, coping)
    box(0, 10.058, 14.91, 7.99, .11, .11, "733a30")
    box(0, 10.058, 4.08, 7.99, .11, .14, "793e31")

    # Recess shadows, black double-hung sash and a few projecting AC sleeves.
    for side in (1, -1):
        for floor, z in enumerate((1.02, 4.61, 8.28, 11.91, 15.17)):
            for bay, x in enumerate((2.73, .91, -.91, -2.73)):
                if side == 1 and floor == bay == 0:
                    continue
                h = (2.28, 2.48, 2.20, 1.98, 1.78)[floor]
                y = side*10.017
                tint = ("536775", "758793", "596d78")[(floor+bay*2+side)%3]
                pane = room_window(tint, x, y, z)
                box(x, y+side*.034, z, 1.11, .08, h, iron)
                box(x, y+side*.09, z+.09, .94, .046, h-.18, pane)
                if m.detail:
                    box(x, y+side*.125, z+h*.53, .99, .06, .085, iron)
                    box(x, y+side*.08, z-.085, 1.19, .19, .1, "68483d")
                    box(x, y+side*.04, z+h, 1.16, .09, .16, brick("924739"))
                if side == 1 and (floor,bay) in ((1,1),(2,0),(2,2),(3,1),(4,2)):
                    box(x, 10.31, z+.06, .72, .4, .44, metal("aaaba4"))
                    if m.detail:
                        box(x, 10.52, z+.12, .61, .04, .3, iron)
                        for dz in (.18,.26,.34):
                            box(x, 10.55, z+dz, .61, .04, .029, "93938f")

    # East entry and barrel canopy above the small forecourt.
    box(2.73, 10.06, 0, 1.83, .14, 3.24, "4d302a")
    box(2.73, 10.16, .05, 1.5, .12, 2.89, iron)
    box(2.73, 10.24, .45, 1.25, .06, 2.17, glass("526769"))
    if m.detail:
        box(2.73, 10.3, .35, .08, .07, 2.33, iron)
        box(2.53, 10.35, .95, .04, .07, .49, "cca873")
    for x in (1.79, 3.67):
        box(x, 12.63, 0, .065, .065, 2.64, iron)
        box(x, 11.38, 2.55, .105, 2.72, .19, "223735")
    n = 12 if m.detail else 6
    def arc(i, y):
        return (2.73+.99*cos(pi*i/n), y, 2.64+.57*sin(pi*i/n))
    for i in range(n):
        a,b = arc(i,12.74),arc(i+1,12.74)
        m.quad(arc(i,10.025), a, b, arc(i+1,10.025), "233837")
        m.quad(b, a, (a[0],12.74,2.52), (b[0],12.74,2.52), "1a302f")
        if m.detail:
            m.beam(a,b,.028,"87938a")
    box(-1.11, 11.65, 0, 5.63, .45, .41, masonry)
    box(-1.11, 11.65, .41, 5.66, .47, .08, coping)
    for z in (.59, 1.96):
        box(-1.11,11.73,z,5.65,.065,.069,iron)
    for i in range(33 if m.detail else 9):
        box(-3.9+5.58*i/(32 if m.detail else 8),11.73,.49,.04,.04,1.61,iron)
    if m.detail:
        for i in range(12):
            box(-3.68+i*.46,11.34,.45,.47,.52,.28+.07*(i%3),
                ("436143","586f48","637d51")[i%3])

    # Low service fittings in the shadowed roof field.
    box(-1.65, -3, roof, 2.2, 2.9, .68, "837f77", top="bab7ab")
    box(-1.65, -3, roof+.68, 2.31, 3, .1, metal("abaeaa"))
    for x,y in ((1.92,1.6), (2.91,-7.3), (-2.6,5.2)):
        m.column(x,y,roof,.19,.73,iron,8)
        m.column(x,y,roof+.73,.29,.14,metal("b4b2a9"),8)
    if m.detail:
        for y in (-7, -1, 4):
            box(0,y,roof+.018,7.54,.056,.026,"878681")
