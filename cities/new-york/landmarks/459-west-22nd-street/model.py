"""The connected brownstones at 457 and 459, facing West 22nd."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="457–459 West 22nd Street", group="building",
             at=[-74.00346036, 40.74673388], angle=-29.063425,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -5, 10.5, 20.42, 53, 23])

iron = metal("34393b")
wood = "382a26"
stone = "ba8c78"
trim = "ca9d86"
shadow = "795447"
bays = (-3.54, -1.18, 1.18, 3.54)


def build(m):
    box = m.box
    # Continuous side walls below the three registered planes.
    box(0, 0, 0, 9.912, 16.901, 18.5, brick("96685a"), top="96867c")
    box(0, 1, 18.5, 9.912, 6.16, 2.6, "988379", top="d3cfc4")
    box(0, 6.265, 18.5, 9.912, 4.37, .1, "b3aba0")
    box(0, -8.47, 0, 9.91, .09, 4.68, shadow)
    box(0, -8.47, 4.68, 9.91, .09, 13.31, "c29986")
    for i in range(10):
        box(0, -8.53, .24 + .44*i, 9.9, .09, .405, stone)
    box(0, -8.56, 4.55, 9.9, .22, .19, trim)

    def fence(x, y, z, w, h, count):
        for dz in (.09, h):
            box(x, y, z+dz, w, .075, .065, iron)
        n = count if m.detail else 4
        for i in range(n+1):
            box(x+w*(i/n-.5), y, z, .046, .055, h, iron)

    def arch(x, z, w, h, rise, paint, y):
        # Front-facing arch with a single material across the fan and sash.
        a = w/2
        m.quad((x-a,y,z), (x+a,y,z), (x+a,y,z+h), (x-a,y,z+h), paint)
        n = 12 if m.detail else 6
        for i in range(n):
            def end(j):
                t = pi*j/n
                return (x+a*cos(t), y, z+h+rise*sin(t))
            m.tri((x,y,z+h), end(i), end(i+1), paint)

    for x in bays:
        for z, w, h, rise in [(1.25,1.35,2.24,.64), (5.3,1.34,3.28,.16),
                              (10,1.21,2.57,.14), (14.3,1.07,1.96,.12)]:
            door = z == 1.25 and x == 1.18
            if door:
                z,w,h,rise = .94,1.57,2.55,.75
            y = -8.64 if z < 2 else -8.55
            arch(x,z-.06,w+.19,h+.13,rise+.06,wood,y)
            arch(x,z,w,h,rise,glass("574a39") if door else
                 room_window("52616a",x,-8.45,z),y-.035)
            if door:
                for side in (-1,1):
                    xx = x+side*.39
                    box(xx,y-.08,z,.77,.07,2.53,wood)
                    box(xx,y-.13,z+1.13,.49,.05,1.2,glass("4c4a41"))
                    box(xx,y-.13,z+.23,.51,.055,.72,"493632")
                    box(xx,y-.13,z,.75,.06,.13,metal("ac8952"))
                    box(x+side*.82,y-.23,3.31,.16,.19,.22,warm("ffe0aa"))
                box(x,y-.13,3.47,1.65,.16,.12,iron)
                continue
            box(x,y-.06,z-.13,w+.23,.22,.12,stone)
            if m.detail:
                box(x,y-.061,z,w*.037,.045,h+rise,iron)
                box(x,y-.067,z+h*.53,w,.05,.06,iron)
                if z < 2:
                    box(x,y-.07,z+h,w,.06,.065,iron)
                    for j in range(9):
                        t = pi*(j+.5)/9
                        a = (x+.79*cos(t),y-.02,z+h+.76*sin(t))
                        b = (x+1.07*cos(t),y-.02,z+h+1.02*sin(t))
                        m.beam(a,b,.024,shadow,4)
            if z == 5.3:
                box(x,-8.71,5.12,1.51,.48,.13,iron)
                fence(x,-8.92,5.24,1.42,.89,10)
                for s in (-1,1):
                    box(x+s*.71,-8.73,6.13,.05,.39,.065,iron)
                if m.detail:
                    for j in range(5):
                        xx = x+(j-2)*.284
                        for s in (-1,1):
                            for dz in (5.37,5.96):
                                m.beam((xx,-8.96,dz),(xx+s*.12,-8.96,5.66),.021,iron,4)

    # Short flight with level landing before the brass foot plates.
    box(1.18,-9.12,0,2,1.2,.94,stone)
    for i in range(5):
        box(1.18,-9.87-.295*i,0,2,.3,.78-i*.156,trim)
    for x in (.21,2.15):
        box(x,-9.17,1.78,.075,1.16,.08,iron)
        m.beam((x,-9.72,1.82),(x,-11.2,1.02),.055,iron)
        for j in range(11):
            box(x,-8.62-.255*j,.9-max(0,j-4)*.132,.055,.06,.92,iron)

    for z,d,h,c in [(17.32,.25,.12,iron),(17.44,.32,.58,"494546"),
                    (18.02,.59,.17,iron),(18.19,.78,.21,"454647"),
                    (18.4,.83,.1,"746f68")]:
        box(0,-8.44-d/2,z,9.91,d,h,c)
    for j in range(8):
        x = (j-3.5)*1.34
        box(x,-8.83,17.22,.23,.38,.84,iron)
        if m.detail:
            box(x,-8.89,17.83,.32,.54,.18,"535153")
            box(x,-8.79,17.15,.29,.31,.18,iron)

    # Garden face and stacked iron balconies.
    for k,z in enumerate((1.1,5.25,9.92,14.1)):
        for x in bays:
            box(x,8.49,z,1.46,.11,2.6,wood)
            box(x,8.57,z+.09,1.28,.07,2.41,room_window("596369",x,8.45,z))
            if m.detail:
                box(x,8.62,z+1.4,1.36,.05,.065,iron)
                box(x,8.57,z-.1,1.61,.31,.13,"c7a791")
        if k in (1,2):
            box(0,9.16,z-.15,9.24,1.45,.16,"76665d")
            fence(0,9.85,z,9.14,1,46)
            for x in (-4.57,4.57):
                box(x,9.18,z+1,.07,1.4,.07,iron)
                box(x,9.18,z,.07,1.4,.09,iron)

    # Recessed rooftop rooms, terraces and roof lights.
    for x in bays:
        for y in (-2.12,4.12):
            box(x,y,18.63,1.83,.11,2.14,iron)
            box(x,y+(.08 if y>0 else -.08),18.74,1.61,.065,1.91,
                room_window("465864",x,y,18.74))
    for x in (-4.83,4.83):
        box(x,-5.26,18.5,.2,6.35,.41,"ac9583")
        box(x,6.27,18.6,.2,4.34,.35,"ac9583")
    for x,y in ((-2.42,.45),(.48,1.38)):
        box(x,y,21.1,1.44,1.64,.08,"716d69")
        box(x,y,21.18,1.21,1.41,.05,glass("64747d"))
    for x in (-3.47,3.45):
        box(x,-4.85,18.5,1.73,4.72,.12,"907261")
        box(x,6.09,18.6,1.8,2.65,.11,"927363")
        box(x,7.89,18.6,1.37,.81,.63,"aaa69e")
        if m.detail:
            m.column(x,7.89,19.23,.29,.04,iron,10)
            for j in range(10):
                box(x,-6.91+j*.46,18.62,1.72,.035,.025,"62564f")
    fence(0,-7.74,18.5,9.45,.97,36)
    fence(0,8.31,18.6,9.45,.92,36)
