from art import brick, metal, glass, room_window

PLACE = dict(name="Port 10", at=[-74.00237792, 40.75071704], angle=-29,
             group="building", view=[5, 0, 21, 18.94, 58, -84],
             replace=[[0, 0, 3, 3]])

# NYC footprint in avenue coordinates. Split at the tower's back wall.
SE, NE = (14.927, -15.100), (15.370, 15.293)
S, N = (-2.10, -15.367), (-2.25, 15.229)
front = [S, (7.399, -15.159), SE, NE, (1.299, 15.182),
         (1.081, 15.181), (1.081, 15.185), N]
back = [(-15.088, -15.473), (-11.752, -15.476), (-4.537, -15.420),
        S, N, (-3.583, 15.246), (-15.058, 15.255)]
iron = brick("62606a")
trim = metal("a6aaae")
sash = metal("c3c7c5")
shadow = "34343d"
pitch = 2.81


def apartments(m, wall, bays, avenue):
    for i, (s, w) in enumerate(bays):
        end = i in (0, len(bays)-1)
        if end:
            wall.panel(s, 5.18, w+.15, 33.72, shadow)
        for j in range(12):
            z = 5.18+j*pitch
            sill, h = (.20, 2.41) if end else (.72, 1.85)
            color = ("647884", "8999a3", "788998", "536676", "a6afb4")[(i*7+j*j+j//3)%5]
            pane = room_window(color, *wall.pt(s, z+sill))
            wall.panel(s, z+sill, w, h, pane, .107)
            if end:
                wall.panel(s, z, w+.10, .23, trim, .14)
            if not m.detail:
                continue
            wall.panel(s, z+sill-.09, w+.18, h+.18, shadow, .065)
            for edge in (-1, 1):
                wall.panel(s+edge*w/2, z+sill, .066, h, sash, .155)
            panes = 3 if w > 2.5 else 2 if w > 1.3 else 1
            for k in range(1, panes):
                wall.panel(s+w*(k/panes-.5), z+sill, .065, h, sash, .16)
            wall.panel(s, z+sill+h-.04, w, .065, sash, .155)
            if end:
                wall.panel(s, z+.91, w, .085, sash, .16)
                wall.panel(s+(.79 if i else -.79), z+.22, 1.40, .65, "40414b", .144)
            else:
                wall.panel(s, z+.67, w+.13, .085, trim, .15)
                if w > 1.3:
                    for offset in ([-.81, .81] if w > 2.6 else [0]):
                        wall.panel(s+offset, z+.15, .94, .36, "303039", .07)
                        if avenue:
                            wall.panel(s+offset, z+.31, .92, .045, "555562", .115)


def shops(m, wall):
    for i,(s,w) in enumerate([(2.25,3.3),(7.7,5.45),(13.8,5.35),
                              (19.7,5.15),(26.42,6.55)]):
        wall.panel(s, .16, w, 4.43, shadow, .06)
        count = 4 if i else 3
        for k in range(count):
            t = s+w*((k+.5)/count-.5)
            wall.panel(t, .35, w/count-.12, 3.05, glass("415560"), .108)
            if m.detail:
                wall.panel(t, 3.48, w/count-.12, .87, glass("32414d"), .108)
                wall.panel(t-w/count/2, .16, .085, 4.4, trim, .165)
        if i in (2,3):
            wall.box(s, 3.63, w, .32, 1, "dbd6c8", .2)
            m.quad(wall.pt(s-w/2, 3.12, 1), wall.pt(s+w/2, 3.12, 1),
                   wall.pt(s+w/2, 3.67, .26), wall.pt(s-w/2, 3.67, .26), "454759")
            if m.detail:
                for k in range(14):
                    t = s+w*((k+.5)/14-.5)
                    m.quad(wall.pt(t-.08, 3.15, 1), wall.pt(t+.08, 3.15, 1),
                           wall.pt(t+.08, 3.70, .26), wall.pt(t-.08, 3.70, .26), "ede6d7")
    wall.box(26.42, 3.93, 7, 2.55, .18, trim, 1.22)
    for s in (24.9,27.94):
        wall.box(s, 0, .24, .42, 3.93, trim, .28)
        for t in (24,28.84):
            m.beam(wall.pt(s, 5.16, .15), wall.pt(t, 4.09, 2.37), .053, sash)
    for s in (25.74,27.10):
        wall.panel(s, .04, 1.23, 2.83, glass("263845"), .20)
        wall.panel(s+.34, .94, .06, .83, sash, .26)


def build(m):
    m.prism(back, 0, 5.2, iron, "79797a")
    m.prism(front, 0, 39.2, iron, "d6cfc1")
    east, west = m.wall(SE, NE), m.wall(N, S)
    shops(m, east)
    apartments(m, east, [(2.32,2.68),(6.31,1.92),(10.24,3.12),(13.85,1.92),
                         (17.43,1.92),(20.82,1.03),(24.41,1.92),(28.47,3.45)], True)
    apartments(m, west, [(2.05,2.7),(5.46,1.91),(9.2,2.35),(12.6,1.38),
                         (16.1,1.97),(20,2.45),(24,1.93),(28,2.85)], False)
    for wall in (east, west):
        for s in (8.16,12.13,15.67,19.22,22.52):
            wall.box(s, 5.2, .49, .21, 34.68, brick("706e77"), .055)
            wall.box(s, 39.88, .55, .28, .11, trim, .07)
        wall.box(wall.length/2, 38.89, wall.length, .36, .31, trim)
        wall.box(wall.length/2, 39.2, wall.length, .16, .94, metal("91979b"), -.21)
    for wall, base in [(m.wall(NE,N),0),(m.wall(S,SE),19.65)]:
        half = wall.length/2
        wall.box(half, 39.2, wall.length, .2, .94, trim, -.18)
        if m.detail:
            for j in range(13):
                z = 5.18+j*pitch
                if z > base:
                    wall.panel(half, z, wall.length, .084, "494950", .10)
            for s in (4.25,10.9):
                wall.panel(s, max(5.2,base), .09, 39-max(5.2,base), "4f4f59", .115)
    # Paired service volumes and roof terrace
    m.box(.29, 6.55, 39.2, 5.03, 8.1, 3.6, iron, top="aaa9a4", bottom=False)
    m.box(6.19, 6.60, 39.2, 6.77, 8.1, 8.8, brick("757078"), top="bec0bf", bottom=False)
    m.box(6.19, 6.6, 47.18, 6.91, 8.22, .32, trim)
    for x,y,w,d in [(11.8,-3.1,2.4,5.2),(4,-12,4.7,1.28),(.35,-10,1.48,3)]:
        m.box(x,y,39.2,w,d,.26,metal("858586"))
        for k in (-1,1):
            m.box(x+k*w*.23,y+k*d*.24,39.46,1,.96,.68,trim,top="53575a")
    for x,y in [(3,-4),(7,-7),(4,-8),(12,9)]:
        m.box(x,y,39.2,1.46,1.35,.63,"82614b",.27)
    if m.detail:
        for wall in (m.wall((9.58,2.55),(9.58,10.65)),m.wall((2.805,2.55),(9.575,2.55))):
            wall.panel(wall.length/2,43.6,4.52,2.78,shadow,.08)
            for j in range(9):
                wall.panel(wall.length/2,43.68+.31*j,4.52,.11,trim,.14)
        for j in range(7):
            m.box(6.19,3.34+j*1.08,47.98,6.27,.08,.02,trim)
    for x in (-12,-8,-4.5):
        for y in (-11,-6,-1,4):
            m.box(x,y,5.2,2.26,3.1,.31,"67676a")
            m.box(x,y,5.51,1.86,2.57,1.22,trim,top="787e80")
            if m.detail:
                for v in (-.6,.6):
                    m.column(x,y+v,6.73,.46,.09,shadow,8)
    for a,b in [(back[-1],back[0]), (N,back[-1])]:
        rim=m.wall(a,b)
        rim.box(rim.length/2,5.2,rim.length,.22,.56,iron,-.13)
