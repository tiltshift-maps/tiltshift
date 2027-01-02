"""463 West 21st Street, formerly 27 Chelsea Square North."""
from art import brick, glass, window, metal, warm

# Local X follows the facade. Preserve the slight skew of the surveyed walls.
outline = [(-3.9477, -7.528), (3.9465, -7.528),
           (3.948, 7.5285), (-3.9463, 7.5285)]
PLACE = dict(name="463 West 21st Street", group="building",
             at=[-74.00448189, 40.74635279], angle=-28.976517,
             frame=320, view=[0, -5, 10.8, 21.08, 51, 21],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.947, -7.527), (-3.35, -7.527),
                           (-3.35, 6.77), (-3.946, 6.77)]])

cream = "f4e6cf"
stone = "b18e7c"
light = "ceb09a"
iron = metal("34393b")
green = "15443c"


def sash(m, wall, x, z, w, h, occupied, front=True, attic=False):
    pane = window("738997") if occupied else glass("506778")
    wall.panel(x, z-.08, w+.23, h+.16, "513e36", .095)
    wall.panel(x, z-.04, w+.12, h+.08, cream, .125)
    wall.panel(x, z, w, h, pane, .15)
    if not attic:
        wall.panel(x, z+h/2-.031, w, .062, cream, .18)
    if m.detail:
        for s in (-1, 1):
            wall.box(x+s*(w/2+.045), z-.05, .075, .083, h+.1, cream, .151)
            wall.panel(x+s*w/6, z, .026, h, "ddd3bf", .182)
        if not attic:
            rows = 6 if h > 2.7 else 4
            for j in range(1, rows):
                if j != rows//2:
                    wall.panel(x, z+j*h/rows, w, .026, cream, .183)
    if attic:
        return
    wall.box(x, z-.17, w+.34, .29, .12, stone, .109)
    if front and z > 4:
        # The lintel has a shallow central peak and level shoulders.
        y = z+h+.07
        t = w/2+.18
        wall.box(x, y, 2*t, .26, .18, stone, .105)
        for k in (-1, 1):
            a, b = sorted((x, x+k*t*.84))
            p = wall.pt(a, y+.18, .235)
            q = wall.pt(b, y+.18, .235)
            r = wall.pt(x, y+.335, .235)
            m.tri(p, q, r, stone)
            m.quad(p if k < 0 else r, q if k > 0 else r,
                   wall.pt(b, y+(.335 if k < 0 else .18), 0),
                   wall.pt(a, y+(.18 if k < 0 else .335), 0), light)


def entry(m, f):
    x = -2.31
    f.panel(x, 1.29, 1.91, 2.96, cream, .12)
    f.panel(x, 1.3, 1.60, 2.80, green, .16)
    for sign in (-1, 1):
        s = x+sign*1.057
        f.box(s, 1.22, .305, .46, 3.12, stone, .22)
        for z, w, h in [(1.2,.39,.29),(4.08,.36,.09),(4.21,.42,.13)]:
            f.box(s,z,w,.53,h,light,.243)
        d = x+sign*.397
        f.panel(d, 2.23, .5, 1.11, glass("493d32"), .195)
        if m.detail:
            f.panel(d, 3.48, .43, .41, glass("846447"), .193)
            f.box(d, 1.53, .55, .05, .54, "2a594c", .18)
            f.panel(d, 1.59, .43, .42, green, .22)
            f.box(x+sign*.113, 2.15, .068, .073, .45, "dac28b", .217)
    f.box(x,4.34,2.47,.56,.54,stone,.24)
    f.box(x,4.88,2.68,.74,.13,light,.31)
    f.box(x,5.01,2.24,.41,.29,cream,.4)
    for dx in (-.84,-.31,.23,.84):
        m.dome(x+dx,-7.93,5.30,.236,.24 if abs(dx)>.6 else .14,"536438",8,3)
    f.box(-.88,3.28,.24,.24,.41,iron,.22)
    f.box(-.88,3.34,.20,.18,.28,warm("ffdb99"),.31)
    f.box(-.88,3.69,.32,.34,.07,iron,.26)

    m.box(x,-8.18,0,1.98,1.3,1.30,stone)
    for j in range(7):
        m.box(x,-8.98-.30*j,0,1.98,.30,1.1375-j*.1625,stone,top=light)
    for s in (x-.93,x+.93):
        m.beam((s,-7.85,2.2),(s,-8.68,2.2),.037,iron)
        m.beam((s,-8.68,2.2),(s,-10.78,1.063),.037,iron)
        for j in (0, 3, 6):
            m.column(s,-8.98-.30*j,1.1375-j*.1625,.033,.91,iron,6)
    if m.detail:
        for z in (.32,1.21):
            m.box(1.31,-11.12,z,5.08,.069,.064,iron)
        for j in range(31):
            m.box(-1.2+j*.167,-11.12,0,.035,.035,1.37,iron)
        for s in (-1.25,1.29,3.83):
            m.box(s,-11.12,0,.105,.105,1.49,iron)
            m.dome(s,-11.12,1.49,.091,.12,iron,8,3)


def roof(m, f):
    for z, d, h, color in [(16.51,.24,.13,cream),(16.64,.12,1.04,"ded1b9"),
                           (17.68,.53,.19,cream),(17.87,.68,.12,"ccbda6"),
                           (17.99,.77,.13,cream)]:
        f.box(0,z,7.84,d,h,color,d/2-.025)
    if m.detail:
        for j in range(24):
            f.box(-3.68+.32*j,17.52,.13,.42,.18,cream,.24)
        for j in range(47):
            f.box(-3.68+.16*j,16.43,.083,.15,.09,light,.09)
    for s in (-1,1):
        m.box(s*3.84,0,18.12,.18,15.05,.27,"a39488")
        m.box(s*1.76,-4.59,18.12,1.39,1.18,.21,iron)
        m.box(s*1.76,-4.59,18.33,1.16,.95,.08,glass("85a4b1"))
    m.box(0,7.42,18.12,7.5,.18,.32,"ab9988")
    m.box(.07,3.69,18.12,7.21,6.86,.11,"bd9677")
    if m.detail:
        for i in range(22):
            m.box(.07,.47+i*.3,18.23,7.18,.025,.018,"946e56")
    for y in (1.82,5.39):
        m.box(-2.5,y,18.23,1.52,2.76,.38,"68534b")
    for x,y in [(1.73,1.77),(1.73,3.29)]:
        m.box(x,y,18.23,1.55,.86,.42,"dad0bd")
    for x,y in [(-2.8,-.48),(.52,-.64),(2.41,-.64),(2.41,.54)]:
        m.column(x,y,18.12,.28,.77,metal("989187"),8)
        m.column(x,y,18.89,.34,.12,"d8d3c7",8)


def build(m):
    m.prism(outline,0,18.12,brick("b66047"),cap="554e50")
    f = m.wall((0,-7.528),(1,-7.528))
    back = m.wall((0,7.5285),(-1,7.5285))
    f.panel(0,0,7.89,5,"715447",.025)
    for j in range(10):
        f.box(0,.5*j,7.88,.092,.468,stone,.03)
    f.box(0,4.64,7.89,.29,.28,light,.10)
    f.box(0,4.92,7.89,.36,.11,stone,.145)
    entry(m,f)
    # Each pair identifies one occupied room by story and bay at both scales.
    for i,(z,h) in enumerate([(1.76,2.35),(5.2,3.31),(9.84,2.51),(13.6,2.06),(16.86,.56)]):
        for j,x in enumerate((-2.31,.10,2.49)):
            if i or j:
                sash(m,f,x,z,1.14 if i!=4 else 1.03,h,(i,j) in {(1,1),(3,0)},attic=i==4)
            sash(m,back,x,z,1.04,h*.88,(i,j) in {(0,0),(2,2),(3,1)},False,i==4)
    roof(m,f)
