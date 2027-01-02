"""Through loft, West Broadway at local +Y and Wooster at -Y."""
from art import brick, metal, room_window, glass, circle, rectangle, turf

PLACE = dict(name="383 West Broadway / 69 Wooster Street",
             at=[-74.002072, 40.72369688], angle=57.325, group="building",
             view=[-.3, 25, 14, 19.85, 46, 133], frame=320, detail=48,
             replace=[[0, 0, 3, 3]])

WEST, EAST = 29.861, -30.267
PLAN = [(-8.611, EAST), (7.994, EAST), (7.994, WEST), (-8.603, WEST),
        (-8.612, 1.462), (-6.615, 1.46), (-4.12, .09), (-4.114, -8.293),
        (-6.614, -9.897), (-8.611, -9.895)]
IRON = metal("313138")
EDGE = metal("525159")
BONE = "eadbc1"
SASH = metal("37383c")
ZINC = metal("969c9b")


def frontage(m, west):
    face = WEST if west else EAST
    sign = 1 if west else -1

    # u increases to the viewer's right. Depth is measured from the brick face.
    def part(u, z, w, h, paint, out, back=-.025):
        assert w > 0 and h > 0 and out > back
        m.box(-.305-sign*u, face+sign*(out+back)/2, z, w, out-back, h, paint, bottom=m.detail or out > .16)

    def pane(u, z, w, h, tone):
        assert w > .2 and h > .3
        color = room_window(tone, -.305-sign*u, face, z)
        part(u, z, w, h, color, .105, .045 if m.detail else -.01)
        if m.detail:
            part(u, z-.083, w+.16, h+.166, SASH, .065)
            part(u, z+h*.46, w+.05, .087, SASH, .146, .06)
            part(u, z+h*.78, w+.05, .055, EDGE, .14, .06)

    # Painted iron shop frame, recessed door leaves and clerestories
    part(0, 0, 16.52, 6.06, IRON, .14)
    edges = [-8.04, -4.84, -1.64, 1.64, 4.84, 8.04] if west else [-8.04,-5.55,0,5.55,8.04]
    for j, (a,b) in enumerate(zip(edges, edges[1:])):
        u, w = (a+b)/2, b-a-.36
        door = j in ((0,2) if west else (0,3))
        base = .24 if door else .78
        part(u, base, w, 3.76-base, glass("465961" if door else "64808a"), .188, .12)
        part(u, 3.97, w, 1.24, glass("3c4e57"), .182, .115)
        if m.detail:
            part(u, 3.79, w+.09, .14, EDGE, .24, .11)
            for k in (-1,1):
                part(u+k*w/5, 3.95, .065, 1.3, IRON, .21, .13)
            if door:
                part(u, .19, .105, 3.6, IRON, .235, .12)
                for k in (-1,1):
                    part(u+k*.17, 1.05, .045, .71, metal("bf9865"), .27, .155)
            else:
                part(u, .63, w+.04, .15, EDGE, .25, .12)
                if not west:
                    part(u, .76, .09, 3.04, IRON, .23, .12)
    for u in edges:
        part(u, 0, .32, 5.54, IRON, .32)
        if m.detail:
            part(u, .02, .44, .87, EDGE, .39)
            part(u, 5.08, .46, .34, EDGE, .42)
            if west:
                part(u, .96, .14, 4.03, EDGE, .36, .29)
                part(u, 5.39, .49, .15, IRON, .49)
    part(0, 5.51, 16.54, .56, IRON, .39)
    part(0, 6.07, 16.56, .19, EDGE, .55)
    if west:
        for side in (-1,1):
            for i in range(31 if m.detail else 1):
                part(side*7.965, 6.27+i*.67, .59 if i%2 else .65,
                     .62 if m.detail else 20.68, "f6ead5", .098)
        for floor in range(5):
            z = 6.45+4.12*floor
            h = (3.39, 2.99, 2.85, 2.74, 2.99)[floor]
            for j in range(8):
                u = (j-3.5)*1.986
                pane(u,z,1.10,h,("536470","74848a","4e616a")[(floor+j*2)%3])
                part(u,z+h+.066,1.44,.214,IRON,.236)
                if m.detail:
                    part(u,z-.158,1.36,.15,EDGE,.243)
                    if floor == 2 and j in (1,7):
                        part(u,z+.54,1.29,.065,IRON,.46)
                        part(u,z-.12,1.31,.071,IRON,.47)
                        for r in range(7):
                            part(u+(r-3)*.20,z-.07,.038,.62,IRON,.44,.395)
        part(0,26.87,16.55,1.38,IRON,.28)
        part(0,26.79,16.54,.18,EDGE,.39)
        part(0,28.07,16.57,.28,EDGE,.79)
        part(0,28.35,16.59,.15,IRON,.88)
        for j in range(15):
            u = (j-7)*1.124
            part(u,27.18,.24,.90,IRON,.61)
            if m.detail:
                part(u,27.78,.36,.27,EDGE,.73)
                part(u,27.12,.31,.19,EDGE,.49)
        if m.detail:
            for i in range(44):
                part((i-21.5)*.369,27.91,.167,.14,BONE,.47,.25)
    else:
        for u in (-7.73,0,7.73):
            part(u,6.28,1.06,21.16,brick("d7c6aa"),.235)
            if m.detail:
                for j in range(32):
                    part(u,6.42+j*.626,1.09,.059,BONE,.281,.205)
            part(u,26.82,1.11,.46,BONE,.39)
            part(u,26.14,.67,.74,"b29c80",.45)
            part(u,26.25,.46,.48,BONE,.51)
        for center in (-3.865,3.865):
            for i in range(5):
                z = 6.51+i*4.10
                h = 3.36 if i==0 else 2.8
                part(center,z-.14,6.66,h+.29,IRON,.041)
                for j in range(5):
                    pane(center+(j-2)*1.307,z,1.15,h,("566973","647d87")[(j+i)%2])
                part(center,z-.21,6.68,.16,EDGE,.224)
                if m.detail and i<4:
                    part(center,z+h+.25,6.64,.14,"b9a88d",.145)
                    if i:
                        for j in range(5):
                            part(center+(j-2)*1.30,z+h+.51,1.09,.39,"c9b392",.092)
            for j in range(-4,5):
                part(center+j*.72,25.92,.65,.68,BONE if j else "aa9278",.18 if j else .32)
        part(0,27.43,16.54,.96,BONE,.19)
        part(0,28.39,16.56,.13,"c4b59e",.31)


def roof(m):
    z = 27.47
    for x, y, length in [(7.84,-.2,60.08),(-8.46,15.63,28.42),(-8.46,-20.08,20.35)]:
        m.box(x,y,z,.276,length,.93,"b6a797",top="ded6c9")
    for y in (29.7,-30.1):
        m.box(-.3,y,z,16.0,.34,.93,BONE)
    # Raised west pavilion, terrace with glazed roof lights
    m.box(-.4,16.75,z,15.45,24.6,.14,"bca997")
    m.box(-3.59,22.82,27.61,7.82,8.73,.066,turf("516846"))
    m.box(.5,10.56,27.61,12,10.94,.11,"88736b")
    wing = [(-4.73,4.97),(-.1,4.97),(.54,6.27),(5.14,6.27),
            (5.14,10.47),(-4.73,10.47)]
    m.prism(wing,z,31.2,"94897f",cap="d7cfc3")
    m.box(2.69,-5.84,z,10.58,3.69,3.93,"998e81",top="d4cbbd")
    for x in (-5.54,-1.61):
        m.box(x,19.9,27.67,3.51,3.51,.27,ZINC)
        ring = rectangle(x,19.9,3.37,3.37)
        m.prism(ring,27.94,29.18,glass("547580"),roof=rectangle(x,19.9,.22,.22))
        if m.detail:
            for p in ring:
                m.beam((*p,27.94),(x,19.9,29.21),.071,ZINC,4)
    m.box(-.65,12.36,27.71,6.2,3.57,1.46,glass("446470"))
    if m.detail:
        for i in range(7):
            m.box(-3.65+i,12.36,29.14,.078,3.61,.11,ZINC)
    m.column(2.98,7.93,31.2,1.54,.28,ZINC,8)
    m.column(2.98,7.93,31.48,1.45,.78,glass("526d78"),8,.39)
    if m.detail:
        for p in circle(2.98,7.93,1.45,8):
            m.beam((*p,31.48),(2.98,7.93,32.53),.058,ZINC,4)
    # Tank and service strip towards Wooster
    x,y = 4.45,-10.71
    m.box(x,y,z,4.28,4.32,.71,"817971")
    for i in (-1,1):
        for j in (-1,1):
            m.box(x+i*1.23,y+j*1.23,28.18,.29,.29,1.98,IRON)
    m.box(x,y,30.16,4.12,4.12,.28,IRON)
    n = 20 if m.detail else 12
    m.column(x,y,30.44,2.03,3.84,"a27c59",n)
    for h in (.25,1.29,2.45,3.54):
        m.column(x,y,30.44+h,2.073,.087,IRON,n)
    m.column(x,y,34.28,2.19,.81,metal("796555"),n,.11)
    for x,y in [(-5,-15),(4,-15),(-5,-22),(1,-24),(5,-25),(5,23)]:
        m.box(x,y,z if y<0 else 27.61,1.82,2.54,.35,"847d74")
        m.box(x,y,27.82 if y<0 else 27.96,1.52,2.20,.59,ZINC)
        if m.detail:
            for j in (-.49,.49):
                m.column(x,y+j,28.41 if y<0 else 28.55,.41,.075,IRON,8)


def build(m):
    m.prism(PLAN,0,27.47,brick("c29e85"),cap="d6cbb8")
    for west in (True,False):
        y = WEST if west else EAST
        m.box(-.305,y,5.95,16.55,.04,21.52,
              brick("f6ead6" if west else "dfd0b6"))
        frontage(m,west)
    for i in range(5):
        for j in range(4):
            y,z = -7.32+j*2.12,6.73+i*4.1
            m.box(-4.16,y,z,.14,1.22,2.61,room_window("586972",-4.16,y,z))
            if m.detail:
                m.box(-4.23,y,z+1.29,.09,1.24,.10,SASH)
                m.box(-4.23,y,z-.11,.27,1.43,.11,BONE)
    roof(m)
