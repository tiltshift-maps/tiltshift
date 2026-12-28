"""Dixon's mill on the southwest corner of Plymouth and Bridge."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="220 Plymouth Street", at=[-73.98489346, 40.70358448],
             angle=-2.69, group="building", replace=[[0, 0, 3, 3]],
             view=[1, 2, 10, 20.2, 50, -134], detail=52)

X, Y = 12.605, 7.665
RED = brick("a75943")
IRON = metal("29282b")
STONE = "948778"
SILLS = (1.52, 5.68, 9.34, 13, 16.66)


def opening(m, wall, s, floor, width, paint, pale=False, blind=False):
    z = SILLS[floor]
    spring = z + (2.13 if not floor else 2.24)
    rise = .65 if not floor and width < 2 else .42 if not floor else .23
    r = width/2
    rim = "d9cbb3" if pale else ("833e30" if floor < 3 else "c07354")
    n = (10 if not floor else 6) if m.detail else 4

    def arc(i, extra, out):
        a = pi*i/n
        return wall.pt(s+(r+extra)*cos(a), spring+(rise+extra)*sin(a), out)

    if not blind:
        wall.panel(s, z, width, spring-z, paint, .08)
        if m.detail:
            wall.box(s, z-.12, width+.23, .23, .12, STONE, .09)
        else:
            wall.panel(s, z-.12, width+.23, .12, STONE, .09)
    for i in range(n):
        if not blind:
            m.tri(wall.pt(s, spring, .08), arc(i, 0, .08), arc(i+1, 0, .08), paint)
        lip = .26 if floor < 4 else .15
        m.quad(arc(i, 0, .10), arc(i, lip, .10), arc(i+1, lip, .10),
               arc(i+1, 0, .10), rim)
        if m.detail:
            cap = "ebb999" if pale else "cb8060" if floor else "bc6c48"
            m.quad(arc(i, lip, .10), arc(i, lip+.065, .14),
                   arc(i+1, lip+.065, .14), arc(i+1, lip, .10), cap)
    if not m.detail or blind:
        return
    for t in (-1, 1):
        wall.panel(s+t*(r-.04), z, .08, spring-z, IRON, .12)
        if floor >= 3:
            wall.box(s+t*(r+.1), spring-.09, .34, .18, .13, rim, .1)
    wall.panel(s, z+1.22, width, .085, IRON, .13)
    wall.panel(s, spring-.06, width, .065, IRON, .13)
    if not floor:
        for i in range(-4, 5):
            wall.panel(s+i*.133, z, .033, 2.12+.59*(1-(i/5)**2), IRON, .15)


def escape(m, w, s, width):
    half = width/2
    for i, sill in enumerate(SILLS[1:]):
        h = sill-.38
        w.box(s, h-.13, width, 1, .13, IRON, .5)
        w.box(s, h+.9, width, .07, .075, IRON, .97)
        for side in (-1, 1):
            t = s+side*(half-.04)
            w.box(t, h, .075, .075, .9, IRON, .97)
            if m.detail:
                w.box(t, h+.9, .07, 1, .07, IRON, .5)
                m.beam(w.pt(t,h-.7), w.pt(t,h-.11,.91), .05, IRON, 4)
        if m.detail:
            for j in range(1, 15):
                w.panel(s-half+j*width/15, h, .045, .91, IRON, .97)
        if i == 3:
            continue
        run = min(width-.48, 2.35)
        sign = (-1)**i
        for d in (.27, .88):
            m.beam(w.pt(s-sign*run/2,h,d), w.pt(s+sign*run/2,h+3.66,d), .083, IRON, 4)
        if m.detail:
            for j in range(1, 15):
                w.box(s+sign*run*(j/15-.5), h+3.66*j/15, .20, .64, .052, IRON, .57)
    for t in (s-.28, s+.28):
        w.box(t, 3.35, .06, .07, 2, IRON, 1.03)
    if m.detail:
        for j in range(6):
            w.box(s, 3.4+j*.32, .57, .06, .05, IRON, 1.03)


def build(m):
    m.box(0, 0, -.35, 2*X, 2*Y, 1.51, ashlar("796d60"), top=False)
    m.box(0, 0, 1.16, 2*X, 2*Y, 18.64, RED, top="dcd9cd", bottom=False)
    north = m.wall((X,Y), (-X,Y))
    east = m.wall((X,-Y), (X,Y))
    rear = m.wall((-X,-Y), (X,-Y))

    for w, count in ((north,10), (east,6), (rear,10)):
        step = w.length/count
        front = w is north
        if w is not rear:
            w.box(w.length/2, 1.08, w.length, .16, .16, "807f76", .06)
            w.panel(.5*step if front else 5.5*step, 5, step, 14.78, brick("decfbb"), .035)
            for z in (3.64, 7.88, 11.54, 19.29, 19.58):
                w.box(w.length/2, z, w.length, .14, .13, "904631", .04)
            if m.detail:
                for i in range(count*6):
                    w.panel((i+.5)*step/6, 19.32, .21, .21, "d48b67", .14)
        for f in range(2 if w is rear else 0, 5):
            for j in range(count):
                s = (j+.5)*step
                middle = j in (count//2-1, count//2)
                if not f and middle:
                    if j == count//2:
                        continue
                    t = w.length/2
                    opening(m,w,t,0,3.85,None,blind=True)
                    width = 2.36 if front else 3.72
                    w.panel(t, 1.05 if front else .06, width, 2.35 if front else 3.5, IRON,.09)
                    if m.detail:
                        for k in range(11):
                            w.panel(t, (1.1 if front else .16)+k*(.2 if front else .3), width-.1,.04,"575054",.13)
                    continue
                blind = front and (middle or (not f and j in (3,6)))
                color = ("475564","617586","394959","556675")[(3*j+f+count)%4]
                pane = room_window(color, *w.pt(s, SILLS[f]+1)) if f else glass("313a42")
                opening(m,w,s,f,1.31,pane,(front and j==0) or (w is east and j==5),blind)
                if front and not f and j in (0,1,2,7,8):
                    w.panel(s,.14,1.28,.64,IRON,.07)
                if m.detail and w is east and f:
                    w.panel(s-.95,SILLS[f]-.38,.14,.36,IRON,.1)

    # Raised pedestrian entrance, secondary shutter and basement access.
    t = 3.5*north.length/10
    north.panel(t, 1.04, 1.36, 2.34, IRON, .12)
    north.panel(t, 1.3, 1.05, 1.95, "523b32", .15)
    north.box(t,.94,1.65,1.1,.13,IRON,.55)
    for j in range(6):
        north.box(t-.95-j*.24,.81-j*.16,.26,1,.11,IRON,.54)
    for d in (.09,1.04):
        m.beam(north.pt(t-.8,1.94,d),north.pt(t-2.26,.95,d),.05,IRON,4)
        for x in (-.8,.8):
            north.box(t+x,0,.07,.07,1.94,IRON,d)
        north.box(t,1.92,1.68,.08,.07,IRON,d)
    north.panel(6.5*north.length/10,.16,1.84,3.3,IRON,.1)
    north.panel(24.22,0,1.32,1.04,IRON,.08)
    escape(m,north,2.43,4.08)
    escape(m,north,16.42,2.32)

    for w in (north,east,rear,m.wall((-X,Y),(-X,-Y))):
        w.box(w.length/2,19.8,w.length,.22,.31,RED,-.11)
        w.box(w.length/2,20.11,w.length,.26,.09,"b8ad99",-.13)
        if w is north or w is east:
            w.box(w.length/2,20.87,w.length,.055,.06,IRON,-.22)
            for j in range(11):
                w.box(.22+(w.length-.44)*j/10,20.2,.06,.06,.68,IRON,-.22)
    m.box(1.23,1.22,19.8,5.06,2.69,2.56,brick("ad8572"))
    m.box(1.23,1.22,22.36,5.27,2.87,.14,"eeeade")
    north.panel(1, 4.45, .24, .22, "ac4833", .1)
    m.box(.06,2.58,19.82,1.02,.07,2.17,IRON)
    for x,y,a,b in ((-10.8,5.23,1.32,2.47),(1.14,-.96,1.35,1.45)):
        m.box(x,y,19.81,a,b,.35,metal("80776c"))
        m.box(x,y,20.16,a-.15,b-.15,.055,glass("45535b"))
        if m.detail:
            m.box(x,y,20.22,.075,b,.06,"ada399")
