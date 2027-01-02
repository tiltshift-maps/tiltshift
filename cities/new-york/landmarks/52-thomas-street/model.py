"""Church Street blockfront between Duane and Thomas. Coordinates in the block grid."""
from math import ceil
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="52 Thomas Street", group="building", at=[-74.00708915, 40.71638818],
             angle=-30.859, replace=[[0, 0, 3, 4]], frame=340, view=[3, -4, 13, 18.95, 43, 10])

W, E, D, T = -7.165, 7.725, -26.80, 26.80
BUFF = brick("cfb991")
STONE = ashlar("c5b49e")
LIGHT = "e2d2b8"
TRIM = "aa9277"
IRON = metal("423e39")
RAIL = metal("d6d4c8")


def sash(m, wall, s, z, w, h, paired=False, framed=False):
    assert w > .32 and h > .35
    pane = room_window("506475", *wall.pt(s, z))
    if framed:
        wall.panel(s, z-.10, w+.41, h+.33, TRIM, .03)
        wall.panel(s, z-.07, w+.29, h+.23, LIGHT, .05)
    wall.panel(s, z, w, h, IRON, .075)
    wall.panel(s, z+.095, w-.20, h-.19, pane, .10)
    if paired:
        wall.panel(s, z+.05, .095, h-.10, IRON, .13)
    if m.detail:
        wall.panel(s, z+h*.48, w-.09, .075, IRON, .15)
        wall.box(s, z-.12, w+.16, .23, .12, STONE, .09)
        for side in (-1, 1):
            wall.box(s+side*(w/2+.045), z, .09, .155, h,
                     LIGHT if framed else "b39b7d", .06)
        if framed:
            wall.box(s, z+h+.10, w+.43, .22, .12, LIGHT, .09)


def shop(m, wall, s, w, entry=False):
    assert w > 1.3
    sill = .08 if entry else .66
    wall.panel(s, sill, w, 4.3-sill, IRON, .04)
    wall.panel(s, sill+.09, w-.27, 3.82-sill, glass("354451"), .075)
    if entry or m.detail:
        wall.panel(s, sill, .10, 3.9-sill, IRON, .11)
        wall.panel(s, 3.02, w, .115, IRON, .13)
    if entry:
        for side in (-1, 1):
            wall.box(s+side*(w/2+.13), 0, .26, .30, 4.38, STONE, .13)
            if m.detail:
                wall.box(s+side*.16, 1.08, .055, .07, .64, metal("be9c65"), .14)
            a = s+side*w*.44
            m.wire(wall.pt(a, 5.82), wall.pt(a, 4.55, 1.67), .041, IRON)
        wall.box(s, 4.38, w+.74, 1.88, .21, metal("8d795c"), .91)
    else:
        a, b = s-w/2, s+w/2
        fabric = "303336"
        m.quad(wall.pt(a, 3.35, 1), wall.pt(b, 3.35, 1),
               wall.pt(b, 4.04), wall.pt(a, 4.04), fabric)
        wall.panel(s, 3.15, w, .20, fabric, 1)
        if m.detail:
            for j in range(3):
                wall.panel(s, 4.04+.09*j, w-.08, .035, "625950", .09)


def classical(m, wall, count):
    length = wall.length
    for z, h, depth, paint in [(5.11,.27,.24,TRIM), (5.38,.18,.36,LIGHT),
                                (17.02,.17,.17,TRIM), (17.19,.19,.31,LIGHT),
                                (20.26,.74,.14,STONE), (21,.20,.32,TRIM),
                                (21.2,.25,.51,LIGHT), (22.17,.13,.20,LIGHT)]:
        wall.box(length/2, z, length, depth+.02, h, paint, depth/2-.01)
    for i in range(count):
        s = (i+.5)*length/count
        for j, (z,h) in enumerate([(5.68,3.02),(9.82,2.71),(13.78,2.46),(17.52,2.48)]):
            sash(m, wall, s, z, 1.38, h, framed=j==3)
        if m.detail:
            # Simplified circular bosses and the rhythmic shadows below the cornice.
            m.beam(wall.pt(s,20.63,.12), wall.pt(s,20.63,.205), .174, TRIM, 8)
            m.beam(wall.pt(s,20.63,.205), wall.pt(s,20.63,.24), .104, LIGHT, 8)
            for k in range(5):
                wall.box(s+(k-2)*.44, 20.93, .17, .29, .18, STONE, .22)


def penthouse(m):
    # The lower terrace wraps around a chamfer at the Duane end.
    lower = [(W,D),(-.43,D),(-.43,-23.22),(1.66,-23.22),(4.41,-20.76),
             (4.41,3.26),(4.91,3.26),(4.91,19.59),(4.08,19.59),
             (4.08,21.46),(.06,21.46),(.06,23.07),(-5.09,23.07),(-5.09,T),(W,T)]
    upper = [(W,-15.5),(-6.61,-15.5),(-6.61,-14.59),(-3.74,-14.59),
             (-3.74,-11.72),(-1.37,-11.72),(-1.37,-5.71),(.13,-5.71),
             (.13,5.66),(-.46,5.66),(-.46,8.34),(-5.61,8.34),(-5.61,11.72),(W,11.72)]
    for ring,z in [(lower,22.3),(upper,25.6)]:
        m.prism(ring,z,z+3.3, "b7a68c", cap="736f69" if ring is lower else "918d85")
        for a,b in zip(ring,ring[1:]):
            wall=m.wall(a,b)
            if wall.length < 1.55 or a[1]==b[1] and a[1] in (D,T):
                continue
            n=ceil(wall.length/2.25)
            pitch=(wall.length-.26)/n
            assert pitch>.45
            for i in range(n):
                s=.13+(i+.5)*pitch
                wall.panel(s,z+.19,pitch-.075,2.65,room_window("66818b",*wall.pt(s,z)),.04)
                if m.detail:
                    wall.panel(s,z+2.32,pitch-.075,.055,RAIL,.07)
            if ring is lower:
                m.quad(wall.pt(0,z+2.85,.06),wall.pt(wall.length,z+2.85,.06),
                       wall.pt(wall.length,z+3.34,-.78),wall.pt(0,z+3.34,-.78),glass("90abb3"))
                for i in range(n+1):
                    s=i*wall.length/n
                    m.wire(wall.pt(s,z+2.85,.06),wall.pt(s,z+3.34,-.78),.04,RAIL)
    for y in [-18.6,15.1]:
        m.box(-3.18,y,25.6,5.32,6.4,.09,"ceb590")
        if m.detail:
            for j in range(10):
                m.box(-3.18,y-2.8+j*.61,25.69,5.2,.03,.025,"aa8e72")
    for x,y,n,z in [(-6.42,-21,4,25.6),(-6.42,13,5,25.6),(-5.86,-12,9,28.9),
                    (-4.36,-9,6,28.9),(-1.03,-4.6,8,28.9)]:
        for i in range(n):
            cy=y+1.22*i
            m.box(x,cy,z,.89,.95,.79,"c1bfb7",top="e7e3db")
            m.column(x,cy,z+.79,.34,.065 if m.detail else .09,IRON,8 if m.detail else 5)
            if m.detail:
                m.column(x,cy,z+.855,.11,.025,RAIL,6)
    for y in (-8.2,7.65):
        m.box(2.49,y,25.6,1.54,6.7,.24,"bdb9ac",top=glass("adc4c8"))
        if m.detail:
            for j in range(8):
                m.box(2.49,y-3.15+.9*j,25.84,1.54,.06,.05,RAIL)
    for a,b in [((7.43,D+.25),(7.43,T-.25)),((-.25,D+.25),(7.43,D+.25)),
                ((7.43,T-.25),(-4.85,T-.25))]:
        wall=m.wall(a,b)
        n=ceil(wall.length/2)
        for i in range(n+1):
            s=wall.length*i/n
            m.wire(wall.pt(s,22.3),wall.pt(s,23.34),.035,RAIL)
        for z in (22.68,23.01,23.34):
            m.wire(wall.pt(0,z),wall.pt(wall.length,z),.033,RAIL)


def build(m):
    outline=[(W,D),(E,D),(E,T),(W,T)]
    m.prism(outline,0,5.11,STONE,cap=False)
    m.prism(outline,5.11,22.3,BUFF,cap="897e70")
    old = m.wall((E,-19.25),(E,T))
    north = m.wall((E,T),(W,T))
    classical(m,old,16)
    classical(m,north,6)
    for i in range(8):
        shop(m,old,(i+.5)*old.length/8,4.38,i==4)
    shop(m,north,4.15,6.44)
    shop(m,north,10.72,3.56,True)
    north.panel(13.62,1.23,1.52,2.87,glass("445561"),.055)

    # The later infill has paired factory windows and a taller Duane screen.
    corner=m.wall((E,D),(E,-19.25))
    south=m.wall((W,D),(E,D))
    red=brick("a3614f")
    south.panel(7.445,4.8,14.89,17.5,red,.025)
    south.box(7.445,22.3,14.89,.31,2.97,red,-.12)
    south.box(7.445,25.27,14.89,.37,.13,"86554a",-.12)
    shop(m,corner,3.76,5.83)
    corner.box(3.775,5.12,7.55,.31,.36,STONE,.13)
    for i in range(2):
        shop(m,south,3.72+7.45*i,5.57)
        for j in range(4):
            sash(m,corner,1.94+i*3.65,5.9+3.94*j,2.52,3.04-.25*j,True)
            for k in range(3):
                s=1.76+i*7.45+k*1.97
                sash(m,south,s,5.63+4*j,1.46,2.8-.14*j)
                if j==3:
                    south.panel(s,22.91,1.28,1.62,glass("394348"),.085)
    penthouse(m)
