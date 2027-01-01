"""Chelsea Arts Centre, looking into the corner of 25th and Eleventh."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Chelsea Arts Centre", at=[-74.005901096, 40.749856616],
             angle=-29.013777, group="building", replace=[[.17, .20, 3, 3]],
             view=[0, 0, 22, 18.95, 63, 157])

BUFF = brick("e0cba8")
STONE = ashlar("cabda9")
TRIM = "f7e6c6"
IRON = metal("303236")
EDGE = "58534e"
ROOF = "c7c5bd"
RED = brick("a5634e")

# Segmental transom and its concentric arch frame.
def head(m, wall, x, z, width, rise, pane, border, out):
    n = 8 if m.detail else 4
    def edge(i, extra):
        t = 2*i/n-1
        return wall.pt(x+t*(width/2+extra), z+(rise+extra)*(1-t*t), out)
    for i in range(n):
        m.tri(wall.pt(x, z, out), edge(i+1, 0), edge(i, 0), pane)
        m.quad(edge(i, 0), edge(i+1, 0), edge(i+1, .16), edge(i, .16), border)


def street(m, wall, avenue):
    step = wall.length/5
    mid = wall.length/2
    wall.box(mid, 0, wall.length, .24, 1.04, STONE)
    for z in (8.62, 12.36, 43.16):
        wall.box(mid, z, wall.length+.48, .66, .26, TRIM, .11)
        if m.detail:
            wall.box(mid, z-.17, wall.length+.26, .44, .17, "ad9578", .1)
            wall.panel(mid, z-.26, wall.length, .09, EDGE, .09)
    for b in range(5):
        x = step*(b+.5)
        outer = b in (0, 4)
        door = b == (4 if avenue else 0)
        off = .19 if outer else 0
        if outer and ((avenue and b == 4) or (not avenue and b == 0)):
            wall.box(x, 43.2, step, .69, 1.62, BUFF, -.24)
            wall.box(x, 44.82, step+.07, .79, .18, TRIM, -.24)
            wall.box(x, 43.38, .59, .54, 1.86, STONE, .26)
        if outer:
            wall.box(x, 1, step, .22, 42.15, BUFF, .08)
        # Two tiers of iron panels in the base and seven floors in a single reveal.
        for z, h in ((.95, 6.8), (12.67, 25.15)):
            wall.panel(x, z, 4.62, h, IRON, .054+off)
        for level in range(11):
            z = [1.15, 5.1, 9.24][level] if level < 3 else 12.89+(level-3)*3.76
            h = [2.94, 2.55, 2.58][level] if level < 3 else 2.72
            if level == 9:
                h = 2.37
            split = level == 2 or (level == 10 and not outer)
            arch = level in (1, 9, 10)
            tint = room_window(("58707e", "465966", "536572")[(level+b)%3], *wall.pt(x, z))
            if level == 0 and door:
                wall.panel(x, .94, 4.38, 3.06, glass("2e4149"), .12+off)
                for j in (-1, 0, 1):
                    wall.box(x+j*1.04, .95, .115, .18, 2.88, metal("b59560"), .21+off)
                wall.box(x, 3.78, 3.4, 1.06, .15, IRON, .53+off)
                continue
            if split:
                for j in (-1, 0, 1):
                    u = x+j*1.49
                    wall.panel(u, z, 1.23, h, tint, .1+off)
                    if arch:
                        head(m, wall, u, z+h, 1.23, .19, tint, TRIM, .1+off)
            else:
                wall.panel(x, z, 4.28, h, tint, .1+off)
                if arch:
                    head(m, wall, x, z+h, 4.28, .55, tint,
                         IRON if level == 9 else TRIM, .1+off)
                for side in (-1, 1):
                    wall.panel(x+side*.77, z, .13, h+(.46 if arch else 0), IRON, .156+off)
            if m.detail:
                wall.panel(x, z+h*.53, 4.31, .085, IRON, .18+off)
                if not split and level not in (1, 9, 10):
                    for j in (-1, 0, 1):
                        wall.panel(x+j*1.44, z+h+.15, 1.29, .69, EDGE, .106+off)
                        wall.panel(x+j*1.44, z+h+.23, 1.12, .53, IRON, .152+off)
                if split:
                    for j in (-1, 1):
                        wall.box(x+j*.745, z-.14, .24, .24, h+.34, BUFF, .16+off)
        if m.detail:
            for sign in (-1, 1):
                wall.box(x+sign*2.35, 1.04, .21, .29, 6.7, TRIM, .15+off)
                wall.box(x+sign*2.33, 39.04, .16, .23, 3.7, TRIM, .14+off)
    for i in range(6):
        x = .34 if i == 0 else wall.length-.34 if i == 5 else step*i
        end = i in (0, 5)
        high = 44.38 if end else 44.04
        wall.box(x, 38.85, .72, .56, high-38.85, BUFF, .19)
        wall.box(x, 38.72, .86, .86, .45, STONE, .25)
        m.column(*wall.xy(x, .18), high, .53, .63, TRIM, 4, .08, phase=.7854)
        if m.detail:
            wall.box(x, 39.15, .22, .25, high-39.15, TRIM, .48)
            wall.box(x, 13.12, .52, .16, 25.18, BUFF, .15)
            wall.panel(x, 9.38, .46, 2.22, "c2a37f", .28)
    x = step*(4.5 if avenue else .5)
    if avenue:
        for j in range(5):
            wall.box(x, 0, 3.36, 1.46-.26*j, .19*(j+1), STONE, .93-.13*j)
    if m.detail:
        for sign in (-1, 1):
            u = x+1.46*sign
            m.beam(wall.pt(u, 1.89, .29), wall.pt(u, 1.04, 1.63), .048, IRON)
            wall.box(u, .18, .09, .09, .89, IRON, 1.63)


def rear(m, w, positions, east=False, recessed=False):
    if east:
        w.panel(w.length/2, 24, w.length, 19.18, brick("d4caba"), .035)
    for end in (.28, w.length-.28):
        w.panel(end, 7.2, .56, 36, BUFF, .07)
    for i, x in enumerate(positions):
        for f in range(2 if recessed else 3, 11):
            z = 12.94+3.76*(f-3)
            if not east and not recessed and i in (1, 2):
                z -= 1.51
            width = 1.18 if recessed or (east and i < 2) else 1.56
            pane = room_window("455563", *w.pt(x, z))
            w.panel(x, z, width, 2.42, pane, .098)
            if m.detail:
                w.panel(x, z-.13, width+.25, .15, STONE, .16)
                w.panel(x, z+1.26, width, .085, IRON, .16)
                w.panel(x, z, .08, 2.46, IRON, .16)
                head(m, w, x, z+2.42, width, .16, pane, "874e40", .098)
        if recessed and i == 5:
            for f in range(9):
                z = 8.83+3.76*f
                w.box(x, z, 2, 1.16, .14, IRON, .59)
                if m.detail:
                    w.box(x, z+1, 2, .07, .08, IRON, 1.12)
                    for dx in (-.94, -.47, 0, .47, .94):
                        w.panel(x+dx, z, .063, 1, IRON, 1.12)
                    m.beam(w.pt(x-.84, z, .69), w.pt(x+.84, z+3.76, .69), .08, IRON)


def roof(m):
    # The northwest lookout has a narrow light on each street face.
    m.box(-11.48, 11.54, 43.2, 6.88, 6.85, 3.3, BUFF, top=ROOF)
    for w in (m.wall((-14.92,14.965),(-14.92,8.115)),
              m.wall((-8.04,14.965),(-14.92,14.965))):
        w.panel(3.44,43.57,1.32,2.63,TRIM,.08)
        w.panel(3.44,43.8,.82,2.16,glass("354451"),.13)
        w.box(3.44,46.37,6.96,.37,.23,TRIM,.08)
    for x,y in ((-14.59,14.6),(-8.37,14.6),(-14.59,8.46),(-8.37,8.46)):
        m.box(x,y,43.24,.86,.86,3.76,STONE)
        m.column(x,y,47,.63,.76,TRIM,4,.07,phase=.7854)
    m.prism([(11.9,-1.1),(14.92,-1.1),(14.92,9.34),(10.71,9.34),
             (10.71,3.1),(11.9,3.1)],43.2,47.5,RED,cap=ROOF)
    m.box(-5.53,-13.29,43.2,6.91,3.24,3,RED,top=ROOF)
    m.box(0,0,46.91,4.19,10.07,.29,EDGE,top="92918b")
    m.box(0,-4.21,43.2,3.96,1.63,3.71,STONE)
    for x in (-1.96,1.96):
        for y in (-3.36,0,4.84):
            m.box(x,y,43.2,.22,.24,3.71,IRON)
        if m.detail:
            for start,end in ((-3.36,0),(0,4.84)):
                m.beam((x,start,43.2),(x,end,46.94),.093,IRON)
                m.beam((x,end,43.2),(x,start,46.94),.093,IRON)
    for y in (-2.37,2.37):
        n = 16 if m.detail else 10
        m.column(0,y,47.2,1.93,3.49,"996e4c",n,cap=False)
        m.column(0,y,50.69,2.04,1.02,"73513b",n,upper=.09)
        if m.detail:
            for z in (47.5,48.12,48.94,49.83,50.56):
                m.column(0,y,z,1.99,.075,IRON,n,cap=False)
    if m.detail:
        for x in (-3.2,-4.95,-6.7):
            m.box(x,-13.35,46.2,1.49,1.94,.15,"aaa9a2")
        for y in (4.53,6.16,7.79):
            m.box(12.72,y,47.5,2.7,1.44,.1,"aaa9a2")


def build(m):
    sw, se, ne, nw = (-14.9,-14.95),(14.96,-14.95),(14.97,14.98),(-14.92,14.95)
    a,b,c = (3.63,-14.95),(3.63,-10.76),(14.96,-10.76)
    m.prism([sw,a,b,c,ne,nw],0,43.2,RED,cap=ROOF)
    m.prism([a,se,c,b],0,7.1,RED,cap="95928b")
    m.prism([(10.12,14.98),ne,(14.97,17.15),(10.12,17.15)],0,.95,STONE)
    for start,end,ave in ((nw,sw,True),(ne,nw,False)):
        wall = m.wall(start,end)
        wall.panel(wall.length/2,0,wall.length,43.2,BUFF,.019)
        street(m,wall,ave)
    rear(m,m.wall(sw,a),[2,5.21,8.16,12.86,16.57])
    rear(m,m.wall(b,c),[1.13,2.92,4.71,6.5,8.29,10.08],recessed=True)
    rear(m,m.wall(c,ne),[1.45,3.36,5.85,8.51,11.2,13.84,16.33,19.1,21.78,24.19],east=True)
    for u,v in ((sw,a),(a,b),(b,c),(c,ne)):
        edge = m.wall(u,v)
        edge.box(edge.length/2,43.2,edge.length,.28,.37,RED,-.14,top=STONE)
    roof(m)
