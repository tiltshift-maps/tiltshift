"""114 Waverly Place. Local x increases towards 116, y into the garden."""
from math import cos, sin, pi
from art import glass, metal, brick, room_window, warm

PLACE = dict(name="114 Waverly Place", group="building",
             at=[-73.99937361, 40.73240163], angle=147.152,
             replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -8.65, 7.85, 20.88, 43, -141])

F = -8.774
W = 3.311
iron = metal("26252a")
gold = "f1ce83"
edge = "ffe1a0"
stone = "96887a"


def build(m):
    box = m.box
    # Flush party walls and recessed terrace behind the shaped attic.
    box(0, 0, 0, 2*W, -2*F, 14, brick("ad7961"), top=stone)
    box(0, .88, 14, 2*W, -2*F-1.76, 1.57, brick("ad7961"), top="978476")
    box(0, F-.022, 0, 2*W, .044, 14, gold)
    for side in (-1, 1):
        box(side*(W-.09), .88, 15.57, .18, -2*F-1.76, .56, "ab907b")
        box(side*(W-.09), .88, 16.13, .18, -2*F-1.76, .07, stone)
    box(0, -F-.10, 15.57, 2*W-.36, .20, .5, "a07763")

    def front(x, z, w, depth, h, color):
        box(x, F-.04-depth/2, z, w, depth+.01, h, color)

    # Curving shoulders and raised central crest, extruded back to the deck.
    half = [(0, 16.51), (.38, 16.46), (.82, 16.24), (1.37, 16.14),
            (1.86, 15.93), (2.29, 15.55), (2.64, 14.94),
            (2.86, 14.47), (3.08, 14.26), (W, 14.22)]
    for x in (-W, W):
        m.quad((x,F-.05,14), (x,F+.24,14), (x,F+.24,14.22), (x,F-.05,14.22), gold)
    # Fold the flashing over the shaped parapet.
    def strip(a, b, y, back, c):
        x, z = a
        u, h = b
        m.quad((x,y,z), (u,y,h), (u,back,h), (x,back,z), c)

    profile = [(-x,z) for x,z in half[:0:-1]] + half
    for (x,z),(u,h) in zip(profile, profile[1:]):
        for y, reverse in ((F-.05, False), (F+.24, True)):
            points = [(x,y,13.99), (u,y,13.99), (u,y,h), (x,y,z)]
            m.quad(*(points[::-1] if reverse else points), gold)
        m.quad((x,F-.11,z), (u,F-.11,h), (u,F-.11,h+.09), (x,F-.11,z+.09), stone)
        strip((x,z+.09), (u,h+.09), F-.11, F+.24, stone)
        strip((x,z), (u,h), F-.11, F-.05, edge)

    def bars(x, y, z, w, height, count):
        box(x,y,z+height,w+.05,.056,.055,iron)
        n = count if m.detail else max(2, count//3)
        for i in range(n+1):
            box(x+w*(i/n-.5),y,z,.04,.044,height,iron)

    def balcony(x, z, width, projection, height):
        front(x,z-.15,width,projection,.15,edge)
        bars(x,F-projection,z,width-.07,height,round(width/.145))
        if m.detail:
            for side in (-1,1):
                box(x+side*(width-.07)/2,F-projection/2,z+height,
                    .045,projection,.05,iron)
            if projection > .3:
                front(x,z-.32,.48,projection*.73,.17,gold)
                front(x,z-.46,.23,projection*.45,.14,gold)

    def sash(x, z, width, height, cols, rows, rear=False):
        y = -F if rear else F
        sign = 1 if rear else -1
        box(x,y+sign*.065,z,width,.14,height,iron)
        paint = room_window("526975" if rear else "485969", x, y, z+.2 if z == 13.14 else z)
        box(x,y+sign*.14,z+.08,width-.14,.035,height-.16,paint)
        for j in range(1,cols):
            box(x+width*(j/cols-.5),y+sign*.165,z+.04,.069,.045,height-.08,iron)
        if m.detail:
            for j in range(1,rows):
                box(x,y+sign*.19,z+height*j/rows-.017,width-.08,.08,.034,iron)
            if not rear and rows > 1:
                for j in range(cols):
                    front(x+width*((j+.5)/cols-.5),z+.04,.028,.144,height-.08,iron)
        return paint

    def arch(x, z, radius, rise, paint, fan=True):
        n = 16 if m.detail else 10
        def point(i, scale, offset):
            a = pi*i/n
            return (x+radius*scale*cos(a), F-offset, z+rise*scale*sin(a))
        for i in range(n):
            m.tri((x,F-.15,z),point(i,.9,.15),point(i+1,.9,.15),paint)
            m.quad(point(i,.9,.15),point(i,1,.15),
                   point(i+1,1,.15),point(i+1,.9,.15),iron)
            m.quad(point(i,1,.15),point(i,1,.04),
                   point(i+1,1,.04),point(i+1,1,.15),iron)
        if fan and m.detail:
            for j in range(1,5):
                m.beam((x,F-.15,z),point(n*j/5,.95,.15),.022,iron,4)

    for x in (.21, 2.0):
        sash(x,.16,.96,.64,2,1)
        pane = sash(x,1.14,1.16,2.47,2,5)
        arch(x,3.61,.49,.54,pane)
    sash(-1.95,1,1.47,2.65,2,1)
    arch(-1.95,3.65,.66,.65,glass("48413b"))
    front(-1.95,1,1.39,.17,.37,iron)
    for x in (-2.88,-1.02):
        front(x,3.29,.115,.15,.26,iron)
        front(x,3.55,.15,.18,.17,warm("ffe0a1"))
    for j in range(5):
        box(-1.95,F-.21-.29*j,0,1.93,.42,1-.2*j,stone)
    for x in (-2.86,-1.04):
        for j in range(5):
            box(x,F-.24-.29*j,1-.2*j,.047,.05,.78,iron)
        m.beam((x,F-.24,1.77),(x,F-1.4,.97),.042,iron,5)
    bars(1.2,F-1.39,.1,3.89,.8,24)
    box(1.2,F-1.39,0,4,.18,.1,stone)

    for z, h in ((5.02,3.15),(8.77,2.54)):
        sash(-1.99,z+.36,.94,h-.53,2,4)
        balcony(-1.99,z+.36,1.44,.46,.27)
        sash(1.18,z,3.34,h,4,5)
        balcony(1.18,z,4.02 if z<6 else 3.36,.52 if z<6 else .19,.41)
    if m.detail:
        for x in (-3.16,3.16):
            front(x,0,.067,.08,11.96,"dcae67")
        for x,w in ((-1.99,1.09),(1.18,2.65)):
            box(x,F-.31,5.4 if x<0 else 5.03,w,.23,.21,"384b33")

    # Five small openings behind the broad pierced balcony.
    for j in range(-2,3):
        front(j*.94,12.24,.55,.07,.47,glass("3d3733"))
        front(j*.94,12.71,.43,.07,.09,iron)
    balcony(0,12.24,6.61,.71,.24)
    for side in (-1,1):
        front(side*2.97,11.71,.36,.57,.38,gold)
        front(side*3.02,12.24,.54,.71,.49,gold)
    pane = sash(0,13.14,2.95,1.61,6,1)
    arch(0,14.75,1.475,.91,pane,False)
    for j in range(-2,3):
        front(j*2.95/6,14.72,.062,.14,.86*(1-(j/3)**2)**.5,iron)
    front(0,13.02,3.18,.21,.12,edge)

    for z in (1.12,5.02,8.77,12.42):
        for x in (-1.51,1.51):
            sash(x,z,2.5,2.39,3,4,True)
            box(x,-F+.09,z-.11,2.63,.25,.11,stone)

    # Terrace, access head and mechanical curb.
    box(0,-3.82,15.57,5.86,6.22,.08,"ceb499")
    box(0,F+1,14,4.36,1.52,1.59,"645954")
    box(-1.87,4.24,15.57,2.11,6.7,1.62,"857970")
    box(-1.87,4.24,17.19,2.23,6.84,.14,"c6c3b7")
    box(-1.87,.88,15.57,1.48,.09,1.52,glass("526168"))
    box(1.56,4.76,15.57,1.97,4.32,.16,stone)
    for y in (3.47,4.76,6.05):
        box(1.56,y,15.73,1.48,1.04,.78,"bdb9ab")
        if m.detail:
            m.column(1.56,y,16.51,.39,.04,iron,10)
    if m.detail:
        for j in range(11):
            box(0,-6.8+.55*j,15.65,5.84,.025,.014,"ab9279")
