"""A narrow loft office facing Madison Square Park. Local +Y faces 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="30 East 23rd Street", group="building",
             at=[-73.98775446, 40.74048432], angle=-28.94,
             replace=[[0, 0, 2, 3]], view=[0, 6, 23, 19.24, 46, -175])

PLAN = [(-3.582, -13.36), (3.585, -13.359), (3.581, 13.36), (-3.586, 13.359)]
IRON = metal("34363b")
EDGE = metal("56545a")
BUFF = brick("cfaa7e")
DARK = "29272b"
ZINC = metal("989795")


def park_front(m, wall):
    c = wall.length / 2
    # A burnished two-storey portal with separate shop and lift doors.
    wall.box(c, 0, 7.15, .18, 9.6, "50403b", .08)
    wall.box(c, .09, 5.66, .13, 8.51, IRON, .22)
    for s in (c-2.94, c+2.94):
        wall.box(s, 0, .13, .18, 8.78, "776055", .24)
    for j, (x, w) in enumerate(((-2.06, 1.31), (0, 2.63), (2.06, 1.31))):
        wall.panel(c+x, .19, w, 3.55, glass("52646a"), .32)
        if m.detail:
            wall.panel(c+x, 2.82, w, .1, IRON, .36)
            if j != 1:
                wall.box(c+x+.41, .95, .05, .16, .76, ZINC, .35)
    wall.box(c, 3.92, 5.63, .22, .87, "3b3535", .30)
    wall.box(c, 3.85, 5.78, .42, .07, "a88860", .39)
    wall.box(c, 4.79, 5.72, .25, .1, EDGE, .31)

    # Buff piers run past ten dark spandrels to a plain metal crown.
    wall.box(c, 9.6, 5.79, .12, 35.6, IRON, .05)
    for sign in (-1, 1):
        s = c+sign*3.2
        wall.box(s, 9.6, .75, .28, 35.6, BUFF, .12)
        if m.detail:
            wall.box(s-sign*.31, 9.6, .085, .12, 35.6, "ead0ab", .28)
            for i in range(10):
                wall.panel(s, 9.7+i*3.55, .5, .105, "b69370", .29)
    for i in range(11):
        z = 5.02 if not i else 9.65+(i-1)*3.55
        h = 3.43 if not i else 2.57
        out = .32 if not i else .15
        for j in range(3):
            s = c+(j-1)*1.86
            pane = room_window(("496072", "557081", "45596b")[(i+j*2)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, 1.76, h, pane, out)
            if m.detail:
                wall.panel(s, z, .043, h, DARK, out+.038)
                for k in range(1, 4):
                    wall.panel(s, z+k*h/4, 1.76, .042, DARK, out+.063)
        if i:
            wall.box(c, z+h+.04, 5.66, .18, .14, EDGE, .16)
            if m.detail:
                wall.box(c, z-.05, 5.61, .24, .08, DARK, .18)
                for dx in (-.93, .93):
                    wall.box(c+dx, z, .08, .15, h, IRON, .15)
                for dx in (-1.86, 0, 1.86):
                    wall.panel(c+dx, z+h+.26, 1.71, .44, "413f43", .14)
    for z, h, d, tint in ((45.2, .16, .57, DARK), (45.36, .87, .42, IRON),
                           (46.23, .15, .65, EDGE)):
        wall.box(c, z, 7.16, d, h, tint, .1)


def loft(m, wall, bays, first, width):
    for i in range(first, 12):
        z = 5.53 if i == 1 else 10.05+(i-2)*3.55
        for j, s in enumerate(bays):
            pane = room_window(("445562", "61717a", "384754")[(j+i//2)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, width, 2.19, pane, .072)
            if m.detail:
                wall.panel(s, z-.09, width+.19, 2.4, DARK, .033)
                wall.panel(s, z+1.15, width, .085, IRON, .11)
                wall.box(s, z-.16, width+.3, .24, .14, "ac9582", .09)
                wall.box(s, z+2.31, width+.25, .15, .16, "744d40", .055)


def roof(m):
    # Registered GML jogs. Keep the high eastern wall flush within the lot.
    pent = [(1.04,-4.75), (3.56,-4.75), (3.56,5.63), (1.93,5.63),
            (1.93,8.7), (-2.12,8.7), (-2.12,4.88), (-.95,4.88),
            (-.95,-1.35), (1.04,-1.35)]
    m.prism(pent, 45.8, 49.8, "a28b76", cap="dedad0")
    for x in (-3.46,):
        m.box(x, -.1, 45.8, .22, 26, .48, "987765", top="d2bca3")
    m.box(3.46, -8.9, 45.8, .22, 8.3, .48, "987765", top="d2bca3")
    m.box(3.46, 9.26, 45.8, .22, 7.26, .48, "987765", top="d2bca3")
    m.box(0, -13.18, 45.8, 7.14, .27, .48, "997666", top="cebaa4")
    for x, y, w, d, h in [(0,11,5.6,1.74,1.45), (-2.19,1.45,1.55,5,1.2),
                          (-1,-5,2.9,3,1.55), (2,-7,1.7,3,1.28)]:
        m.box(x,y,45.8,w,d,h,ZINC,top="767779")
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*w*.31,y,45.8+h,w*.27,d*.85,.09,IRON,top="505356")
    # Round rear plant on a solid curb.
    m.box(-.3,-10.55,45.8,3.34,3.34,.52,"666263")
    m.column(-.3,-10.55,46.32,1.52,2.53,"736155",16,cap="605954")
    if m.detail:
        for z in (46.43,47.5,48.66):
            m.column(-.3,-10.55,z,1.56,.09,IRON,16)
        for x in (-1.18,0,1.18):
            for j in range(6):
                m.box(x,8.73,47+j*.22,.95,.15,.13,IRON)
        for j in range(5):
            m.box(-2.97,-10+j*.86,45.8,.41,.55,1.36,ZINC)


def build(m):
    a,b,c,d = PLAN
    m.prism(PLAN, 0, 45.8, brick("965f4e"), cap="878383")
    park_front(m, m.wall(c,d))
    west = m.wall(d,a)
    east = m.wall(b,c)
    # Blank returns beside the street facade and staggered side lights.
    for wall, s in [(west, 2.24), (east, east.length-2.24)]:
        wall.panel(s, 6.55, 4.4, 38.6, brick("aa806c"), .035)
        wall.panel(s, 6.55, .3, 38.6, BUFF, .065)
    loft(m, west, [5.54, 9.88, 14.22, 18.56, 22.9], 1, 1.16)
    loft(m, east, [2.87, 6.37, 18.36, 21.24], 2, 1.14)
    loft(m, m.wall(a,b), [1.38, 3.58, 5.78], 1, 1.42)
    roof(m)
