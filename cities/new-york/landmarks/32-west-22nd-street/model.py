"""Schickel & Ditmars store and loft. X runs west, Y into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="32 West 22nd Street", group="building",
             at=[-73.99196208, 40.74144995], angle=150.98772,
             replace=[[0, 0, 1.4, 1.4]], frame=320, view=[0, -12.8, 10, 20.45, 33, -111])


def build(m):
    stone, edge, shadow = "f1e8d7", "fff6e5", "c4b39c"
    iron, zinc = metal("242732"), metal("525963")
    front = -13.326
    half = 4.8435
    width = 2*half
    m.box(0, .16, 0, width, 26.332, 23.28, brick("92715e"), top="645f60")

    # Depth measured out from the stone pier face. Recess the entire sash plane.
    def face(x, z, w, h, paint, out=0, back=-.32):
        assert w > 0 and h > 0 and out > back
        m.box(x, front-(out+back)/2, z, w, out-back, h, paint)

    def console(x, z, size):
        face(x, z, size, .16, shadow, .18, 0)
        face(x, z+.16, size*.78, .72, stone, .21, 0)
        face(x, z+.88, size, .19, edge, .36, 0)
        if m.detail:
            for n in (-2,-1,0,1,2):
                face(x+n*size*.135, z+.25, .036, .53, shadow, .236, .21)
            for level, radius in ((.2,.088),(.94,.135)):
                m.beam((x-size*.45,front-.265,z+level),
                       (x+size*.45,front-.265,z+level), radius, stone, 10)

    piers = (-4.52, -1.95, 1.95, 4.52)
    for i,x in enumerate(piers):
        foot = 0 if i != 1 else 4.58
        face(x, foot, .647 if i in (0,3) else .64, 22.19-foot, stone)
        if foot == 0:
            face(x, 0, .64, .59, "887768", .055, 0)
        console(x, 7.52, .59)
        console(x, 20.99, .57)
        if m.detail:
            face(x, 9.22, .42, 11.52, "e4dac9", .035, 0)
            face(x, 7.18, .46, .24, shadow, .06, 0)
            face(x, 7.22, .36, .16, edge, .094, .06)

    # Three shop lights including double doors. Separate bracketed office entry.
    face(-1.283, 3.92, 5.826, .66, zinc, .01)
    for i,x in enumerate((-3.225,-1.283,.659)):
        face(x, 0, 1.942, 3.92, zinc, -.13)
        face(x, .59, 1.72, 3.2, room_window("41515a",x,front,.59), -.085,-.13)
        face(x, .51, 1.9, .08, metal("747d81"), .015,-.13)
        if i == 1:
            face(x, .59, .09, 2.46, zinc, -.025,-.085)
            face(x, 3.05, 1.72, .13, zinc, -.025,-.085)
        if m.detail:
            face(x, .14, 1.65, .25, "363c44", -.065,-.13)
            for sign in (-1,1):
                face(x+sign*.907, 0, .094, 3.92, zinc, -.012,-.13)
    face(3.253, 0, 1.886, 3.86, glass("302e31"), -.22)
    face(3.19, 0, .1, 3.86, iron, -.16,-.22)
    for z in (.12, 2.43, 3.68):
        face(3.253, z, 1.886, .1, iron, -.11,-.22)
    face(3.253, 3.86, 1.886, .72, shadow)
    face(3.253, 4.58, 3.1, .24, stone, .42)
    face(3.253, 4.82, 3.16, .11, edge, .5)
    for x in (1.95,4.52):
        console(x, 3.51, .6)
    if m.detail:
        face(3.25, 4.05, 1.5, .32, stone, .05,0)

    # Stone apron panels and independent window assemblies.
    bays = ((-3.235,1.923),(0,3.26),(3.235,1.923))
    for j,(x,w) in enumerate(bays):
        base = 4.93 if j==2 else 4.58
        face(x, base, w, 5-base, stone)
        face(x, 8.12, w, .88, stone)
        for row,(sill,head) in enumerate(((5,8.12),(9,12.04),(12.94,15.41),
                                          (16.31,18.78),(19.68,22.19))):
            h = head-sill
            if row >= 2:
                face(x, sill-.9, w, .9, stone)
                face(x, sill-.16, w+.19, .16, edge, .215,0)
                if m.detail:
                    face(x, sill-.73, w-.39, .46, shadow, .055,0)
                    face(x, sill-.67, w-.52, .34, stone, .09,.055)
                    face(x, sill-.82, w+.07, .09, edge, .12,0)
                    for sign in (-1,1):
                        a = x+sign*(w/2-.065)
                        face(a, sill-.73, .16, .57, shadow, .13,0)
                        face(a, sill-.36, .19, .2, stone, .185,.13)
            face(x, sill, w, h, iron, -.235)
            tint = ("465565","536475","687987")[(j+row//3)%3]
            face(x, sill+.095, w-.19, h-.19, room_window(tint,x,front+.19,sill), -.19,-.235)
            divisions = 3 if j==1 and row==0 else 2
            for k in range(1,divisions):
                face(x+w*(k/divisions-.5), sill, .145 if j==1 else .087, h, iron, -.105,-.19)
            face(x, sill+h*.46, w, .085, iron, -.063,-.19)
            if m.detail:
                if row==0 or (j==0 and row>=2):
                    face(x, head-.56, w, .09, iron, -.071,-.19)
                if j==1 and row>=2:
                    for k in (-2,-1,1,2):
                        face(x+k*w/6, sill+.095, .045, h-.19, iron, -.14,-.19)

    face(0, 8.61, width, .21, shadow, .295,0)
    face(0, 8.82, width, .18, edge, .39,0)
    face(0, 22.19, width, 1.09, iron, .12)
    face(0, 22.19, width, .18, edge, .26,.12)
    face(0, 23.03, width, .25, iron, .64,.12)
    for x in piers:
        face(x, 22.4, .45, .63, iron, .51,.12)
    if m.detail:
        for n in range(-31,32):
            face(n*.152, 8.67, .087, .15, stone, .34,.295)
        for n in range(-14,15):
            x = n*.316
            if min(abs(x-p) for p in piers)>.34:
                face(x, 22.81, .155, .22, zinc, .425,.12)
        face(0, 23.15, width, .08, zinc, .695,.64)

    # Rear service windows facing the interior gap.
    for row in range(6):
        z = 1.35+row*3.59
        for x in (-3.46,-1.52,1.52,3.46):
            m.box(x, 13.36, z, 1.22, .068, 2.12, room_window("4d5961",x,13.326,z))
            if m.detail:
                m.box(x, 13.431, z+1, 1.24, .074, .08, iron)
                m.box(x, 13.43, z-.14, 1.45, .208, .14, shadow)

    # Dark membrane, low perimeter and staggered pale roof plant.
    for x in (-4.74,4.74):
        m.box(x, 0, 23.28, .2, 26.65, .36, "a89c90")
    for y in (-13.22,13.22):
        m.box(0, y, 23.28, 9.28, .21, .36, "a89c90")
    for x,y,w,d,h in [(-2,-5,4.36,4.1,.82),(-2,-1.9,4.1,1.48,.78),
                      (-2,1.5,3.92,2.45,1.22),(2.68,.6,1.89,3.32,.6),
                      (2.5,4.65,2.54,3.25,2.52)]:
        m.box(x,y,23.28,w,d,h+(0 if m.detail else .125),"91897f",top="dcd6c8")
        if m.detail:
            m.box(x,y,23.28+h,w-.28,d-.26,.07,"bdc0b9")
            for k in range(-2,3):
                m.box(x,y+k*(d-.45)/5,23.35+h,w-.47,.08,.055,zinc)
    for x in (-.12,1.38):
        m.column(x,-10.55,23.28,.23,.56,zinc,8,cap="363237")
