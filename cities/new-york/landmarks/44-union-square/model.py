"""Tammany Hall. X follows East 17th toward Irving Place."""
from math import cos, sin, pi, exp
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Tammany Hall (44 Union Square East)",
             at=[-73.9887316376, 40.7362354838], angle=-29.059477,
             group="building", replace=[[0, 0, 4, 4]], view=[-2, 0, 9, 19.27, 39, 141])

PLAN = [(-22.579, -12.121), (-18.372, -12.121), (15.079, -12.121),
        (15.079, -13.398), (22.267, -13.398), (22.267, -8.406),
        (22.267, 12.335), (-22.580, 12.335), (-22.580, 7.658), (-22.579, -7.869)]
STONE = 'e1ceb0'
TRIM = 'f4e5c9'
RED = brick('a35e4a')
IRON = metal('393b40')


def frontage(m, w, park):
    mid = w.length / 2
    pitch = 3.34 if park else 4
    count = 3 if park else 5
    # Entablature and interrupted balustrade
    for z, h, d, paint in [(4.86, .3, .48, STONE), (14.1, .25, .48, STONE),
                           (14.35, 1, .32, STONE), (15.35, .36, .92, TRIM),
                           (16.72, .23, .38, STONE)]:
        w.box(mid, z, w.length, d, h, paint)
    if m.detail:
        for i in range(count*8+3):
            w.box(mid+(i-count*4-1)*.9, 14.42, .24, .17, .86, TRIM, .2)
        for i in range(1, 10):
            w.panel(mid, i*.5, w.length, .033, 'b29d87', .04)
    for i in range(-count, count+1):
        s = mid + i*pitch
        central = abs(i) <= (1 if park else 2)
        if not central:
            w.panel(s, 15.71, 1.88, 1, '5c5049', .05)
            for k in range(-2, 3):
                w.panel(s+k*.36, 15.71, .16, 1, TRIM, .1)
        # Five arched openings including the narrower side entrances.
        door = park and i == 0 or not park and central
        sill = 0 if door else .48
        pane = room_window('385061', *w.pt(s, sill))
        if not park and central:
            w.arch(s, 0, 2.54, 4.52, 'ac937d', .09)
            w.arch(s, 0, 2.18, 4.32, pane, .15)
        else:
            w.panel(s, sill, 2.46, 4.05-sill, '9d8975', .09)
            w.panel(s, sill, 2.21, 3.91-sill, pane, .15)
        if m.detail:
            w.panel(s, 3, 2.2, .13, IRON, .21)
            w.panel(s, sill, .1, 3.86-sill, IRON, .21)
            if door:
                w.box(s, .04, 2.4, .52, .13, STONE, .16)
        for upper, z in enumerate([6.05, 10.92]):
            if upper and not park and (abs(i) < 2 or i < -2):
                w.panel(s, 11.58, 1.64, 1.19, STONE)
                if m.detail:
                    w.panel(s, 11.7, 1.4, .95, 'c5ab90', .1)
                continue
            h = 2.78 if upper else 3.05
            if not upper and not park and (central or abs(i) == 4):
                w.arch(s, z-.14, 2.47, 4.29, '6a3930')
                w.arch(s, z-.14, 2.23, 4.1, RED, .085)
            if not upper and park and i == 0:
                w.arch(s, 5.2, 2.12, 5.05, STONE)
                z, h = 5.23, 3.91
            w.panel(s, z-.08, 1.61, h+.16, '613e36', .13)
            w.panel(s, z, 1.39, h, room_window('446074', *w.pt(s, z)), .18)
            w.panel(s, z+h/2, 1.42, .094, TRIM, .23)
            if m.detail:
                w.box(s, z-.13, 1.73, .32, .13, TRIM, .16)
                w.panel(s, z+h+.08, .35, .34, STONE, .16)
                for j in (-2, -1, 0, 1, 2):
                    w.panel(s+j*.345, z, .045, h, STONE, .24)
                for j in (1, 3):
                    w.panel(s, z+h*j/4, 1.4, .045, STONE, .24)
        if (park and not i) or (not park and abs(i)==2):
            width = 10 if park else 3.5
            w.box(s, 5, width, 1.12, .24, STONE, .39)
            w.box(s, 6.13, width, .09, .09, IRON, .9)
            for j in range(-16 if park else -6, 17 if park else 7):
                w.panel(s+j*.29, 5.24, .06, .89, IRON, .9)

    for sign in (-1, 1):
        for pos in [mid-.42, 5.02 if park else 10, *([] if park else [6, 2])]:
            s = mid+sign*pos
            w.box(s, 5.16, .76, .38, 8.94, STONE)
            w.box(s, 13.74, .97, .52, .36, TRIM)
        if park:
            x, y = w.xy(mid+sign*1.86, .52)
            m.column(x, y, 5.24, .48, 8.56, TRIM, 12, upper=.38)
            m.box(x, y, 13.8, 1, 1, .38, STONE)
            m.column(x, y, 5.24, .56, .43, STONE)
    if park:
        apex = w.pt(mid, 18.53, .52)
        for sign in (-1, 1):
            m.quad(w.pt(mid, 18.53, -.85), apex, w.pt(mid+sign*5.59, 15.7, .52),
                   w.pt(mid+sign*5.59, 15.7, -.85), STONE)
        m.tri(w.pt(mid+5.59, 15.7, -.85), w.pt(mid-5.59, 15.7, -.85),
              w.pt(mid, 18.53, -.85), RED)
        m.tri(w.pt(mid-5.59, 15.7, .52), w.pt(mid+5.59, 15.7, .52), apex, STONE)
        for sign in (-1, 1):
            m.beam(apex, w.pt(mid+sign*5.59, 15.7, .52), .22, TRIM, 4)
    else:
        for k in range(10):
            def arc(n, out):
                return w.pt(mid+3.125*cos(n*pi/10), 17.015+3.125*sin(n*pi/10), out)
            m.quad(arc(k,.25), arc(k,-1), arc(k+1,-1), arc(k+1,.25), STONE)
            m.tri(arc(k+1,-1), arc(k,-1), w.pt(mid,17.015,-1), RED)
        w.arch(mid, 15.7, 6.25, 4.44, STONE, .25)
        w.arch(mid, 15.7, 5.7, 4.14, RED, .31)
        w.arch(mid, 15.7, 3.32, 2.72, TRIM, .36)
        w.arch(mid, 15.7, 2.69, 2.39, glass('53748b'), .41)
        for i in range(1, 6):
            m.beam(w.pt(mid, 16.72, .48),
                   w.pt(mid+1.34*cos(i*pi/6), 16.72+1.34*sin(i*pi/6), .48),
                   .045, STONE, 4)


def shell(m):
    # A shallow hip rises into a convex cap. Leave an open pocket for plant.
    def node(i, j):
        x, y = -19+2*i, -10+2*j
        rise = exp(-((x-1)/12)**2 - (y/8.7)**2)
        return x, y, 18.55+7.923*rise

    def rib(a, b):
        x, y, z = a
        u, v, h = b
        dx, dy = (v-y)*.024, (x-u)*.024
        m.quad((x+dx,y+dy,z+.045), (u+dx,v+dy,h+.045),
               (u-dx,v-dy,h+.045), (x-dx,y-dy,z+.045), metal('adbfca'))

    for i in range(20):
        for j in range(10):
            if i >= 12 and j < 3:
                continue
            a, b, c, d = node(i,j), node(i+1,j), node(i+1,j+1), node(i,j+1)
            if (i+j)%2:
                a,b,c,d = b,c,d,a
            m.tri(a,b,c,glass('58809b'))
            m.tri(c,d,a,glass('51758f'))
            rib(a,c)
            if m.detail or j == 5:
                rib(node(i,j), node(i+1,j))
    for i, j, di, dj, n, dx, dy in [
            (0,0,1,0,12,0,-1.65), (12,0,0,1,3,0,0), (12,3,1,0,8,0,0),
            (20,3,0,1,7,.88,0), (20,10,-1,0,20,0,1.95), (0,10,0,-1,10,-3.24,0)]:
        for k in range(n):
            x,y = i+k*di,j+k*dj
            a,b = node(x,y),node(x+di,y+dj)
            def edge(p):
                u,v,h = p
                return (u+dx+(-3.24 if u==-19 and not dx else .88 if u==21 and not dx else 0),
                        v+dy+(1.95 if v==10 and not dy else -1.65 if v==-10 and not dy else 0), 16.94)
            m.quad(edge(a),edge(b),b,a,glass('47647a'))
            if m.detail and (dx or dy):
                rib(edge(a), a)
            if m.detail and dx<0:
                for t in (.15,.34,.53,.72,.91):
                    def shade(p):
                        u,v,h = p
                        return u-3.24*t, v*(1+t*.18), h+(16.94-h)*t+.12
                    m.beam(shade(a),shade(b),.13,metal('b6bec2'),4)


def build(m):
    m.prism(PLAN, 0, 5, ashlar('dbc9b3'), cap=False)
    m.prism(PLAN, 5, 16.94, RED, cap='6d6863')
    frontage(m, m.wall(PLAN[7],PLAN[0]), True)
    frontage(m, m.wall(PLAN[6],PLAN[7]), False)
    shell(m)
    m.box(13.43,-8.02,16.94,16.8,7.98,3.86,brick('87554a'), top='8a8581')
    for x,y,w,d,h in [(8,-8,4.6,4.8,2.1),(14,-6.1,6,2.5,1.45),(18.9,-9,3.8,4,1.2)]:
        m.box(x,y,20.8,w,d,h,metal('adaba2'))
        if m.detail:
            for sign in (-1,1):
                m.column(x+sign*w*.22,y,20.8+h,.76,.13,IRON,10)
    for x in (6,11,16,21):
        m.box(x,-11.96,17,.44,.4,4.2,STONE)
    for y in (-8,-3,2,7):
        m.box(22.11,y,5,.3,.45,12.3,'885343')
