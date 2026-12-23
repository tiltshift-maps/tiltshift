"""Ellis Island. The x axis runs out toward the mouth of the ferry slip."""
from math import cos, sin, pi
from art import brick, ashlar, window, glass, metal, floodlit, rectangle

PLACE = dict(name="Ellis Island", at=[-74.0405481, 40.69882755], angle=-45,
             group="attraction", view=[-2, -22, 7, 16.68, 46, -38], detail=105,
             anchor=[38, 84, 30],
             clear=[[-40,-76,101,21], [35,-77,50,21], [-108,-85,39,21],
                    [-107,-140,19,38], [-111,-189,15,16], [73,-192,34,18],
                    [-110,0,10,131], [-98,56,12,28]] +
                   [[x,-195,15,30] for x in (-89,-61,13,42)] +
                   [[x,-229,15,30] for x in (-76,-47,-1,28)],
             replace=[[-28, 92, 262, 202], [-127, -19, 62, 103],
                      [-34, -83, 192, 39], [-28, -213, 290, 68],
                      [-105, -146, 50, 82]])
RED = brick("ad5039")
WARD = brick("97604b")
STONE = ashlar("f4dfbd")
TRIM = "ffeac7"
TILE = "bc5034"
SLATE = metal("52616a")
COPPER = metal("60978e")
PANE = window("355566")


def hip(m, x, y, z, w, d, rise, paint=TILE):
    inset = min(w, d) - .65
    m.prism(rectangle(x, y, w+.7, d+.7), z, z+rise, paint,
            roof=rectangle(x, y, w-inset, d-inset))


def openings(m, x, y, w, d, h, floors, paint=PANE):
    for side in (-1, 1):
        for length, depth, u, v in [(w, d, side, 0), (d, w, 0, side)]:
            count = max(1, round(length/3.7))
            def point(s, z):
                return (x+u*s+v*(depth/2+.09), y+v*s-u*(depth/2+.09), z)
            for i in range(count):
                s = length*((i+.5)/count-.5)
                for j in range(floors):
                    z = 1.25+j*(h-1)/floors
                    t = z+min(2.45, (h-1)/floors*.62)
                    m.quad(point(s-.79,z), point(s+.79,z), point(s+.79,t), point(s-.79,t), paint)


def house(m, x, y, w, d, h, rise=3, floors=2, wall=WARD, roof=TILE, panes=PANE):
    m.box(x,y,-.55,w,d,h+.55,wall,top=False,bottom=False)
    if rise:
        hip(m,x,y,h,w,d,rise,roof)
    else:
        m.cap(rectangle(x,y,w,d),h,roof)
    if m.detail:
        m.box(x,y,h-.54,w+.48,d+.48,.48,STONE,bottom=False)
        if floors:
            openings(m,x,y,w,d,h,floors,panes)


def arch(m, x, y, z, radius, spring, side):
    def p(u, t, offset):
        return (x+side*u, y-side*offset, t)
    for r, off, color in [(radius+.65,.13,TRIM),(radius,.22,PANE)]:
        m.quad(p(-r,z,off),p(r,z,off),p(r,spring,off),p(-r,spring,off),color)
        for i in range(10):
            a, b = i*pi/10, (i+1)*pi/10
            m.tri(p(0,spring,off),p(r*cos(a),spring+r*sin(a),off),
                  p(r*cos(b),spring+r*sin(b),off),color)
    if m.detail:
        for u in (-.52,0,.52):
            m.box(x+u*radius,y-side*.34,z,.23,.18,spring-z+radius*(1-u*u)**.5,TRIM)
        m.box(x,y-side*.36,spring,2*radius,.24,.28,TRIM)


def lantern(m, x, y):
    m.box(x,y,0,8,8,23,STONE,bottom=False)
    for z,w,h,color in [(20,9,1,TRIM),(23,8.8,.8,TRIM),(23.8,6.4,7,RED),
                        (30.8,7.6,.8,TRIM),(31.6,6.6,1,floodlit("ffdea1"))]:
        m.box(x,y,z,w,w,h,color,bottom=False)
    if m.detail:
        for i in (-1,1):
            for j in (-1,1):
                m.column(x+i*3,y+j*3,23.8,.55,7,TRIM,6)
                m.column(x+i*3.3,y+j*3.3,31.6,.28,2,TRIM,5)
            m.box(x,y+i*3.22,25,2,.2,4.8,PANE)
            m.box(x+i*3.22,y,25,.2,2,4.8,PANE)
            m.box(x,y+i*4,5,2.8,.2,13,RED)
    n = 12 if m.detail else 8
    m.lathe(x,y,[(3.55,32.6),(3.65,34),(3,35.8),(1,37.6),(.38,39),(.04,41)],COPPER,n)


def station(m):
    for x in (-1,77):
        house(m,x,84,40,50,17,0,3,RED,"e9d8b9")
        m.box(x,84,17,24,32,.8,SLATE,bottom=False)
        m.box(x,84,17.8,18,26,.5,"e1d4bd",bottom=False)
        for z in (5.3,11,15.8):
            m.box(x,84,z,40.6,50.6,.52,TRIM,top=False,bottom=False)
        if m.detail:
            for s in (-1,1):
                for i in range(-3,4):
                    arch(m,x+i*4.85,84+s*25,0,1.62,3,-s)
                for i in range(-4,5):
                    m.box(x+s*20,84+5.5*i,0,.55,.78,16,STONE)
    m.box(38,84,0,38,38,20,RED,top="eddbbb",bottom=False)
    for side in (-1,1):
        y = 84-side*19
        for x in (24,38,52):
            arch(m,x,y,.2,4.85,9.5,side)
            if m.detail:
                m.box(x,y-side*.52,4.5,10,.48,.55,TRIM)
                for dx in (-4.1,4.1):
                    m.box(x+dx,y-side*.64,0,1.5,1,4.5,STONE)
                for dx in (-1.35,1.35):
                    m.box(x+dx,y-side*.68,.4,2.4,.3,3.5,glass("624834"))
                m.box(x,y-side*.85,3.9,6,1.5,.42,COPPER)
                for i in range(4):
                    m.box(x,y-side*(2.95-i*.55),i*.16,10,.56,.16,STONE)
            if m.detail:
                m.light(x,y-side*2,2,9,"ffbc72")
        for x in (18,31,45,58):
            m.box(x,y-side*.45,0,1.6,1.3,15,STONE)
            m.box(x,y-side*.45,9.1,2,1.7,.55,TRIM)
        for i in range(10):
            m.box(17.75+4.5*i,y-side*.1,16.7,2.4,.35,2.3,PANE)
        for z in (14.9,19.4):
            m.box(38,y,z,44,1.3,.6,TRIM)
        for x in (14,62):
            lantern(m,x,84-side*20)
    # High registry hall, transverse gables and the glazed rear gallery.
    m.box(38,84,20,56,23,3,RED,top=False)
    hip(m,38,84,23,56,23,5.2,"af422f")
    for x in (25,38,51):
        m.box(x,84,20,11,33,2,RED,top=False)
        hip(m,x,84,22,11,33,4)
    house(m,38,114,38,21,6,0,1,STONE,"a2b1ae")
    for x in (24,33,42,51):
        hip(m,x,114,6,7,19,1.5,glass("87aeb7"))
    for x in (31,45):
        m.light(x,61,3,13,"ffd49a",True)


def service(m):
    # Dormitory courtyard and powerhouse.
    for x,y,w,d in [(-46,85,22,38),(-21,105,72,14),(-21,172,71,22),
                    (-47,136,20,49),(4,136,21,49)]:
        house(m,x,y,w,d,14,0,3,RED,SLATE)
        if m.detail:
            m.box(x,y,4.5,w+.5,d+.5,.5,TRIM,top=False,bottom=False)
            for s in (-1,1):
                m.box(x,y+s*(d/2-.28),14,w,.56,.65,TRIM)
                m.box(x+s*(w/2-.28),y,14,.56,d-1.12,.65,TRIM)
            for i in (-1,0,1):
                u,v = (i*w/3,0) if w>d else (0,i*d/3)
                m.box(x+u,y+v,14,3,4,1.1,STONE,top=SLATE)
                hip(m,x+u,y+v,15.1,3,4,.75,glass("8eb1b3"))
    house(m,-17,136,22,48,5,0,1,STONE,"968979")
    house(m,-100,85,21,38,10,4,2,RED)
    house(m,-89,131,23,55,9,4,2,RED)
    house(m,-72,84,32,28,5,1,1,RED,SLATE)
    house(m,-65,162,10,17,5,2,1)
    house(m,-95,177,4,25,3,0,0,WARD,SLATE)
    m.column(-101,116,0,3,34,RED,12,1.95)
    m.column(-101,116,34,2.2,1.3,WARD,12)
    for i in (-1,1):
        for j in (-1,1):
            m.beam((-71+i*5,130+j*5,0),(-71+i*3,130+j*3,24),.42,TRIM)
    m.column(-71,130,20,2,4,TRIM,12,5)
    m.column(-71,130,24,5,10,"f7f4df",12)
    m.column(-71,130,34,5.5,3,TRIM,12,.15)
    # Low covered passage around the head of the slip.
    house(m,-111,-12,6,124,4,1.6,1,STONE,COPPER)
    house(m,-98,56,9,26,5,2,1,RED)
    house(m,-106,46,9,6,4.3,1,0,STONE,COPPER)
    for y in (-42,10):
        house(m,-138,y,35,9,6,2,1)
    house(m,-138,-16,18,43,7,3,1)
    house(m,-124,-16,14,4,4,1,0)
    house(m,-108,-16,12,56,8,3,2,RED,COPPER)
    house(m,-107,-16,14,13,12,2,2,RED,COPPER)
    m.column(-107,-16,14,3,4,STONE,8)
    m.dome(-107,-16,18,3.2,3.4,COPPER,8,3)
    m.column(-107,-16,21,.3,3,TRIM,6)


def hospital(m):
    house(m,-48,-74,150,5,4,1,1)
    house(m,-111,-60,6,33,4,1,1)
    house(m,-108,-84,36,19,9,4)
    house(m,-84,-85,11,22,8)
    for x in (-46,35):
        house(m,x,-76,30,17,12,5,3)
        for dx in (-19,19):
            house(m,x+dx,-82,10,30,13,4,3)
            if m.detail:
                m.box(x+dx,-87,15,1.3,2,3,RED)
                m.box(x+dx,-72,15,1.3,2,3,RED)
        house(m,x,-84,9,6,13,3,3)
    house(m,-5,-77,25,19,11,5,3)
    house(m,-124,-157,4,111,4,1,0)
    house(m,-107,-140,16,35,8,3)
    house(m,-119,-140,9,8,4,1,0)
    house(m,-80,-140,5,25,3,1,0)
    # Staggered contagious disease pavilions along the south gallery.
    dark = glass("38454b")
    house(m,-9,-212,211,5,4,1,0)
    house(m,-24,-202,31,14,9,4,2,WARD,TILE,dark)
    house(m,-24,-222,10,16,6,3,1)
    for x in (-89,-61,13,42,-76,-47,-1,28):
        side = 1 if x in (-89,-61,13,42) else -1
        y = -212+side*17
        house(m,x,y,12,28,7,3.4,2,WARD,TILE,dark)
        if m.detail:
            for dy in (-7,5):
                m.box(x,y+dy,9,1.4,1.6,2.6,RED)
    for x,y,w,d in [(-111,-188,13,13),(-107,-227,23,30),(-91,-236,10,13),
                    (73,-192,30,16),(105,-194,15,20),(56,-235,30,17),(96,-236,30,17)]:
        house(m,x,y,w,d,8,3.6,2,WARD,TILE,dark)
    for x in (56,96):
        house(m,x,-221,6,12,4,1,0)
    house(m,94,-204,4,18,4,1,0)
    house(m,-111,-202,4,16,4,1,0)
    house(m,-106,-205,6,8,4,1,0)


def build(m):
    station(m)
    service(m)
    hospital(m)
