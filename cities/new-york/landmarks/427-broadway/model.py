"""427–429 Broadway at Howard. Local X points out toward Broadway."""
from math import pi, sin, cos
from art import glass, metal, room_window

PLACE = dict(name="427 Broadway", group="building", at=[-74.00178746, 40.71997128],
             angle=-32.9258, replace=[[0, 0, 3, 3]], frame=420, view=[7, 2, 11, 19.55, 41, -100],
             detail=48)

# Retain the slight skew in the projected NYC quadrilateral.
A, B, C, D = (15.369, -8.144), (15.365, 8.145), (-15.369, 8.145), (-15.365, -8.144)
ivory, edge, shade = "e6dfcf", "fff5e1", "b4a692"
sash, iron = metal("475858"), metal("a5b1a8")
levels = (5.55, 10.23, 14.52, 18.47, 22.15)


def arcade(m, w, bays):
    pitch = (w.length-.8)/bays
    r = pitch/2-.26
    for floor, (lo, hi) in enumerate(zip(levels, levels[1:])):
        sill = lo+.32
        spring = hi-.51-r
        for i in range(bays):
            s = .4+(i+.5)*pitch
            paint = room_window(("495664", "536470", "5c6770")[(i+floor)%3], *w.pt(s, sill))
            w.arch(s, sill, 2*r, spring-sill+r, paint, .047, 8 if m.detail else 5)
            if not m.detail:
                continue
            # Recessed arch soffit, raised archivolt and small projecting key.
            def arc(j, radius, out):
                a = pi*j/8
                return w.pt(s+radius*cos(a), spring+radius*sin(a), out)
            for j in range(8):
                for rad, d, rad2, d2, color in (
                        (r, .04, r, .24, shade), (r, .24, r+.13, .27, edge),
                        (r+.13, .27, r+.19, .07, ivory)):
                    m.quad(arc(j, rad, d), arc(j, rad2, d2),
                           arc(j+1, rad2, d2), arc(j+1, rad, d), color)
            w.box(s, spring+r-.045, .18, .32, .27, ivory, .15)
            w.panel(s, sill, .063, spring+r-sill, sash, .086)
            w.panel(s, sill+(spring-sill)*.75, r*2, .075, sash, .109)
            for sign in (-1, 1):
                w.box(s+sign*(r+.03), sill, .08, .2, spring-sill, shade, .09)
        for i in range(bays+1):
            s = .4+i*pitch
            if i in (0, bays):
                w.box(s+(.17 if i else -.17), lo+.23, .44, .32, hi-lo-.46, ivory, .145)
            else:
                if m.detail:
                    m.column(*w.xy(s,.17), sill, .166, spring-sill, edge, 8, .139)
                    w.box(s, sill-.04, .405, .43, .205, ivory, .19)
                    w.box(s, spring-.19, .42, .47, .21, edge, .195)
                    w.box(s, spring-.29, .34, .39, .1, shade, .17)
                    w.box(s, hi-.63, .21, .23, .21, edge, .105)
                else:
                    w.panel(s, sill, .29, spring-sill, edge, .09)
        w.box(w.length/2, lo-.1, w.length, .46, .26, shade, .21)
        w.box(w.length/2, lo+.16, w.length, .56, .12, edge, .26)
        if m.detail:
            w.box(w.length/2, lo-.24, w.length, .39, .14, ivory, .18)


def shop(m, w, count):
    p = (w.length-.8)/count
    for i in range(count):
        s = .4+(i+.5)*p
        door = i in ((0, 4) if count == 6 else (0, count-1))
        raised = count > 6 and i >= 5
        z = 1.12 if raised else (.14 if door else .66)
        paint = room_window("384b50", *w.pt(s, z))
        if raised or i == 0 and count == 6:
            w.arch(s, z, p-.48, 5.02-z, paint, .055, 6)
        else:
            w.panel(s, z, p-.44, 4.82-z, paint, .055)
        w.box(s, .06, p-.4, .18, z-.06, ivory if raised else sash, .08)
        w.panel(s, 3.22, p-.45, .125, iron, .126)
        if door or m.detail:
            w.panel(s, z, .085, 4.68-z, sash, .104)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*(p/2-.235), z, .075, .16, 4.13-z, sash, .075)
                if door:
                    w.box(s+side*.13, z+.82, .043, .12, .5, "cfb48b", .16)
    for i in range(count+1):
        s = .4+i*p
        if i in (0, count):
            s += .13 if i else -.13
            w.box(s, .66, .52, .48, 4.37, ivory, .21)
            if m.detail:
                for j in range(9):
                    w.box(s, .77+j*.46, .43, .125, .33, edge, .46)
        else:
            m.column(*w.xy(s,.19), .66, .235, 4.37, ivory, 10 if m.detail else 6, .196)
        w.box(s, 0, .62, .65, .66, shade, .26)
        w.box(s, 5.03, .6, .59, .21, edge, .25)
        if m.detail:
            w.box(s, .56, .69, .73, .15, edge, .295)
            w.box(s, 4.76, .53, .55, .27, shade, .245)
    if count == 6:
        w.box(w.length/2+1.16, 4.72, w.length-2.9, .81, .52, "eee5cf", .39)
    else:
        for j in range(5):
            w.box(w.length-1.68, 0, 2.5, .31, .21*(5-j), "817b75", .58+.31*j)


def crown(m, w, front):
    mid = w.length/2
    for z, depth, h, tint in ((21.97,.36,.17,edge), (22.14,.28,.69,ivory),
                              (22.83,.81,.22,shade), (23.05,.89,.19,edge)):
        w.box(mid, z, w.length, depth+.03, h, tint, (depth-.03)/2)
    if m.detail:
        n = 24 if front else 48
        for i in range(n):
            major = i%4 == 0
            w.box((i+.5)*w.length/n, 22.83-(.59 if major else .26),
                  .29 if major else .19, .48, .59 if major else .26, edge, .49)
    if front:
        left, peak, right = (mid-5.35,23.24), (mid,25.19), (mid+5.35,23.24)
        for d in (.48,-.14):
            m.tri(w.pt(*left,d), w.pt(*right,d), w.pt(*peak,d), ivory)
        for a,b in ((left,peak),(peak,right)):
            m.quad(w.pt(*a,.48),w.pt(*b,.48),w.pt(*b,-.14),w.pt(*a,-.14),shade)
            m.beam(w.pt(*a,.48),w.pt(*b,.48),.18,edge,6)
            if m.detail:
                for j in range(1,8):
                    w.box(a[0]+(b[0]-a[0])*j/8, a[1]+(b[1]-a[1])*j/8-.27,
                          .16,.19,.22,shade,.53)


def escape(m, w):
    s = w.length-5.38
    for i,z in enumerate(levels[:-1]):
        w.box(s, z+.12, 4.74, 1.38, .12, iron, .67)
        for h in (.68, 1.22):
            w.box(s, z+h, 4.74, .064, .065, iron, 1.32)
            for side in (-2.32,2.32):
                w.box(s+side, z+h, .07, 1.32, .07, iron, .66)
        n = 16 if m.detail else 4
        for j in range(n+1):
            w.box(s-2.32+4.64*j/n, z+.24, .052, .06, 1, iron, 1.32)
        end = levels[i+1]+.2 if i<3 else 23.54
        for d in (.58,1.12):
            m.beam(w.pt(s-1.8,z+.22,d), w.pt(s+1.8,end,d), .075, iron, 4)
        if m.detail:
            for j in range(1,16):
                w.box(s-1.8+3.6*j/16, z+.22+(end-z-.22)*j/16, .24,.6,.06,iron,.85)
    w.box(s+1.8,23.21,.73,.6,.21,iron,.24)
    w.box(s+1.8,23.42,.85,1.52,.12,iron,.54)


def build(m):
    m.prism([A,B,C,D], 0, 23.235, "c9bcaa", cap="ddd9cc")
    for w, n in ((m.wall(A,B),6), (m.wall(B,C),12)):
        shop(m,w,n)
        arcade(m,w,n)
        crown(m,w,n==6)
    escape(m,m.wall(B,C))
    # Low, inset Howard-side terrace and two connected roof volumes.
    m.box(-2,-2.52,23.235,17,9.46,3.16,"807970",top="aba093")
    m.box(-12,-1.85,23.235,3.3,10,2.66,"87857d")
    for x, y, length, width in ((-2,2.14,17,.14),(-2,-7.18,17,.14),
                                (-10.43,-2.52,.14,9.1),(6.43,-2.52,.14,9.1)):
        m.box(x,y,26.395,length,width,.29,"605f58")
    m.box(-1.72,-2.52,26.395,.14,9.1,.24,"786e62")
    for i in range(8):
        x = 9.5-i*2.12
        m.wall((-x+.85,2.21),(-x-.85,2.21)).panel(.85,23.66,1.7,2.18,
                                                   room_window("43555a",-x,2.21,23.66))
    for x,y in [(9,-6),(9,-3.75),(9,-1.5),(-12,1),(-12,-2),(-12,-5),(-6,1),(3,1)]:
        z = 23.235 if x>7 else (25.895 if x<-10 else 26.395)
        m.box(x,y,z,1.56,1.78,.78,"9c9b90",top="dbdbcf")
        m.column(x,y,z+.78,.51,.08,metal("545e5f"),10 if m.detail else 5)
    m.box(1,-3.8,26.395,3.7,.8,.32,"76746b",top=glass("53616c"))
