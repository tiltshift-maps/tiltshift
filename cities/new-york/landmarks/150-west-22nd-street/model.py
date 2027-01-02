"""Chelsea Castle. The street is at positive local Y."""
from math import cos, sin, pi
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="Chelsea Castle", at=[-73.99538813, 40.74289292],
             group="building", angle=-29.12, replace=[[0, 0, 5, 6]],
             view=[0, 8, 23, 18.95, 46, -168], frame=368)

X, Y = 9.401, 13.207
cream = ashlar("e9d6bb")
trim = "ffedcf"
sage = metal("b5a979")
gold = "e1cb91"
sash = "413633"
side = brick("996952")


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 45.6, side, top="777375")
    f = m.wall((0, Y), (-1, Y))

    def relief(x, z, w, h, tint, depth):
        assert min(w, h, depth) > 0
        f.box(x, z, w, depth, h, tint, depth/2)

    def ribbon(x, z, a, b, rise, thickness, color, offset):
        # A sloping stone or metal strip with vertical ends.
        pts = [(a, 0), (b, rise), (b, rise+thickness), (a, thickness)]
        m.quad(*(f.pt(x+u, z+v, offset) for u, v in pts), color)

    def pointed(x, z, w, h, tint, out=.245):
        a = w/2
        for sign in (-1, 1):
            l, r = sorted((0, sign*a))
            m.tri(f.pt(x+l, z, out), f.pt(x+r, z, out),
                  f.pt(x, z+h, out), tint)
            ribbon(x, z+(h if sign > 0 else 0), l, r, -sign*h, .14, trim, out+.045)

    # Recessed appearance from progressively deeper surrounds.
    relief(0, 0, 18.8, 13.25, cream, .09)
    relief(0, 13.25, 18.8, 32.35, brick("ad7956"), .085)
    relief(0, 5.05, 10.5, 4.02, sage, .14)
    relief(0, 13.25, 10.45, 24.15, sage, .15)
    relief(0, 36.93, 18.8, .93, cream, .19)
    relief(0, 37.86, 10.38, 7.55, gold, .16)
    for z, h, d in [(9.24, .25, .42), (12.54, .71, .38),
                     (37.86, .36, .66), (45.25, .35, .58)]:
        relief(0, z, 18.8, h, cream, d)
        if m.detail:
            relief(0, z+h-.09, 18.8, .09, trim, d+.12)
    for s in (-1, 1):
        x = s*7.27
        relief(x, 0, 2.38, 3.68, "ad9378", .17)
        f.panel(x, .05, 1.98, 3.63, glass("384345"), .225)
        pointed(x, 3.68, 2.18, .95, glass("504643"))
        for dx in (-1, 0, 1):
            f.panel(x+dx, .04, .105, 3.64, metal("c48542"), .285)
        for dx in (-1.12, 1.12):
            relief(x+dx, 9.5, .16, 27.42, trim, .33)
            relief(x+dx, 38.22, .17, 6.25, trim, .34)
        relief(x, 45.6, 4.25, 1.02, sage, .4)
        m.box(-x, Y-.19, 45.6, 4.25, .38, 1.02, brick("ad7956"))
        relief(x, 46.62, 4.25, .16, gold, .47)
        for i in range(-2, 3):
            pointed(x+i*.8, 45.605, .76, .53, "836749", .445)
        for u in (3.01, 5.14):
            relief(s*u, 13.26, .36 if u < 4 else .2, 23.65, gold, .35)
    for x, w in [(-4.14, 2.04), (0, 5.83), (4.14, 2.04)]:
        f.panel(x, .24, w, 4.24, glass("527079"), .21)
        if m.detail:
            f.panel(x, 3.12, w, .105, "d9d5c4", .26)
            f.panel(x, .24, .08, 4.24, "cccac3", .28)
    relief(0, 4.55, 10.4, .4, "bab9b0", .29)

    for i, z in enumerate([5.55, 9.78]+[13.51+3.49*j for j in range(7)]+[38.47, 41.92]):
        crown = i >= 9
        for j, x in enumerate([-7.27, -4.07, -1.86, 0, 1.86, 4.07, 7.27]):
            wing = j in (0, 6)
            if crown and not wing:
                x = (j-3)*2
            w = 1.73 if wing else (1.8 if abs(x)>4 else 1.54)
            h = 3.15 if not i else (2.68 if i == 10 else 2.36)
            color = room_window(("527080", "627884", "476171")[(i+j*2)%3], *f.pt(x, z))
            f.panel(x, z, w, h, color, .24)
            if m.detail:
                f.panel(x, z-.095, w+.18, h+.19, sash, .205)
                f.panel(x, z+h*.49, w, .09, sash, .28)
                if j in (1, 5) and not crown:
                    f.panel(x, z, .09, h, sash, .31)
                if wing:
                    relief(x, z-.21, 2.05, .13, cream, .43)
                if wing and 3 <= i <= 8:
                    for k in range(10):
                        def oval(t, r):
                            a = t*pi/5
                            return f.pt(x+r*cos(a), z-.63+.77*r*sin(a), .27)
                        m.quad(oval(k,.41), oval(k+1,.41), oval(k+1,.31), oval(k,.31), trim)
            if i == 10:
                pointed(x, z+h, w, .42, color)
        if 3 <= i <= 8:
            relief(0, z-.96, 10.1, .64, metal("928762"), .18)
            if m.detail:
                for k in range(13):
                    x = (k-6)*.766
                    ribbon(x, z-.93, -.38, .38, .49, .085, gold, .235)
                    ribbon(x, z-.44, -.38, .38, -.49, .085, gold, .27)
                for h in (.33, 1.02):
                    relief(0, z-h, 10.18, .085, gold, .305)
    if m.detail:
        for k in range(-13, 14):
            relief(k*.67, 37.49, .27, .37, cream, .56)
        for k in range(-5, 6):
            x = k*1.65
            for s in (-1, 1):
                ribbon(x, 12.87, -.47, 0, .25*s, .07, trim, .44)
                ribbon(x, 12.87+.25*s, 0, .47, -.25*s, .07, trim, .44)
        for k in range(-18, 19):
            relief(k*.27, 40.99, .095, .7, sage, .255)
    secondary(m)
    roof(m)


def secondary(m):
    for a, b, centers, start in [
        ((0, -Y), (1, -Y), [-7.6, -5.3, -3, -.7, 1.6, 3.9, 6.2], 1),
        ((-X, 0), (-X, -1), [-11, -8.4, -5.8, -3.2, .5, 3.1, 5.7, 8.3, 10.9], 3),
        ((X, 0), (X, 1), [-1.3, 9.7, 11.8], 8)]:
        wall = m.wall(a, b)
        for i in range(start, 12):
            z = 13.76+(i-3)*3.49
            for x in centers:
                if a[0] > 0 and x < 0 and i < 11:
                    continue
                wall.panel(x, z, 1.42, 2.09, room_window("425866", *wall.pt(x, z)), .075)
                if m.detail:
                    wall.panel(x, z-.08, 1.61, 2.27, "65483a", .035)
                    wall.panel(x, z+1, 1.42, .085, sash, .12)
                    wall.panel(x, z-.15, 1.68, .12, "c39c77", .14)


def roof(m):
    for x in (-9.29, 9.29):
        if x < 0:
            m.box(x, 0, 45.6, .22, 26.4, .49, "aa8976")
        else:
            for a, b in [(-13.2,-10.75), (-1.75,0), (8.6,13.2)]:
                m.box(x, (a+b)/2, 45.6, .22, b-a, .49, "aa8976")
    m.box(0, -13.08, 45.6, 18.36, .24, .49, "aa8976")
    for x, y, w, d, h in [(7.68,-6.25,3.43,9,4), (8.23,4.30,2.34,8.6,3.8),
                           (.12,1.87,6.02,5.37,3.2)]:
        m.box(x, y, 45.6, w, d, h, side, top="8a8985")
        if m.detail:
            for dx in (-1, 1):
                m.box(x+dx*(w/2-.12), y, 45.6+h, .14, d, .15, "bcb5a8")
    m.box(-.61, -6.4, 45.6, 8.4, 5.18, .58, "c9bfa9", top=glass("b9d2d5"))
    for i in range(-5, 6):
        m.box(-.61+i*.81, -6.4, 46.18, .095, 5.17, .11, "faf1d9")
    for i in range(4):
        x = -3.7+i*1.86
        m.box(x, -2.78, 45.6, 1.23, 1.24, 1.02, "b6b4aa")
        if m.detail:
            m.column(x, -2.78, 46.62, .48, .09, metal("43454a"), 10)
    m.box(-.23, 9.24, 45.6, 12.4, 6.8, .16, "998171")
    for y, r, z in [(3.45, 1.68, 47.85), (-6.62, 1.98, 47.1)]:
        x = -6.99
        n = 16 if m.detail else 10
        for dx in (-1, 1):
            for dy in (-1, 1):
                m.box(x+dx, y+dy, 45.6, .24, .24, z-45.6, metal("46403b"))
        m.box(x, y, z, 2.6, 2.6, .29, "56493e")
        z += .29
        m.column(x, y, z, r, 3.45, "a47851", n, cap=False)
        for k in range(n):
            def rim(j):
                return (x+r*cos(2*pi*j/n), y+r*sin(2*pi*j/n), z)
            m.tri((x,y,z), rim(k+1), rim(k), "594539")
        if m.detail:
            for h in (.16, 1.13, 2.2, 3.25):
                m.column(x, y, z+h, r+.04, .09, metal("493f3a"), n, cap=False)
        m.column(x, y, z+3.45, r, .84, "c3a17a", n, upper=.08)
