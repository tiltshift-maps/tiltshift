"""The Ditson store. Sash and masonry dimensions in the plane of each frontage."""
from math import cos, sin, pi
from art import brick, circle, metal, glass, room_window

S = (18.8661, -16.605)
C = (22.8509, 3.7297)
W = (-4.7302, 18.9558)
# Fit the rear dogleg to tile 3/0_-1 #217. Keep its short 30.3 m
# projection between J and H and return to the surveyed street end W.
P = (-4.6341, 18.0673)
J = (-8.5716, 10.8173)
H = (-10.2591, 7.8173)
K = (-14.4466, .1923)
R = (-32.6119, 4.3415)  # Intersection with the survey's west end wall.
T = (-34.4474, -1.1058)
# The court rim intersects H-K at A. B stays on the original west end wall.
A = (-10.2830, 7.7738)
B = (-32.7602, 3.9014)
PLAN = [S, C, (-4.5372, 18.8493), W, P, J, H, A, K, R, B, T,
        (-22.4396, -4.5966), (-10.8426, -7.9681)]
PLACE = dict(name="Ditson Building", at=[-73.99053768, 40.73773718],
             angle=0, group="building", view=[11, 3, 12, 19.83, 51, -126], frame=380,
             detail=55, replace=[[0, 0, 2, 2]])

red = brick("a84c46")
rose = "b45a50"
wine = "793539"
sand = "e7c08e"
iron = metal("323136")
tar = "49454b"


def disc(m, wall, x, z, r, out, tint):
    pts = [wall.pt(x+r*cos(i*pi/4), z+r*sin(i*pi/4), out) for i in range(8)]
    for i in range(1, 7):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def belt(m, w, side, z, height, inner, outer, color):
    # Both frontages meet on the same corner bisector at every projection.
    a, b = m.wall(S, C), m.wall(C, W)
    scale = 1 + a.cs*b.cs + a.sn*b.sn

    def joint(d):
        return C[0]+d*(a.sn+b.sn)/scale, C[1]-d*(a.cs+b.cs)/scale

    inset = .04 if z == 5.15 else .02 if z in (3.39, 24, 19.35) else 0
    if side:
        ring = [joint(outer), w.xy(w.length-inset, outer),
                w.xy(w.length-inset, inner), joint(inner)]
    else:
        ring = [w.xy(inset, outer), joint(outer), joint(inner), w.xy(inset, inner)]
    low = [(*p, z) for p in ring]
    high = [(*p, z+height) for p in ring]
    m.quad(*low[::-1], color)
    m.quad(*high, color)
    for i in (0, 1, 2) if side else (0, 2, 3):
        j = (i+1) % 4
        m.quad(low[i], low[j], high[j], high[i], color)


def store(m, w, side):
    L = w.length
    belt(m, w, side, 0, 5.45, -.025, .205, iron)
    for z, h, depth in [(3.39, .16, .38), (5.15, .32, .54)]:
        belt(m, w, side, z, h, .14-depth/2, .14+depth/2, "29262a")
        if m.detail:
            w.panel(L/2, z+.04, L, .045, "a59d8c", .16+depth/2)
    n = 7 if side else 5
    step = L/n
    for i in range(n):
        x = (i+.5)*step
        door = i == (6 if side else 0)
        sill = .08 if door else .52
        w.panel(x, sill, step-.36, 3.33-sill, "181b20", .24)
        for sign in [-1, 1]:
            a = x+sign*(.56 if door else step*.228)
            w.panel(a, sill+.09, 1 if door else step*.44, 3.09-sill,
                    glass("455055" if side and i else "61747a"), .27)
            if m.detail and door:
                w.box(x+sign*.15, 1, .055, .09, .8, sand, .32)
        if m.detail:
            w.box(x-step*.46, .03, .21, .18, 3.33, iron, .25)
            w.panel(x, 2.78, step-.32, .095, iron, .3)
            if side and i in (1, 2, 3, 5):
                w.panel(x, .68, 1.72, 2.34, "a49781", .31)
                w.panel(x, .76, 1.57, 2.18, "463c40", .34)
    if not side:
        w.box(5.5, 3.14, 5.65, 1.36, .18, iron, .81)
        w.box(5.5, 2.98, 5.59, .1, .2, "433e40", 1.45)


def frontage(m, w, side):
    L = w.length
    store(m, w, side)
    axes = [i*L/7 for i in range(8)] if side else [0, 7.55, 15.13, L]
    for z, h, d, col in [(10.14, .09, .19, sand), (18.42, .14, .18, wine),
                         (19.11, .24, .39, rose), (19.35, .08, .43, sand),
                         (23, .22, .31, wine), (23.23, .11, .35, sand),
                         (24.37, .13, .2, iron)]:
        belt(m, w, side, z, h, -.06, d, col)
    belt(m, w, side, 24, .37, -.335, .015, red)
    for i, (a, b) in enumerate(zip(axes, axes[1:])):
        span, x = b-a, (a+b)/2
        end = i in (0, len(axes)-2)
        if not end:
            w.panel(x, 5.51, span-.64, 12.61, brick("93413f"), .027)
            if side:
                for k in range(8):
                    def arc(j, h):
                        t = j/4-1
                        return w.pt(x+t*(span-.63)/2, 14.42+.42*(1-t*t)+h, .175)
                    m.quad(arc(k, 0), arc(k+1, 0), arc(k+1, .13), arc(k, .13), rose)
            else:
                w.box(x, 14.35, span-.48, .19, .18, sand, .085)
        if end:
            apex = 25.08 if side or i else 25.52
            for off, col in [(.21, wine), (-.16, red)]:
                m.tri(w.pt(a+.2, 23.36, off), w.pt(b-.2, 23.36, off),
                      w.pt(x, apex, off), col)
            for u in [a+.2, b-.2]:
                m.quad(w.pt(u, 23.36, .21), w.pt(u, 23.36, -.16),
                       w.pt(x, apex, -.16), w.pt(x, apex, .21), rose)
                m.beam(w.pt(u, 23.36, .23), w.pt(x, apex, .23), .095, rose, 4)
            m.column(*w.xy(x), apex-.07, .145, .24, iron, 6)
            if m.detail:
                for j in range(-3, 4):
                    w.panel(x+j*.19, 23.79, .11, .14, "512e30", .23)
        if m.detail:
            count = round(span/.64)
            for k in range(count):
                s = a+(k+.5)*span/count
                w.box(s, 18.64, .29, .31, .47, red, .11)
                w.panel(s, 18.58, .22, .1, wine, .15)
                w.panel(s, 22.92, .25, .15, "4c3030", .335)
        for f, (z, h) in enumerate([(5.87, 3.38), (10.88, 3.02),
                                     (15.32, 2.69), (19.63, 2.97)]):
            n = 2 if side else (4 if i<2 else (2 if f==3 else 3))
            pitch = (span-.68)/n
            width = min(1.28, pitch*.71) if f<3 else min(1.39, pitch*.8)
            for j in range(n):
                s = x+(j-(n-1)/2)*pitch
                louver = not side and i==0 and (f==0 or j==(2 if f==3 else 3))
                pane = iron if louver else room_window("434049", *w.pt(s, z))
                if m.detail:
                    w.panel(s, z-.1, width+.22, h+.24, "50282b", .063)
                    w.panel(s, z+h-.09, width+.06, .135, wine, .087)
                    if not f:
                        for sign in (-1, 1):
                            disc(m, w, s+sign*.41, 9.82, .127, .13, sand)
                    if louver:
                        for k in range(12):
                            w.panel(s, z+k*h/12, width, .055, "666061", .139)
                    else:
                        w.panel(s, z+h*.49, width, .096, iron, .14)
                    if f==3:
                        for sign in [-1, 1]:
                            u = s+sign*width/2
                            m.tri(w.pt(u,z+h,.15), w.pt(u,z+h-.19,.15),
                                  w.pt(u-sign*.17,z+h,.15), rose)
                w.panel(s, z, width, h, pane, .105)
                if f==3 and j<n-1 and (i==0 or j%2==0):
                    u = s+pitch/2
                    w.box(u, 20.15, .35, .24, 1.66, sand, .14)
                    if m.detail:
                        for v in (20, 21.78):
                            w.box(u, v, .52, .34, .22, sand, .15)
    for i, axis in enumerate(axes):
        s = max(.48, min(L-.48, axis))
        w.box(s, 18.24, .69, .4, 6.66, red, .145)
        w.box(s, 24.9, .78, .48, .17, iron, .14)
        if m.detail:
            w.box(s, 18.07, .54, .29, .19, wine, .1)
            disc(m, w, s, 24.48, .21, .37, sand)
            disc(m, w, s, 24.48, .12, .395, wine)
            if side and 0<i<7:
                w.box(s, 5.5, .59, .17, 12.72, red, .062)
                disc(m, w, s, 14.63, .29, .185, sand)
                disc(m, w, s, 14.63, .17, .21, wine)


def escape(m, w):
    x = w.length*4.5/7
    for i, z in enumerate([5.57, 10.53, 15, 19.47]):
        w.box(x, z, 3.83, 1.31, .14, iron, .74)
        w.box(x, z+1.1, 3.83, .09, .095, iron, 1.35)
        for j in range(-7, 8, 1 if m.detail else 7):
            w.panel(x+j*.265, z+.1, .055, 1.05, iron, 1.35)
        if i<3:
            sign = (-1)**i
            for out in (.44, 1.09):
                m.beam(w.pt(x-sign*1.41,z+.12,out),
                       w.pt(x+sign*1.41,[10.53,15,19.47][i],out),.09,iron,4)
            if m.detail:
                for k in range(1, 14):
                    w.box(x+sign*(k-7)*.2,z+.12+k*(.35 if not i else .315),
                          .24,.7,.065,iron,.76)


def build(m):
    # A lower court folds round the service core. Split the caps along its rim.
    rim = [A, (-7.32, 3.28), (-9.07, -.28), (-10.38, -.03),
           (-11.94, -2.72), (-18.07, -.66), (-17.69, .4), B]
    m.prism(PLAN, 0, 16.8, red, cap=False)
    m.cap([A, K, R, B]+rim[-2:0:-1], 16.8, "676165")
    upper = [S, C, W, P, J, H]+rim+[T, (-10.8426,-7.9681)]
    m.prism(upper, 16.8, 24, red, tar)
    for ring, h in [([(-9.07,-.28),(-10.38,-.03),(-11.94,-2.72),(-12.07,-3.28),
                      (-8.25,-4.16),(-7.5,-.66)],26.8),
                    ([(-24.63,-.22),(-33.32,2.28),T,(-24.38,-4.034)],27)]:
        m.prism(ring, 24, h, brick("77423e"), "49464c")
    for x,y,r,z,col in [(-14.53,-4.37,1.64,24,"85664d"),(-9.69,-1.97,1.28,26.8,"aaa9a2")]:
        n = 14 if m.detail else 8
        legs = circle(x, y, .59*r, 4)
        for i, foot in enumerate(legs):
            m.column(*foot, z, .11, 1.6, iron, 4, cap=False)
            if m.detail:
                m.beam((*foot, z+.12), (*legs[i-1], z+1.45), .045, iron, 4)
        # Downward-facing underside and a continuous bearing rim under the staves.
        base = z+1.47
        ring = [(*p, base) for p in circle(x, y, r, n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i+1], ring[i], iron)
        m.column(x, y, base, r, .13, iron, n, cap=False)
        m.column(x,y,z+1.6,r,2.96,col,n,cap=False)
        m.sides(circle(x,y,r,n), z+4.56, circle(x,y,r+.09,n), z+4.56, iron)
        m.column(x,y,z+4.56,r+.09,.73,"997357" if z==24 else "c7c4b7",n,.08)
        if m.detail:
            for k in range(4):
                m.column(x,y,z+1.87+k*.79,r+.028,.055,iron,n,cap=False)
    for x,y in [(-5,-5.4), (-4,9), (1,-8)]:
        m.box(x,y,24,2.72,2.25,1.23,"565359",-.284,top="686567")
        if m.detail:
            for j in (-.64, .64):
                m.column(x+.96*j,y-.28*j,25.23,.49,.09,iron,8)
                m.column(x+.96*j,y-.28*j,25.32,.31,.04,"757175",8)
    for x,y in [(4,4),(9,1),(15,-2),(6,-6),(16,-10),(10,6)]:
        m.column(x,y,24,.17,.38,"b7b7ae",6)
    frontage(m,m.wall(S,C),False)
    side = m.wall(C,W)
    frontage(m,side,True)
    escape(m,side)
