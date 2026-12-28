"""868 Broadway. Local depth increases from the shop toward the skew rear wall."""
from art import brick, glass, metal, room_window, rectangle

S, N = -3.972, 3.847
F = -14.667
A, B, C, D = (F, S), (13.24, S), (16.046, N), (F, N)
PLACE = dict(name="868 Broadway", group="building", at=[-73.989901, 40.73745323],
             angle=-9.29, view=[-10, 0, 10, 20.37, 44, 84],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(F+.01, 2.91), (15.70, 2.91), (16.04, 3.844), (F+.01, 3.844)]])

iron = metal("363636")
edge = metal("595552")
wood = "51372d"
stone = "925849"
trim = "b17159"


def storefront(m, w):
    # Two independent entrances flank the rounded central showcase.
    c = w.length / 2
    w.box(c, .08, 7.78, .11, 4.06, iron, .05)
    for s in (.17, 7.65):
        w.box(s, .1, .32, .33, 3.94, iron, .19)
        for z in (.1, 3.71, 3.94):
            w.box(s, z, .36, .39, .15, edge, .21)
    for s, direction in ((.99, 1), (6.83, -1)):
        w.box(s, .12, 1.29, .16, 3.26, wood, .17)
        w.panel(s, .44, .99, 2.76, glass("414f51"), .265)
        w.box(s, .1, 1.32, .36, .09, "96887c", .23)
        p = s + direction*.94
        w.box(p, .12, .57, .13, 3.25, wood, .18)
        w.panel(p, .88, .51, 2.46, glass("52616a"), .27)
        if m.detail:
            w.box(s+direction*.55, 1.04, .047, .09, .78, metal("bb9865"), .32)
            w.box(s, 3.83, .29, .34, .13, "c5ab76", .38)
    def bow(p):
        return [w.xy(c+x, .21+(d-.21)*p) for x,d in
                ((-1.84,.21),(-1.8,.44),(-1.66,.605),(-1.4,.67),
                 (1.4,.67),(1.66,.605),(1.8,.44),(1.84,.21))]
    m.prism(bow(1), .08, .78, wood)
    m.prism(bow(1.1), .78, .88, "876047")
    m.prism(bow(1), .88, 3.4, room_window("55666c", *w.pt(c, 1)))
    m.prism(bow(1), 3.4, 4.03, iron)
    for s, width, out in ((1.3,1.88,.28),(c,2.72,.69),(6.52,1.88,.28)):
        w.panel(s, 3.49, width, .46, glass("907e70"), out)
        if m.detail:
            for j in range(-5,6):
                w.panel(s+j*width/12, 3.49, .025, .46, wood, out+.03)
            w.panel(s, 3.71, width, .03, wood, out+.03)
    for x in (-1.41, 1.41):
        w.box(c+x, .87, .064, .08, 3.13, iron, .665)
    for z, h, d, color in ((4,.12,.74,wood),(4.12,.29,.52,stone),
                            (4.41,.1,.61,trim),(4.51,.09,.68,stone)):
        w.box(c, z, 7.81, d, h, color, d/2)


def broadway(m):
    w = m.wall(D, A)
    storefront(m, w)
    for floor, (z, h) in enumerate(((4.83,3.18),(9.12,2.59),(13.02,2.15))):
        for s in (1.34,3.91,6.48):
            w.panel(s, z, 1.55, h, "372a28")
            w.panel(s, z+.09, 1.33, h-.23, room_window("52626a", *w.pt(s,z+.5)), .07)
            w.box(s, z-.1, 1.67, .24, .12, stone, .1)
            w.box(s, z+h, 1.72, .21, .21, stone, .08)
            w.box(s, z+h+.2, 1.81, .28, .065, trim, .11)
            w.panel(s, z+h*.49, 1.42, .11, iron, .11)
            w.panel(s, z+.07, .043, h-.17, iron, .12)
            if m.detail:
                for delta in (-.708,.708):
                    w.box(s+delta, z, .085, .095, h, edge, .079)
                w.box(s, z+h-.11, 1.46, .085, .1, wood, .09)
                w.box(s, z+.02, 1.46, .14, .08, edge, .1)
    for z, h, d, color in ((15.84,.12,.18,edge),(15.96,.42,.15,iron),
                            (16.38,.14,.36,edge),(16.52,.17,.49,iron),(16.69,.07,.55,edge)):
        w.box(3.91,z,7.81,d,h,color,d/2)
    if m.detail:
        for i in range(26):
            w.box(.16+i*.3,16.23,.103,.17,.15,edge,.21)


def roofs(m):
    # Main clerestory, service strip and low coping.
    for y in (S+.1,N-.1):
        m.box(-7.6,y,16.29,14.12,.19,.38,stone, bottom=False)
    m.box(-14.53,-.06,16.29,.27,7.42,.47,iron, bottom=False)
    m.box(-7.45,.34,16.29,6.5,4.9,1.14,edge, bottom=False)
    m.box(-7.45,.34,17.43,6.74,5.14,.17,"bab6ab")
    for wall in (m.wall((-4.2,-2.11),(-4.2,2.79)),
                 m.wall((-10.7,2.79),(-10.7,-2.11)),
                 m.wall((-4.2,2.79),(-10.7,2.79)),m.wall((-10.7,-2.11),(-4.2,-2.11))):
        n = round(wall.length/.86)
        for i in range(n):
            wall.panel((i+.5)*wall.length/n,16.54,wall.length/n-.09,.65,glass("53636b"))
    for x,y,base in ((-9,-2.94,16.29),(-7.6,-2.94,16.29),(-2.2,2.38,16.29),
                     (14.18,1.96,9.4),(14.62,3.09,9.4)):
        m.box(x,y,base,1.14,.91,.76,"a39e92", bottom=False)
        m.column(x,y,base+.76,.33,.06,iron,8)
    # Timber deck with hipped shade and slatted screens.
    for y in (-3.86,3.72):
        m.box(1.47,y,12.5,4,.14,1.37,"885238")
        if m.detail:
            for j in range(7):
                m.box(1.47,y,12.56+j*.19,4,.164,.035,wood)
    for x in (.62,3.66):
        for y in (-.06,2.92):
            m.box(x,y,12.5,.13,.13,2.28,iron)
    m.prism(rectangle(2.14,1.43,3.55,3.5),14.78,15.54,metal("646c6f"),
            roof=rectangle(2.14,1.43,1.3,1.22))
    m.box(2.14,1.43,15.54,1.43,1.35,.12,edge)
    for x,y in ((.15,-2),(1.25,-3.43),(2.52,-3.43),(4.67,2.95)):
        m.box(x,y,12.5,.72,.68,.48,wood)
        m.column(x,y,12.98,.43,.6,"587344",7,upper=.29)
    rail = m.wall((3.31,S),(6.4,N))
    rail.box(4.2,13.5,8.35,.075,.09,iron)
    for i in range(16):
        rail.box(.1+i*.54,12.5,.05,.05,1,iron)
    # Long glazed roof light on the lower extension.
    def strip(a, b, inset):
        def corner(y, dx):
            return (6.57 + (y-S)*3.09/(N-S) + dx, y)
        return [corner(a,inset), corner(a,3.84-inset),
                corner(b,3.84-inset), corner(b,inset)]
    m.prism(strip(-3.66,3.55,0),9.4,9.71,edge)
    m.prism(strip(-3.56,3.45,.09),9.71,9.8,glass("799396"))
    for i in range(11):
        y = -3.55+.69*i
        m.prism(strip(y,y+.07,.06),9.8,9.87,"ccc7ba")


def build(m):
    p,q = (-.55,S),(-.55,N)
    r,t = (3.31,S),(6.4,N)
    # Exposed end walls only above each step.
    for a,b,c,d,h,low,cap in ((A,p,q,D,16.29,12.5,"bcb6a9"),
                               (p,r,t,q,12.5,9.4,"95664f"),
                               (r,B,C,t,9.4,0,"898680")):
        m.cap([a,b,c,d],h,cap)
        for v,u,z in ((a,b,0),(b,c,low),(c,d,0),(d,a,0 if a==A else h)):
            if z<h:
                m.quad((*v,z),(*u,z),(*u,h),(*v,h),brick("ad5845" if v==D else "905c4b"))
    back=m.wall(p,q)
    for s in (1.44,3.91,6.38):
        back.panel(s,12.53,1.43,2.9,iron)
        back.panel(s,12.71,1.24,2.55,room_window("48575c",*back.pt(s,12.71)),.07)
        if m.detail:
            for j in range(1,6):
                back.panel(s,12.71+j*.42,1.26,.045,iron,.105)
            for x in (-.32,0,.32):
                back.panel(s+x,12.71,.045,2.55,iron,.105)
    broadway(m)
    roofs(m)
