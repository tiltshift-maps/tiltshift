"""Judson Memorial Church, Washington Square South at Thompson."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, rectangle, room_window

PLACE = dict(name="Judson Memorial Church", at=[-73.99845147, 40.73023073],
             angle=-32.84, group="building", view=[0, 3, 18, 19.33, 53, -109],
             detail=52, replace=[[0, 0, 3, 3]])

buff = brick("c18d65")
clay = brick("ad7855")
stone = ashlar("c9aa89")
cream = "efd8ad"
shade = "79523e"
slate = metal("685e57")
tile = "ba5340"
copper = metal("527b72")


def build(m):
    fine = m.detail
    front = m.wall((14.74, 14.55), (-4.94, 14.55))
    side = m.wall((14.74, -16.26), (14.74, 14.55))
    back = m.wall((-4.94, -16.26), (14.74, -16.26))
    west = m.wall((-4.94, 14.55), (-4.94, .62))

    def arc(w, s, h, r, width, paint, offset, n=12):
        def pt(i, radius):
            return w.pt(s+radius*cos(i*pi/n), h+radius*sin(i*pi/n), offset)
        for i in range(n):
            m.quad(pt(i, r), pt(i, r+width), pt(i+1, r+width), pt(i+1, r), paint)

    def medallion(s, h, radius, paint, out, count=16):
        for i in range(count):
            def point(j):
                a = 2*pi*j/count
                return front.pt(s+radius*cos(a), h+radius*sin(a), out)
            m.tri(front.pt(s, h, out), point(i), point(i+1), paint)

    def cross(x, y, z, width):
        m.box(x, y, z, width, width, 2.76, copper)
        m.box(x, y, z+1.72, 1.53, width+.02, width, copper)
        m.column(x, y, z-.12, .5, .55, copper, 4, .2, phase=pi/4)

    def base(w, count):
        length = w.length
        w.box(length/2, 4.55, length+.38, .42, .32, stone)
        if fine:
            for j in range(11):
                w.panel(length/2, .4+j*.37, length, .08, shade, .04)
            w.box(length/2, .05, length+.24, .28, .43, stone)
            w.box(length/2, 4.42, length+.22, .29, .13, shade)
        for j in range(count):
            s = length*(j+.5)/count
            door = w is side and j == count-2
            z = .12 if door else 1.08
            w.panel(s, z, 1.8, 4.02-z, "463934", .09)
            w.panel(s, z+.16, 1.44, 3.62-z, room_window("38444a", *w.pt(s, z)), .14)
            if fine:
                w.panel(s, z, .1, 3.78-z, shade, .19)
                w.panel(s, 3, 1.6, .14, shade, .2)
                w.box(s, 3.98, 1.98, .29, .17, stone, .07)

    # Main hall. The far end of each street arcade is walled in.
    m.box(4.9, -.855, 0, 19.68, 30.81, 4.8, ashlar("ae8b70"), top=False)
    m.box(4.9, -.855, 4.8, 19.68, 30.81, 11.32, buff, top=False)
    for w, count in [(front, 5), (side, 8), (west, 4)]:
        if w is not west:
            base(w, count)
        else:
            w = m.wall((-4.94, 13.8), (-4.94, .62))
        span = (w.length-1.15)/count
        for j in range(count):
            s = .575+(j+.5)*span
            blind = j in (0, count-1)
            paint = clay if blind else room_window("405666", *w.pt(s, 7.38))
            w.arch(s, 7.38, 2.5, 6.73, shade, .06, 9 if fine else 5)
            w.arch(s, 7.48, 2.12, 6.44, paint, .12, 9 if fine else 5)
            w.panel(s, 5.55, 2.13, 1.12, "eadcc7", .09)
            if fine:
                for r, width, color in [(1.09, .12, stone), (1.29, .18, "d1a379"),
                                        (1.47, .08, shade), (1.56, .12, stone)]:
                    arc(w, s, 12.86, r, width, color, .17)
                for sign in (-1, 1):
                    w.box(s+sign*1.38, 5.08, .26, .24, 7.75, buff, .07)
                    w.box(s+sign*1.38, 12.55, .46, .36, .32, stone, .1)
                    w.panel(s+sign*1.12, 5.5, .1, 1.23, shade, .15)
                w.box(s, 7.12, 2.64, .33, .2, stone, .08)
                w.panel(s, 6.73, 2.31, .12, shade, .15)
                if not blind:
                    for k in range(4):
                        w.panel(s, 8.62+1.32*k, 2.1, .065, "272f32", .19)
                    w.panel(s, 7.49, .07, 5.13, "343d41", .19)

    # The ridge meets a transverse hip over the back of the meeting room.
    a, b, c = -5.22, 4.9, 15.02
    south, north = -16.5, 14.85
    e, h = 16.12, 20.95
    m.quad((b,south,h), (c,south,e), (c,north,e), (b,north,h), tile)
    m.quad((a,.35,e), (b,-8,h), (b,north,h), (a,north,e), "a64736")
    m.tri((a,south,e), (b,south,h), (b,-8,h), tile)
    m.tri((a,south,e), (b,-8,h), (a,-8,h), "9c4134")
    m.tri((a,-8,h), (b,-8,h), (a,.35,e), tile)
    m.tri((a,south,e), (a,.35,e), (a,-8,h), clay)
    for w in (front, back):
        m.tri(w.pt(0,e), w.pt(19.68,e), w.pt(9.84,h), buff)
        for end in (-.28, 19.96):
            m.beam(w.pt(end,e,.28), w.pt(9.84,h,.28), .24, stone, 5)
    for z, extra, depth, color in [(14.93,.12,.46,stone), (15.39,.32,.36,shade),
                                    (15.75,.74,.37,stone)]:
        m.box(4.9,-.855,z,19.68+extra,30.81+extra,depth,color)
    if fine:
        for w in (front, side):
            for j in range(round(w.length/.6)):
                w.box(.3+j*.6,15.42,.23,.5,.32,cream,.12)
        for x, height in ((b,h), (b+5,18.56), (b-5,18.56)):
            m.box(x, 3.82 if x<b else -.83, height-.04, .15,
                  21.9 if x<b else 31.23, .13, "d57052")
    for s in (5.94, 9.84, 13.74):
        r = 1.49 if s == 9.84 else .95
        z = 18.28 if s == 9.84 else 17.58
        medallion(s,z,r,shade,.08)
        medallion(s,z,r-.12,stone,.13)
        medallion(s,z,.71,"fff2d9",.18)
        if fine and s == 9.84:
            for j in range(12):
                t = pi*j/6
                medallion(s+1.07*cos(t),z+1.07*sin(t),.195,"fff2d9",.2,8)
    cross(b,13.3,h,.23)

    # Vestibule with a barrel hood and paired detached columns.
    entry = m.wall((-4.94,13.83),(-9.96,13.83))
    m.box(-7.45,9.675,0,5.02,8.31,9.78,stone)
    m.box(-7.45,14.19,0,5.02,.72,.3,stone)
    m.box(-7.45,9.675,9.78,5.1,8.55,.25,shade)
    for y in (5.48,13.87):
        m.tri((-9.96,y,10.03),(-4.94,y,10.03),(-7.45,y,11.2),clay)
    for x1,x2,z1,z2 in [(-9.96,-7.45,10.03,11.2),(-7.45,-4.94,11.2,10.03)]:
        m.quad((x1,5.48,z1),(x2,5.48,z2),(x2,13.87,z2),(x1,13.87,z1),tile)
    entry.arch(2.51,.3,3.56,7.51,"473736",.06)
    entry.panel(2.51,.54,2.85,4.58,"55342b",.1)
    for s in (1.83,3.19):
        entry.panel(s,2.62,1.04,2.15,glass("344254"),.16)
    for s in (.68,4.34):
        x,y = entry.xy(s,.54)
        m.column(x,y,.35,.27,5.22,"eadbc2",10)
        for z in (.32,5.38):
            m.box(x,y,z,.82,.82,.57,stone)
    if fine:
        for j in range(9):
            entry.panel(2.51,6.1+j*.4,4.94,.07,shade,.025)
        for s in (1.83,3.19):
            entry.panel(s,1,1.05,1.25,"734537",.18)
    for j in range(4):
        entry.box(2.51,j*.14,4.82-j*.22,2.36-j*.44,.15,stone,.94)
    for j in range(12):
        def hoop(i, d):
            return entry.pt(2.51+2.23*cos(i*pi/12),5.94+2.23*sin(i*pi/12),d)
        m.quad(hoop(j,0),hoop(j,1),hoop(j+1,1),hoop(j+1,0),slate)
    arc(entry,2.51,5.94,1.68,.55,stone,1)
    arc(entry,2.51,5.94,1.86,.14,shade,1.06)

    # Rear service wing wraps the open light court.
    wing = [(-16.62,-10.51),(-4.94,-10.51),(-4.94,.62),(-9.96,.62),
            (-9.96,7.89),(-16.62,7.89)]
    m.prism(wing,0,20.86,clay,slate)
    if fine:
        for wall in m.walls(wing):
            wall.box(wall.length/2,20.85,wall.length,.21,.37,stone,-.11,top=slate)
    for w, n in [(m.wall(wing[0],wing[1]),4),(m.wall(wing[3],wing[4]),2)]:
        for j in range(5):
            w.row(n,1.35+j*3.87,2.26,1.24,lambda i: room_window("485760",
                  *w.pt((i+.5)*w.length/n,1.35+j*3.87)))
    for x,y,w,d,z in [(-13.47,-2,5.4,15.9,21.34),(-8.1,-6.95,4.8,5.96,22.26)]:
        m.box(x,y,20.86,w,d,z-20.86,stone,top="91857c")
        if fine:
            for i in (-1,1):
                m.column(x+i*1.3,y+1,z,.34,.73,slate,8,cap="cac5b6")

    # Three rectangular stages below five tiers of paired lights.
    tx,ty = -13.29,11.22
    ring = rectangle(tx,ty,6.66,6.66)
    m.prism(ring,0,35.1,buff)
    for z in (15,19,23,27,31,35):
        m.box(tx,ty,z-.32,6.94,6.94,.32,stone)
        if fine:
            m.box(tx,ty,z-.48,6.78,6.78,.16,shade)
    for w in m.walls(ring):
        for j in range(3):
            for s in (2.16,4.5):
                w.panel(s,5.29+j*3.35,.59,1.95,room_window("394452",*w.pt(s,5.29+j*3.35)),.07)
        for j in range(5):
            z = 15.25+4*j
            for i,s in enumerate((1.97,3.33,4.69)):
                if i==1 and j<2:
                    continue
                paint = clay if i==1 else room_window("485563",*w.pt(s,z))
                if fine:
                    w.arch(s,z,1.23,2.99,shade,.05,7)
                    arc(w,s,z+2.37,.62,.15,stone,.09,8)
                w.arch(s,z+.09,.89,2.72,paint,.12,6 if fine else 4)
                if fine and i!=1:
                    for dz in (.94,1.84):
                        w.panel(s,z+dz,.88,.065,cream,.18)
                    w.panel(s,z+.09,.06,2.46,cream,.18)
        if w.a == ring[2]:
            base(w, 2)
        # Open belfry. The four corner piers carry an arcade on each face.
        for s in (2.56,4.10):
            m.column(*w.xy(s,-.22),35,.15,3.57,cream,8)
            w.box(s,38.27,.46,.5,.29,stone,-.22)
        for s in (1.79,3.33,4.87):
            arc(w,s,38.5,.62,.16,stone,.08,8)
            for j in range(8):
                def edge(k, high):
                    t = pi*k/8
                    return w.pt(s+.77*cos(t),39.32 if high else 38.5+.77*sin(t))
                m.quad(edge(j,False),edge(j,True),edge(j+1,True),edge(j+1,False),buff)
    for dx in (-2.82,2.82):
        for dy in (-2.82,2.82):
            m.box(tx+dx,ty+dy,35,1.02,1.02,4.32,buff)
    m.box(tx,ty,39.32,6.66,6.66,1.05,buff)
    m.box(tx,ty,40.37,7.02,7.02,.25,shade)
    m.box(tx,ty,40.62,7.39,7.39,.43,stone)
    for w in m.walls(rectangle(tx,ty,7.39,7.39)):
        m.tri(w.pt(0,41.05),w.pt(7.39,41.05),(tx,ty,43.46),tile)
        if fine:
            for j in range(12):
                w.box(.32+j*.61,40.32,.26,.37,.37,cream,-.23)
    cross(tx,ty,43.46,.13)
