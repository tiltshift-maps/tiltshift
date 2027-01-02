"""Otis offices and works. Local X runs along 26th toward Tenth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Otis Elevator Building", at=[-74.0050734, 40.75094661],
             group="building", angle=-28.675, replace=[[0, 0, 4, 4]],
             view=[-4, 0, 17, 18.65, 47, 170])

W, E, S, N, R = -16.918, 20.534, -28.38, 31.715, 13.065
buff = brick("bd9065")
pier = brick("ce9f70")
stone = "e6d3b4"
shadow = "805b40"
iron = metal("34383c")
copper = metal("426963")
roof = "a2998e"


def frontage(w, n, doors, detail):
    pitch = (w.length - .64) / n
    mid = w.length / 2
    w.box(mid, 0, w.length, .26, 1.04, "aa927a")
    w.box(mid, 5.43, w.length, .36, .26, shadow)
    w.box(mid, 27.92, w.length, .56, .32, stone)
    if detail:
        w.box(mid, 5.71, w.length, .44, .21, pier)
        w.box(mid, 31.97, w.length, .49, .2, stone)
    for j in range(n+1):
        s = .32 + pitch*j
        w.box(s, .94, .64, .49, 27, pier)
        w.box(s, 27.24, .84, .76, 1.44, stone)
        if detail:
            w.box(s, 1, .31, .65, 26.24, buff)
            for z in (10.32, 23.46):
                w.box(s, z, .91, .73, .41, stone)
            w.box(s, 27.06, .44, .91, 1.42, "d2bda1")
            w.box(s, 27.34, .23, 1, 1.03, stone)
    for j in range(n):
        s = .32 + pitch*(j+.5)
        span = pitch - 1.52
        entry = doors.get(j)
        sill = .06 if entry else 1.05
        w.panel(s, sill, span+.3, 5.14-sill, iron, .16)
        if entry == "lobby":
            w.box(s, 3.07, span+.52, .86, 2.16, "cdb99d")
            for side in (-1, 1):
                w.box(s+side*(span/2+.1), 0, .33, .77, 3.07, stone)
        h = (2.87 if entry == "lobby" else 4.94)-sill
        w.panel(s, sill, span-.17, h, glass("455258"), .2)
        if detail:
            for i in range(1, 6):
                w.panel(s+span*(i/6-.5), sill, .073, h, iron, .235)
            w.panel(s, sill+h*.72, span, .13, iron, .24)
            if entry == "freight":
                for i in range(1, 9):
                    w.panel(s, i*.5, span, .09, "71736c", .26)
            w.box(s, 6.03, pitch-.86, .64, .33, stone)
            w.box(s, 27.47, pitch-.9, .48, .21, shadow)
            for i in range(4):
                w.box(s+(i-1.5)*pitch/4, 32.23, .27, 1.36, .56, copper, .53)
        for floor in range(6):
            attic = floor == 5
            z = 28.58 if attic else 6.46+4.36*floor
            width, height = (1.16, 2.89) if attic else (1.69, 3.19)
            count = 3 if attic else 2
            for k in range(count):
                x = s+(k-(count-1)/2)*((pitch-1.22)/count)
                pane = room_window("46596a", *w.pt(x, z))
                if detail:
                    w.panel(x, z-.06, width+.21, height+.19, "493934", .041)
                    w.panel(x, z-.14, width+.23, .16, stone, .115)
                    for t in (.37, .72):
                        w.panel(x, z+t*height, width, .083, iron, .12)
                    if not attic and (j*7+floor*3+k)%9 == 2:
                        w.box(x+.32, z+2.47, .77, .59, .46, "aaa698", .2)
                        w.panel(x+.32, z+2.54, .61, .29, iron, .51)
                w.panel(x, z, width, height, pane, .079)


def build(m):
    # C above the stepped roofs of the east light court.
    ring = [(W,S),(E,S),(E,-7.5),(1.22,-7.5),(1.22,11.1),
            (R,11.1),(R,N),(W,N)]
    m.prism(ring, 0, 33.3, buff, roof)
    for height, path in [
        (19, [(11.9,-7.5),(E,-7.5),(E,-.706),(11.9,-.706)]),
        (10.3, [(1.22,-7.5),(6.56,-7.5),(6.56,5.1),(R,5.1),(R,11.1),(1.22,11.1)]),
        (5.6, [(6.56,-7.5),(11.9,-7.5),(11.9,-.706),(R,-.706),(R,5.1),(6.56,5.1)])]:
        m.prism(path, 0, height, buff, "897f73")
    frontage(m.wall((W,N),(W,S)), 9, {4:"lobby"}, m.detail)
    frontage(m.wall((W,S),(E,S)), 6, {0:"door",4:"door",5:"freight"}, m.detail)
    frontage(m.wall((R,N),(W,N)), 5, {0:"door",1:"freight",2:"freight",4:"freight"}, m.detail)

    for a,b,n,start in [(ring[2],ring[3],6,3),(ring[3],ring[4],6,1),
                        (ring[4],ring[5],4,1),(ring[5],ring[6],7,0),
                        (ring[1],ring[2],6,1)]:
        wall = m.wall(a,b)
        for j in range(n):
            x = (j+.5)*wall.length/n
            for i in range(start,6):
                z = 6.7+4.36*i
                wall.panel(x,z,1.48,2.72,room_window("51616a",*wall.pt(x,z)),.06)
                if m.detail:
                    wall.panel(x,z-.17,1.78,.17,stone,.11)
                    wall.panel(x,z+1.53,1.48,.11,iron,.1)

    # Continuous folded copper eaves around both corners.
    def lip(d):
        return [(W-d,S-d),(E,S-d),(E,S+.3),(W+.3,S+.3),
                (W+.3,N-.3),(R,N-.3),(R,N+d),(W-d,N+d)]
    m.prism(lip(1.38),32.73,33.43,copper,"85918a",bottom=True)
    if m.detail:
        m.prism(lip(1.5),33.43,33.56,metal("689081"))
        for a,b in zip(ring[1:6],ring[2:7]):
            wall = m.wall(a,b)
            wall.box(wall.length/2,33.3,wall.length,.32,.51,"948475")
    # Surveyed head houses, fan and southeast tank court.
    for x,y,dx,dy,h in [(6.5,-16.07,6.04,10.36,42.5),(-9.5,-18.28,4.3,4.32,38.1),
                        (-7.34,2.2,5,9.6,38.9),(7.7,21.45,6.46,7,37.5)]:
        m.box(x,y,33.3,dx,dy,h-33.3,brick("a47b59"),top=roof,bottom=False)
        if m.detail:
            m.box(x,y,h-.38,dx+.32,dy+.32,.31,"716962")
            m.box(x,y-dy/2,h-2.7,dx*.61,.21,1.37,iron)
    m.box(-2.45,21.5,33.3,13.8,5.5,2.1,"928979",top="b4ab99",bottom=False)
    m.box(-6,11,33.3,4.7,6,3.3,"868984",bottom=False)
    m.column(-6,11,36.6,2, .31,iron,16)
    if m.detail:
        m.box(-6,11,36.91,3.6,.33,.1,"a7a598",1.047)
        m.box(-6,11,37.01,3.6,.33,.1,"a7a598",2.618)
        for i in range(6):
            m.box(-8+i*2.2,21.5,35.4,.1,5.42,.09,"978e7d")
        for x,y,z in [(-7,2,38.9),(-9.5,-18.3,38.1),(7.5,21.45,37.5)]:
            m.box(x,y,z,2.2,2.2,.32,"706d68",bottom=False)
            m.box(x,y,z+.32,1.82,1.82,.14,"b6b2a5",bottom=False)
        m.box(-6,4.7,33.3,12,1.1,1.25,"aea798",bottom=False)
        m.box(-6,-10,33.3,11,1.25,1.5,"928d83",bottom=False)
    x,y = 15.12,-16.1
    m.box(x,y,33.3,9.6,9.8,1.32,"79685a",bottom=False)
    for a in (-2.3,2.3):
        for b in (-2.3,2.3):
            m.box(x+a,y+b,34.62,.44,.44,1.28,iron,bottom=False)
    m.box(x,y,35.9,6.9,6.9,.33,iron)
    m.column(x,y,36.23,3.28,3.67,"826149",16)
    if m.detail:
        for z in (36.53,37.62,38.71,39.65):
            m.column(x,y,z,3.34,.13,iron,16,cap=False)
    m.column(x,y,39.9,3.47,1.24,metal("767773"),16,upper=.17)
