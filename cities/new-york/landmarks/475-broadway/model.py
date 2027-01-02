"""The north half of the through-block Hohner lofts."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Hohner Building II (475 Broadway)", group="building",
             at=[-74.0006849, 40.72153008], angle=57.07055,
             replace=[[0, 0, 2, 2]], frame=340, view=[0, -30.4, 19, 20.15, 29, -63])

stone, cream, shade = "dfc9ac", "f6e6cc", "aa8d71"
bronze, copper, edge = metal("666446"), metal("458779"), metal("86baa0")
sash, roof = "383e3b", "ccc7bc"
W, D = 4.021, 30.4


def build(m):
    # Split at the two changes of deck height around the open court.
    side = brick("b18a70")
    def block(x0, x1, y0, y1, z, h, paint=side):
        assert x1 > x0 and y1 > y0 and h > z
        m.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], z, h, paint, roof)

    block(-W,W,-D,-9.53,0,38.3)
    block(-W,W,-9.53,-4.78,0,37.7)
    block(-W,-.05,-4.78,5.21,0,16.1)
    block(-.05,W,-4.78,1.36,0,33)
    block(-.05,W,1.36,5.21,0,37.8)
    block(-W,W,5.21,9.81,0,37.8)
    block(-W,W,9.81,D,0,38.1)

    # Stepped penthouses with narrow returns on the north side.
    for z,h,a,b,c,d,x in [(38.3,41.4,-20.34,-9.53,-25.04,-13.93,1.73),
                           (38.1,41.8,9.81,20.63,14.04,19.1,2.41)]:
        block(-W,2.41,a,b,z,h,brick("c5ab92"))
        block(2.41,W,max(a,c),d,z,h,brick("c5ab92"))
        if c < a:
            block(x,W,c,a,z,h,brick("c5ab92"))
        for i in range(3):
            m.box(-3+i*1.77,(a+b)/2,h,1.58,2.75,.09 if m.detail else .125,metal("58646b"))
            if m.detail:
                for j in range(4):
                    m.box(-3+i*1.77,(a+b)/2-1+j*.67,h+.09,1.49,.6,.035,glass("40596b"))
        sign = -1 if a < 0 else 1
        terrace = m.wall((0,a if sign < 0 else b),(-sign,b if sign > 0 else a))
        for i in range(3):
            terrace.panel(sign*(2.85-i*1.75),z+.18,1.53,2.46,glass("567381"))
    block(1.77,W,23.62,28.58,38.1,41.2)
    for y,z in [(-7,37.7),(7.4,37.8),(-23,38.3),(25,38.1)]:
        for x in (-3,-1.6):
            m.box(x,y,z,1.12,1.87,1.02,metal("918d82"))
            if m.detail:
                m.column(x,y,z+1.02,.43,.11,sash,10)
    for y0,y1,z in [(-D,-9.53,38.3),(-9.53,-4.78,37.7),(5.21,9.81,37.8),(9.81,D,38.1)]:
        for x in (-W+.09,W-.09):
            m.box(x,(y0+y1)/2,z,.18,y1-y0,.36,shade)
    for y,s in [(-4.78,-1),(5.21,1)]:
        court = m.wall((0,y),(s,y))
        for z in (17.4,21.7,26,30.3,34.6):
            for x in (-3,-1.25):
                court.panel(s*x,z,1.18,2.45,room_window("526270",x,y,z))
    front(m,m.wall((0,-D),(1,-D)))
    mercer(m,m.wall((0,D),(-1,D)))


def storefront(m,w,high):
    height = 9 if high else 5.95
    w.box(0,0,7.96,.12,height,stone if high else bronze,.06)
    w.box(-.16,0,6.84,.1,height-.66,bronze,.17)
    for i,(x,width) in enumerate([(-2.68,1.55),(-.16,3.08),(2.36,1.55)]):
        w.panel(x,.14,width,3.68 if high else 4.95,glass("344b50"),.25)
        w.box(x,2.86,width,.12,.13,bronze,.28)
        if i != 1:
            w.box(x,0,.09,.13,2.86,bronze,.29)
        if high:
            u = -2.4+2.24*i
            w.panel(u,4.87,2.09,3.32,room_window("66797b",u,-D,4.87),.26)
            w.box(u,7.27,2.1,.14,.14,bronze,.3)
    if m.detail:
        for i in range(5 if high else 0):
            x = -2.84+1.34*i
            for j in range(7):
                w.box(x+(j-3)*.17,4.13+.04*(j-3)**2,.15,.11,.12,"b5a574",.25)
        for x in (-3.66,3.35):
            w.box(x,0,.13,.16,height-.42,cream,.19)


def front(m,w):
    w.box(0,9,8.04,.12,29.28,stone,.06)
    storefront(m,w,True)
    for z,h,d in [(9,.48,.48),(18.05,.56,.55),(22.49,.19,.32),
                  (31.68,.72,.57),(35.92,.37,.38)]:
        w.box(0,z,8.04,d,h,shade,d/2+.03)
        w.box(0,z+h,8.04,d+.16,.15,cream,d/2+.09)
        if m.detail:
            for i in range(31):
                w.box(-3.86+i*.257,z+h-.15,.13,.19,.15,stone,d+.04)
    if m.detail:
        for i in range(23):
            w.panel(0,9.76+i*.36,8.02,.038,shade,.14)
    for row,(z,h,width) in enumerate([(9.85,3.36,1.52),(14.12,3.24,1.52),
                                      (18.96,3.05,1.67),(23.48,3.12,1.67),
                                      (27.85,3.48,1.67),(32.87,2.69,1.15)]):
        attic = row == 5
        for i in range(4 if attic else 3):
            x = (-2.64+i*1.58 if attic else -2.44+i*2.26)
            paint = room_window(("536977","68808b","485f70")[(i+row)%3],x,-D,z)
            if row == 4:
                w.arch(x,z,width,h,paint,.2,12)
                spring = z+h-width/2
                def point(j,r):
                    return w.pt(x+r*cos(j*pi/12),spring+r*sin(j*pi/12),.33)
                for j in range(12):
                    w.model.quad(point(j,.835),point(j,1.03),point(j+1,1.03),point(j+1,.835),cream)
                w.box(x,z+h-.05,.23,.3,.37,shade,.32)
            else:
                w.panel(x,z,width,h,paint,.2)
            w.box(x,z+h*.47,width,.14,.086,sash,.24)
            w.box(x,z-.15,width+.38,.36,.15,cream,.25)
            if row < 2:
                w.box(x,z+h,width+.41,.29,.2,cream,.23)
            if m.detail:
                for s in (-1,1):
                    w.box(x+s*(width/2+.077),z,.154,.22,h-(width/2 if row==4 else 0),cream,.22)
                if row == 3:
                    for j in range(8):
                        w.box(x-.7+j*.2,22.83,.088,.21,.5,cream,.29)
                    w.box(x,26.91,1.38,.18,.48,shade,.19)
                    w.box(x,27,1.2,.15,.3,cream,.3)
    for x,width in [(-3.75,.52),(3.52,.94)]:
        w.box(x,18.76,width,.31,12.46,stone,.31)
        w.box(x,31.22,width+.02,.43,.46,cream,.32)
        if m.detail:
            for j in range(round(width/.12)):
                w.panel(x-width/2+.07+j*.12,23.2,.045,7.87,shade,.49)
    for i in range(3):
        x = -1.85+i*1.58
        m.column(x,-D-.24,32.72,.14,3.2,cream,8)
    w.box(0,36.29,8.04,.42,1.75,copper,.21)
    w.box(0,36.39,8.04,.66,.16,edge,.33)
    for i in range(10):
        w.box(-3.85+i*.85,36.55,.23,.72,1.19,edge,.7)
    w.box(0,37.74,8.04,1.19,.38,copper,.6)
    w.box(0,38.12,8.04,1.23,.19,edge,.62)
    for x in (-3.78,3.58):
        w.box(x,38.31,.45,.57,.26,copper,.7)


def mercer(m,w):
    storefront(m,w,False)
    w.box(0,5.95,8.04,.16,32.15,brick("cfb899"),.08)
    for i in range(7):
        z = 6.31+4.23*i
        w.box(0,z-.22,8.04,.32,.14,shade,.17)
        for j in range(4):
            x = -2.71+j*1.81
            w.panel(x,z,1.24,2.77,room_window("516778",-x,D,z),.21)
            w.box(x,z+1.39,1.24,.14,.1,sash,.23)
            if m.detail:
                w.box(x,z+2.77,1.52,.22,.23,stone,.22)
                for s in (-1,1):
                    w.box(x+s*.65,z,.06,.12,2.77,sash,.2)
    for z in (34.85,37.64):
        w.box(0,z,8.04,.36,.2,cream,.21)
    for i in range(14):
        w.box(-3.77+i*.58,35.61,.36,.19,1.06,stone,.225)
