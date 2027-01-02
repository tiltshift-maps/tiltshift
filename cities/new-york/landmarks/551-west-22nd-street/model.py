"""551–553 W 22nd. Local X runs along the masonry street wall."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, window

PLACE = dict(name="Silas Seandel Studio", at=[-74.00674629, 40.74813007],
             angle=-29, group="building", view=[0, -10.8, 5.6, 20.55, 34, 32], frame=390,
             replace=[[0, 0, 1.6, 1.6]], detail=56)

red = brick("9c5341")
stone = "d9cdb6"
iron = metal("293337")
sash = metal("e3ded2")
zinc = metal("838889")
roof = "bdb9ac"


def frontage(m, wall):
    # Three large former industrial openings, each reused differently.
    def pane(x, z, w, h, color, out):
        assert min(w, h) > 0
        wall.panel(x, z, w, h, color, out)

    def trim(x, z, w, d, h, color, out):
        assert min(w, d, h) > 0
        wall.box(x, z, w, d, h, color, out)

    for i, x in enumerate((2.82, 7.72, 12.62)):
        wall.arch(x, 0, 3.98, 7.03, "c3bbaa", .043, 24 if m.detail else 12)
        # Projecting radial brick course with light joints.
        n = 32 if m.detail else 12
        def point(a, r, d):
            return wall.pt(x+r*cos(a), 5.04+r*sin(a), d)
        for j in range(n):
            a, b = j*pi/n, (j+1)*pi/n
            m.quad(point(a, 1.99, .12), point(a, 2.18, .12),
                   point(b, 2.18, .12), point(b, 1.99, .12), brick("783727"))
            if m.detail:
                for radius in (1.99, 2.18):
                    m.quad(point(a, radius, .0), point(b, radius, .0),
                           point(b, radius, .12), point(a, radius, .12), red)
                m.quad(point(a, 1.99, .13), point(a, 2.18, .13),
                       point(a+.009, 2.18, .13), point(a+.009, 1.99, .13), stone)
        # Paired white-framed two-light windows above each arch.
        pane(x, 7.69, 3.98, 2.15, iron, .045)
        for k in range(2):
            center = x+(k-.5)*1.95
            pane(center, 7.76, 1.88, 2,
                 room_window(("46505a", "655951", "414e56")[(2*i+k)%3],
                             *wall.pt(center, 7.69)), .072)
            pane(center, 7.74, .058, 2.04, sash, .104)
        for dx in (-1.94, 0, 1.94):
            pane(x+dx, 7.7, .09, 2.14, sash, .115)
        trim(x, 7.63, 4.04, .19, .11, stone, .08)
        pane(x, 9.76, 3.94, .068, sash, .127)
        if m.detail:
            trim(x, 9.85, 4.09, .115, .075, iron, .055)
            for dx in (-1.4, 1.4):
                pane(x+dx, 10.15, .21, .21, zinc, .045)
    for x, w in ((.415,.83), (5.27,.92), (10.17,.92), (15.02,.82)):
        pane(x, 0, w, 1.34, stone, .075)
        trim(x, 1.34, w, .14, .105, red, .058)
        trim(x, 10.69, .56, .46, .16, red, -.1)
        trim(x, 10.85, .64, .5, .06, stone, -.1)
        if 1 < x < 15:
            m.quad(*(wall.pt(x+u, 6.72+v, .08) for u,v in
                     ((0,-.2),(.2,0),(0,.2),(-.2,0))), stone)
    # Rolling shutter, shop display and vents.
    pane(2.82, 0, 3.96, 5.03, iron, .08)
    pane(2.82, .08, 3.75, 4.27, metal("42484a"), .102)
    if m.detail:
        for j in range(25):
            pane(2.82, .16+j*.165, 3.74, .026, iron, .13)
    pane(7.72, .32, 3.93, 2.78, iron, .078)
    pane(7.72, .57, 3.56, 2.26, window("ac8057"), .108)
    trim(7.72, 2.92, 4.13, .59, .25, iron, .27)
    trim(7.72, .31, 4, .25, .09, stone, .11)
    for x in (6.95,8.49):
        pane(x, 3.57, .77, .8, iron, .092)
        if m.detail:
            for j in range(6):
                pane(x, 3.65+j*.105, .7, .04, zinc, .12)
    # Glass block transom above the stone-framed entrance.
    pane(12.62, 0, 3.98, 3.32, red, .077)
    pane(12.62, 3.36, 3.94, 1.62, glass("758784"), .09)
    for j in range(18):
        pane(10.75+j*.22, 3.36, .032, 1.62, "b4bab1", .119)
    for j in range(7):
        pane(12.62, 3.44+j*.24, 3.94, .032, "b4bab1", .135)
    pane(12.62, 0, 1.31, 2.63, iron, .11)
    for x in (11.87, 13.37):
        trim(x, 0, .19, .23, 2.65, stone, .105)
        pane(x+(-.62 if x<12 else .62), 0, 1.03, 1.34, stone, .096)
    trim(12.62, 2.65, 1.75, .26, .28, stone, .115)
    trim(12.62, 2.93, 1.94, .36, .1, stone, .16)
    if m.detail:
        pane(12.62, 1.68, 1.02, .74, glass("384547"), .15)
        trim(13.07, .92, .06, .14, .46, metal("b79555"), .174)
    # Staggered steel landings and their guard rails.
    for x, z, w, d in ((5.25,5.03,9.67,1.03),(2.82,7.35,4.45,.86)):
        trim(x, z, w, d, .15, iron, d/2-.02)
        for j in range(5):
            trim(x+(j-2)*(w-.12)/4, z+.15, .055, .055, .78, iron, d-.09)
        for h in (.88,.53,.32) if m.detail else (.88,):
            trim(x, z+h, w-.06, .066, .05, iron, d-.09)
    for out in (.23,.79):
        m.beam(wall.pt(2,5.18,out),wall.pt(3.86,7.42,out),.066,iron)
    if m.detail:
        for j in range(9):
            trim(2.1+.21*j, 5.29+j*.25, .24, .75, .048, iron, .57)


def build(m):
    # Front ends on NYC street line. West and north abut The Cortland.
    a, b = (-7.674,-12.059), (7.762,-12.049)
    c, d, e = (7.768,.317), (7.767,12.009), (7.389,12.551)
    f = (-8.067,12.389)
    m.prism([a,b,c,d,e,f], 0, 10.4, red, roof)
    for p,q in ((a,b),(b,(7.766,-3.63)),(f,a)):
        edge = m.wall(p,q)
        edge.box(edge.length/2,10.4,edge.length,.24,.24,red,-.12)
        edge.box(edge.length/2,10.64,edge.length,.29,.06,stone,-.12)
    frontage(m, m.wall(a,b))
    # Two widths to the upper return. Register the city roof break to the lot.
    upper = [(4.33,-3.63),(7.766,-3.63),c,d,e,(1.95,12.494),
             (1.95,1.27),(4.33,1.27)]
    m.prism(upper,10.4,14.24,brick("835444"),"dedbd0")
    for i in (0,5,6,7):
        w = m.wall(upper[i],upper[(i+1)%8])
        w.box(w.length/2,14.24,w.length,.22,.16,zinc,-.085)
        n = (1,0,0,0,0,4,1,2)[i]
        span = w.length/n
        assert span > .56
        for j in range(n):
            x = span*(j+.5)
            w.panel(x,11.24,span-.36,2.18,iron,.041)
            w.panel(x,11.34,span-.56,1.98,
                    room_window("50616a",*w.pt(x,11.34)),.073)
            if m.detail:
                w.panel(x,11.32,.055,2.04,zinc,.1)
                w.box(x,11.17,span-.27,.18,.08,stone,.075)
    # Cross seams and a raised rear pair of roof lights.
    for y in (-4.76, 1.48, 7.52):
        width = 15 if y < 0 else 9.52
        m.box(-7.62+width/2,y,10.4,width,.16,.09,"e5e0d3")
    for x in (-5.42,-1.75):
        m.box(x,9.88,10.4,3.48,3.62,.45,brick("69473e"))
        m.box(x,9.88,10.85,3.28,3.42,.14,iron)
        m.box(x,9.88,10.99,2.93,3.11,.08,
              glass("95938a") if x>-3 else "e3dfd4")
        if m.detail:
            for j in (-1,0,1):
                m.box(x,9.88+j*.76,11.07,3,.055,.052,zinc)
    m.box(-5.56,5.83,10.4,1.31,1.82,.62,metal("925949"))
    m.box(3.76,-1.45,10.4,.85,1.28,.75,zinc)
    if m.detail:
        for x,y,z in ((-5.56,5.83,11.02),(3.76,-1.45,11.15)):
            m.column(x,y,z,.33,.06,iron,12)
            for j in range(-2,3):
                m.box(x,y+j*.11,z+.06,.53,.034,.035,zinc)
