"""Sittenham Building. Local X runs downtown, Y runs into the lot."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="123 Fifth Avenue", group="building",
             at=[-73.9909046, 40.73917094], angle=-118.823605,
             view=[0, -14.8, 9.1, 20.62, 64, 113],
             replace=[[0, 0, 1, 1]])

stone = ashlar("e3d3b1")
trim = "f4e5c6"
reveal = "b6a589"
iron = metal("282633")
edge = metal("4a4953")
gold = metal("edb54b")
front = -15.28
back = 11.54


def shell(m):
    brickwork = brick("987262")
    roof = "827e78"
    m.prism([(-3.356, front), (3.356, front), (3.356, back), (-3.356, back)],
            0, 17.4, brickwork, cap=roof)
    m.prism([(-3.356, back), (3.356, back), (3.3556, 15.2797), (-3.3563, 15.2797)],
            0, 2.4, brickwork, cap="706b66")
    # North stair enclosure and coping. Leave the middle of the roof open.
    m.box(-2, -4.92, 17.4, 2.712, 3.56, 1.48, brickwork, bottom=False)
    m.box(-1.97, -4.92, 18.88, 2.772, 3.68, .12, "b9b4a7")
    for x in (-3.266, 3.266):
        m.box(x, -1.87, 17.4, .18, 26.82, .22, "b49e86", bottom=False)
    m.box(0, back-.09, 17.4, 6.34, .18, .2, "b49e86", bottom=False)
    for z in (4.22, 7.65, 10.87, 14.06):
        for x in (-2.06, 0, 2.06):
            m.box(x, back+.04, z, 1.38, .1, 2.26, iron)
            m.box(x, back+.1, z+.1, 1.19, .04, 2.06,
                  room_window("536473", x, back, z))
            if m.detail:
                m.box(x, back+.14, z+1.15, 1.22, .06, .09, edge)
                m.box(x, back+.1, z-.08, 1.58, .32, .12, reveal)


def build(m):
    shell(m)

    def slab(x, z, w, h, paint, out, depth=.08):
        m.box(x, front-out+depth/2, z, w, depth, h, paint)

    def ribbon(points, width, paint, out):
        # Facade-plane strips with a common radial joint at each sample.
        rings = []
        for x, z, nx, nz in points:
            rings.append([(x+s*nx, front-out, z+s*nz) for s in (-width/2, width/2)])
        for (a,b),(c,d) in zip(rings, rings[1:]):
            m.quad(a,b,d,c,paint)

    def roundel(x, z, r, width, paint, out, n=12):
        ring = []
        for i in range(n+1):
            t = 2*pi*i/n
            ring.append((x+r*cos(t), z+r*sin(t), cos(t), sin(t)))
        ribbon(ring, width, paint, out)

    # Three loft openings with broad fixed centers, operable sides and five lights.
    for side in (-1, 1):
        slab(side*3.085, 7.28, .54, 10.55, stone, .18, .19)
        if m.detail:
            slab(side*2.844, 7.48, .06, 9.33, trim, .22)
    slab(0, 7.3, 5.64, 9.57, iron, .035, .05)
    for i, sill in enumerate((7.56, 10.71, 13.86)):
        for j, (x,w) in enumerate(((-2.18,1.14),(0,2.92),(2.18,1.14))):
            pane = room_window(("576777","586d79","627685")[i], x, front, sill+.9)
            slab(x, sill, w, 1.78, pane, .075, .05)
            if i == 2 and j != 1:
                slab(x, sill+.87, w, .075, iron, .14)
            for u in ((-1.02, 0, 1.02) if j == 1 else (x,)):
                slab(u, sill+1.94, .91 if j == 1 else w, .39, pane, .075, .05)
        for x in (-1.53, 1.53):
            slab(x, sill-.04, .17, 2.45, edge, .145, .13)
        slab(0, sill+1.81, 5.62, .09, edge, .13)
        if i < 2:
            slab(0, sill+2.45, 5.62, .58, stone, .16, .18)
            if m.detail:
                slab(0, sill+2.51, 5.34, .45, reveal, .18)
                slab(0, sill+2.55, 5.25, .37, stone, .205)
        slab(0, sill-.13, 5.63, .12, trim, .24, .25)

    # Raised parapet with a shallow peak, stone disk and window AC.
    slab(0, 16.3, 5.62, 1.53, stone, .18, .2)
    slab(0, 17.4, 6.71, .43, stone, .18, .46)
    slab(0, 17.83, 3.48, .20, stone, .18, .46)
    for side in (-1, 1):
        a,b,c = (0,front-.18,18.03),(side*1.74,front-.18,18.03),(0,front-.18,18.36)
        if side == 1:
            m.tri(a,b,c,stone)
        else:
            m.tri(b,a,c,stone)
        slope = [b, c, (0,front+.28,18.36), (side*1.74,front+.28,18.03)]
        m.quad(*slope[::-side],trim)
    m.tri((-1.74,front+.28,18.03),(0,front+.28,18.36),(1.74,front+.28,18.03),stone)
    roundel(0, 17.38, .31, .085, reveal, .205)
    roundel(0, 17.38, .26, .055, trim, .22)
    slab(0, 15.87, .68, .45, "c7c2af", .44, .43)
    slab(0, 15.91, .55, .34, edge, .46)
    if m.detail:
        for i in range(4):
            slab(0, 15.95+i*.08, .55, .025, "928e84", .48)

    # Shop display, separate north stair door and recessed south retail door.
    slab(0, 0, 6.7, 7.39, iron, .04, .06)
    for x,w,z,h in ((-2.37,.9,.39,1.96),(-2.37,.9,2.46,.59),
                    (-.03,3.31,.24,2.58),(2.32,1.14,.12,2.7)):
        slab(x,z,w,h,room_window("485763", x, front, 1.5),.09)
    slab(.59, 2.87, 4.76, .85, edge, .21, .22)
    slab(.59, 2.96, 4.59, .65, "f5e6ca", .235)
    if m.detail:
        for x in (-1.76, 1.69, 2.33, 2.94):
            slab(x, 0, .075, 2.87, "ab9a80", .18, .15)
        for x in (2.23, 2.43, -2.05):
            slab(x, .94, .04, .5, gold, .205)
        slab(0,.14,3.38,.1,"c6bca9",.16)
    for x,w in ((-2.28,1.18),(0,3.03),(2.28,1.18)):
        slab(x,3.85,w,1.92,room_window("50616d", x, front, 4.81),.1)
    slab(0,5.8,5.86,.09,edge,.17)
    for x in (-1.66,-.55,.55,1.66):
        slab(x,5.89,.09,.74 if abs(x)<1 else .55,edge,.14,.13)

    # Cast iron arch. Abstract gilt rings and facets stand in for figurative work.
    for s in (-1,1):
        x = s*3.14
        slab(x,0,.415,7.34,iron,.31,.31)
        for z,h in ((0,.42),(1.46,.14),(5.44,.19),(6.6,.18)):
            slab(x,z,.43,h,edge,.39,.4)
        if m.detail:
            for u in (-.13,0,.13):
                slab(x+u,1.64,.043,3.78,edge,.345)
            for k in range(10):
                slab(x,1.85+.36*k,.095,.095,"686261",.36)
        for u,z,r in ((2.57,6.31,.235),(2.13,6.47,.12),(2.83,5.98,.08)):
            roundel(s*u,z,r,.058,gold,.29)
            if m.detail:
                roundel(s*u,z,r*.46,.039,gold,.3)
        if m.detail:
            for k in range(6):
                t = k*pi/3
                roundel(s*(2.57+.19*cos(t)),6.31+.19*sin(t),.062,.032,gold,.315,8)
    slab(0,6.69,6.61,.74,iron,.24,.25)
    for z,w,d in ((6.69,6.64,.32),(7.31,6.69,.37),(7.43,6.71,.47)):
        slab(0,z,w,.09,edge,d,d+.01)
    arc = []
    for i in range(33):
        t = pi*i/32
        arc.append((2.956*cos(t),5.52+1.12*sin(t),cos(t),sin(t)))
    ribbon(arc,.12,iron,.26)
    ribbon(arc,.062,"948883",.28)
    if m.detail:
        for s in (-1,1):
            for i in range(3):
                slab(s*(1.38+i*.69),6.9,.61,.26,edge,.27)
                slab(s*(1.38+i*.69),6.94,.54,.18,iron,.3)
    for i in range(-3,4):
        x = i*.278
        z = 7.04+.08*(abs(i)%2)
        h = .38-.073*abs(i)
        m.quad((x-.2,front-.39,z),(x,front-.42,z-h),
               (x+.2,front-.39,z),(x,front-.42,z+h),gold)
    roundel(0,7.04,.34,.065,gold,.45)
