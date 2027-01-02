"""Mercer frontage measured rightward from the southern jamb, depth toward Greene."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="131 Mercer Street", group="building",
             at=[-73.999005246555, 40.724274078044], angle=57.321499,
             frame=320, view=[7.97, 6.5, 5.5, 20.36, 28, -54], anchor=[7.6, 5, 25],
             replace=[[7.05, 12.74, 2, 2]])

PLAN = [(.009, 0), (15.172, 0), (15.175, 13.052), (12.758, 13.052),
        (12.760, 21.679), (12.761, 26.614), (.009, 26.614)]
buff = brick("d8bd9d")
stone = "edd4b0"
shade = "ab896e"
blue = metal("34516a")
edge = metal("58798a")
iron = metal("29383e")
roof = "827c73"


def build(m):
    box = m.box
    m.prism(PLAN, 0, 24.69, brick("926754"), cap=roof)

    def trim(x, z, w, h, depth, paint):
        box(x, .01-depth/2, z, w, depth+.02, h, paint)

    def panel(x, z, w, h, out, paint):
        a, b = x-w/2, x+w/2
        m.quad((a, -out, z), (b, -out, z), (b, -out, z+h), (a, -out, z+h), paint)

    # Broad loft piers run continuously up to the spring line.
    trim(7.59, 4.94, 15.14, 18.66, .055, buff)
    bays = [1.87+2.86*i for i in range(5)]
    for i in range(6):
        x = .44+2.86*i
        trim(x, 9.12, .84, 9.79, .23, buff)
        trim(x, 18.55, .88, .16, .31, shade)
        trim(x, 18.78, .87, .16, .39, stone)
        trim(x, 20.98, .81, 2.36, .21, buff)
        trim(x, 23.28, .86, .19, .37, stone)
        if m.detail:
            for j in range(7):
                trim(x, 5.12+j*.48, .83, .42, .18, buff)
            panel(x, 21.26, .42, 1.8, .22, shade)
            panel(x+.045, 21.27, .33, 1.69, .24, buff)
            for j in range(6):
                trim(x-.34+j*.136, 18.71, .078, .10, .347, stone)
            trim(x, 9.1, .85, .38, .27, stone)

    for i, x in enumerate(bays):
        for j, (z, h) in enumerate([(5.21, 3.10), (9.29, 2.99), (13.18, 2.88),
                                    (17.02, 1.89), (21.2, 1.94)]):
            paint = room_window(("527080", "435968", "627985")[(i+j*2)%3], x, 0, z)
            panel(x, z-.055, 2.01, h+.055, .083, iron)
            panel(x, z, 1.82, h, .107, paint)
            trim(x, z-.17, 2.015, .16, .29, stone)
            if j in (1, 2):
                trim(x, z+h, 2.01, .26, .17, shade)
                trim(x, z+h+.26, 2.01, .10, .26, stone)
            if j == 3:
                # Five segmental heads, each glazed as part of the room below.
                n = 14 if m.detail else 6
                def arc(k, r, depth):
                    t = k*pi/n
                    return (x+r*cos(t), -depth, z+h+.72*r*sin(t))
                for k in range(n):
                    m.tri((x, -.107, z+h), arc(k, .91, .107), arc(k+1, .91, .107), paint)
                    for r, s, d, color in [(.91, 1, .107, iron), (1, 1.13, .20, stone)]:
                        m.quad(arc(k, r, d), arc(k, s, d), arc(k+1, s, d), arc(k+1, r, d), color)
                    m.quad(arc(k, 1, .20), arc(k+1, 1, .20), arc(k+1, 1, .06), arc(k, 1, .06), shade)
                trim(x, 19.52, .25, .43, .34, stone)
            panel(x, z+h*.54, 1.86, .095, .137, iron)
            if m.detail:
                panel(x, z, .048, h+(.65 if j == 3 else 0), .152, edge)
                for sign in (-1, 1):
                    trim(x+sign*.958, z, .072, h, .153, iron)

    for z, h, d, color in [(8.43,.26,.24,shade), (8.69,.24,.38,stone),
                            (8.93,.15,.55,stone), (20.48,.23,.31,iron),
                            (20.71,.19,.57,blue), (23.49,.26,.42,iron),
                            (23.75,.54,.52,blue), (24.29,.21,.80,iron),
                            (24.50,.23,1.02,blue)]:
        trim(7.59, z, 15.15, h, d, color)
    if m.detail:
        for i in range(49):
            trim(.2+i*.308, 8.72, .14, .17, .446, shade)
        for i in range(21):
            trim(.28+i*.73, 23.82, .21, .46, .74, iron)

    # Two pedimented end doors flank three display lights.
    trim(7.59, 0, 15.12, 5.04, .085, blue)
    trim(7.59, 4.26, 15.13, .71, .38, blue)
    trim(7.59, 4.97, 15.15, .13, .53, edge)
    for i in range(6):
        x = .31+2.91*i
        trim(x, 0, .39, 4.26, .37, blue)
        trim(x, 0, .55, .57, .47, edge)
        trim(x, 3.88, .53, .37, .46, edge)
        if m.detail:
            panel(x, .82, .23, 2.87, .39, iron)
            panel(x, .91, .15, 2.67, .41, blue)
            m.beam((x,-.36,2.2), (x,-.52,2.2), .18, edge, 10)
            m.beam((x,-.51,2.2), (x,-.55,2.2), .105, iron, 8)
    for i in range(5):
        x = 1.765+2.91*i
        if i in (0, 4):
            for offset in (-.53,.53):
                panel(x+offset, .14, 1.01, 2.86, .117, iron)
                panel(x+offset, 1.35, .84, 1.50, .148, glass("526675"))
                if m.detail:
                    panel(x+offset, .25, .84, .94, .155, blue)
                    trim(x+offset, 1.35, .05, 1.50, .19, edge)
                    trim(x+offset, 2.10, .84, .05, .201, edge)
            trim(x, 3.02, 2.42, .14, .35, edge)
            for s in (-1,1):
                m.beam((x+s*1.16,-.25,3.16), (x,-.25,3.87), .12, edge, 4)
            trim(x, 3.15, .13, .69, .29, blue)
        else:
            panel(x, .64, 2.44, 3.43, .135, room_window("507081", x, 0, .64))
            trim(x, .53, 2.45, .11, .27, edge)
            trim(x, 3.14, 2.45, .09, .21, blue)

    # Rear courtyard and narrow north reveal.
    for j, z in enumerate([5.4, 9.4, 13.3, 17.1, 21.1]):
        for i in range(5):
            x = 1.53+2.42*i
            box(x, 26.63, z, 1.28, .08, 2.19, room_window("4a6269", x, 26.63, z))
            if m.detail:
                box(x, 26.68, z-.11, 1.50, .24, .12, shade)
                box(x, 26.70, z+1.1, 1.29, .10, .08, iron)
        for y in (15.6, 19.5, 23.5):
            box(12.78, y, z, .08, 1.32, 2.18, room_window("526571", 12.78, y, z))

    # Terrace level and higher back corner, with a pair of roof lights.
    box(6.39, 16.43, 24.69, 12.70, 20.31, 4.31, brick("927769"), top="9e9687")
    box(3.27, 22.01, 29, 6.42, 9.12, 3.4, brick("a18471"), top="c5bcab")
    for i in range(5):
        x = 1.65+i*2.37
        box(x, 6.27, 25.24, 1.92, .10, 2.93, room_window("496069", x, 6.27, 25.24))
    for x, y, w, d in [(7.6,.15,15,.24), (.18,3.14,.25,5.72),
                        (14.99,6.6,.24,12.64), (13.84,12.88,1.99,.23)]:
        box(x, y, 24.69, w, d, .56, shade)
    for x, y in [(3.2, 12), (9, 21.6)]:
        box(x, y, 29, 2.8, 3.6, .32, iron)
        box(x, y, 29.32, 2.58, 3.36, .15, glass("81949b"))
        if m.detail:
            for dy in (-.84,0,.84):
                box(x, y+dy, 29.47, 2.61, .07, .07, edge)
    for y in (8.1, 10.3, 12.5):
        box(11.42, y, 29, 1.72, 1.85, 1.12, "bbb4a3")
        if m.detail:
            m.column(11.42, y, 30.12, .66, .09, iron, 12)
            m.column(11.42, y, 30.21, .19, .08, edge, 8)
    for x in (2.1, 6.9, 10.3):
        box(x, 4.7, 24.69, 2.16, .79, .62, "93634b")
        box(x, 4.7, 25.31, 2.01, .7, .48, "596346")
