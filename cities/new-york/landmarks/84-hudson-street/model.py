"""90 Hudson • banded brick loft at Leonard."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="90 Hudson Street", at=[-74.00849597, 40.71870381],
             angle=0, group="building", view=[-3, 1, 13, 19.65, 46, 101],
             frame=370, detail=52, replace=[[0, 0, 4, 4]])

PLAN = [(-9.78, 21.42), (-14.46, -13.81), (6.49, -17.64),
        (11.13, -6.63), (11.67, -6.86), (14.02, -1.29),
        (16.98, -2.54), (20.5, 3.37)]
IRON = metal("303337")
RUST = metal("793d33")
STONE = "e3cfaf"
RED = brick("b35a43")
SILLS = (4.94, 8.38, 12.04, 15.46, 19.14, 22.43)


def escape(m, w, x):
    def rod(a, b, r=.035):
        m.wire(w.pt(*a), w.pt(*b), r, "713831")

    for j, sill in enumerate(SILLS):
        z = sill - .26
        w.box(x, z-.13, 5.65, 1.19, .13, RUST, .57)
        for d in (-2.78, 2.78):
            rod((x+d, z+.95, .02), (x+d, z+.95, 1.14))
            rod((x+d, z-.95, 0), (x+d, z, 1.14), .052)
        rod((x-2.78, z+.95, 1.14), (x+2.78, z+.95, 1.14), .05)
        count = 20 if m.detail else 5
        for i in range(count+1):
            s = x-2.78+5.56*i/count
            rod((s, z-.05, 1.14), (s, z+.95, 1.14), .025)
        if j:
            low = SILLS[j-1]-.26
            for dx in (-.37, .37):
                rod((x-1+dx, low, .89), (x+1+dx, z, .89), .06)
            for i in range(1, 10):
                s, t = x-1+.2*i, low+(z-low)*i/10
                rod((s-.37, t, .89), (s+.37, t, .89), .04)


def arcade(m, w, x, z, width, pane):
    r = width/2
    spring = z+2.21-r
    n = 10 if m.detail else 5
    w.arch(x, z-.09, width+.18, 2.39, IRON, .095, n)
    w.arch(x, z, width, 2.21, pane, .135, n)
    for inner, outer, out, tint in [(.09, .39, .12, "8a4031"),
                                     (.12, .31, .18, "cc7658")]:
        if not m.detail and inner > .1:
            continue

        def point(i, delta):
            theta = i*pi/n
            return w.pt(x+(r+delta)*cos(theta), spring+(r+delta)*sin(theta), out)

        for i in range(n):
            m.quad(point(i, inner), point(i, outer), point(i+1, outer),
                   point(i+1, inner), tint)
        for side in (-1, 1):
            w.panel(x+side*(r+(inner+outer)/2), z, outer-inner,
                    spring-z, tint, out)


def frontage(m, w, hudson):
    length = w.length
    # Work from the sharp corner outward on either street.
    def along(s):
        return s if hudson else length-s

    end = length if hudson else 22.7
    pitch = (end-.94)/(11 if hudson else 7)
    bays = [(.47+(i+.5)*pitch, 1.94) for i in range(11 if hudson else 7)]
    if not hudson:
        bays += [(end+(i+.5)*(length-end)/5, 1.23) for i in range(5)]
    for z, height, depth, color in [(3.73, .51, .29, IRON), (4.24, .14, .46, IRON),
                                     (11.19, .27, .29, "863f30"),
                                     (11.46, .14, .43, STONE),
                                     (18.25, .32, .38, "773a2c"),
                                     (18.57, .13, .55, STONE),
                                     (25.22, .19, .39, "8d4232"),
                                     (25.41, .12, .45, STONE)]:
        w.box(length/2, z, length, depth, height, color, depth*.39)
    for z, h in [(0, .35), (1.05, .2), (2.91, .2), (4.39, .14), (7.28, .27),
                 (8.32, .18), (10.15, .16), (11.83, .23), (14.39, .26),
                 (15.41, .17), (17.24, .15), (21.45, .26), (22.37, .16)]:
        stop = length if z < 4.5 else end
        w.panel(along(stop/2), z, stop, h, STONE, .045)

    for i, (s, wide) in enumerate(bays):
        x = along(s)
        slim = wide < 1.5
        w.panel(x, .13, wide+.22, 3.59, IRON, .105)
        w.panel(x, .39, wide-.08, 3.13, glass("364755"), .15)
        w.panel(x, 2.81, wide, .12, IRON, .19)
        if m.detail:
            w.panel(x, .38, .085, 2.43, IRON, .2)
            w.box(x, 3.37, wide+.19, .33, .26, IRON, .17)
            if not slim:
                for k in range(8):
                    w.panel(x+(k-3.5)*.24, 4.54, .23, .29,
                            "713e34" if k%2 else "904939", .08)

        for j, z in enumerate(SILLS):
            pane = room_window(("506473", "394e5c", "4c5963")[(i+2*j)%3],
                               *w.pt(x, z))
            if j == 5 and not slim:
                arcade(m, w, x, z, wide, pane)
            else:
                w.panel(x, z-.08, wide+.19, 2.42, IRON, .095)
                w.panel(x, z, wide, 2.24, pane, .135)
            if m.detail:
                w.panel(x, z, .082, 2.21, IRON, .171)
                w.panel(x, z+1.64, wide if j < 5 else wide*.88, .09, IRON, .185)
                w.box(x, z-.12, wide+.15, .24, .12, STONE, .12)
                if i and j in (1, 3) and not slim:
                    c = along(s-pitch/2)
                    w.panel(c, z+1.94, .38, .38, "803828", .085)
                    w.panel(c, z+2.02, .22, .22, "d17d5a", .129)
                if (i*7+3*j)%11 in (2, 3) and j < 5:
                    w.box(x+.23, z+1.6, .74, .52, .58, "9c9787", .33)
                    w.panel(x+.23, z+1.68, .57, .4, "454542", .6)
    escape(m, w, along((9 if hudson else 4)*pitch+.47))


def roof(m):
    # Roof polygons are supplied clockwise or counterclockwise in tile space.
    housings = [
        (28.3, [(3.61,-10.99),(-2.64,-8.92),(-3.76,-12.24),(2.49,-14.36)]),
        (28.2, [(-3.01,-4.92),(-6.08,-3.86),(-7.26,-7.36),(-4.2,-8.36)]),
        (28.1, [(2.8,-.42),(-1.33,1.64),(-2.64,-1.05),(1.42,-3.17)]),
        (29.8, [(-.95,2.39),(-4.89,4.39),(-6.64,.89),(-2.64,-1.05)]),
        (28.1, [(11.49,3.95),(5.17,7.14),(3.67,4.14),(9.99,1.01)]),
        (28.3, [(-2.08,11.08),(-5.39,12.7),(-6.89,9.7),(-3.58,8.08)])]
    for deck in [[(-9.3,17.1),(-10.6,5),(-5,3.1),(1,11.4)],
                 [(2,10.9),(-1,5.1),(12,-.65),(15.6,5.2)]]:
        m.prism(deck, 25.6, 25.68, "bb8163")
    # Low screens and railings separate the paved roof gardens.
    for a,b in [((-9.7,18),(-10.95,5)), ((-9.7,18),(14.8,4)),
                ((-10.95,5),(-6.5,3.6)), ((.6,11.7),(-2.1,6))]:
        w = m.wall(a,b)
        n = int(w.length/1.6)+1
        for i in range(n+1):
            m.wire(w.pt(i*w.length/n,25.57), w.pt(i*w.length/n,26.74), .04, "524640")
        for z in (26.22,26.74):
            m.wire(w.pt(0,z), w.pt(w.length,z), .04, "524640")
    if m.detail:
        for x,y in [(-10,-6),(-9,-6.2),(4,-3),(5,-3.2),(-10,12)]:
            m.column(x,y,25.58,.19,.91,"817a72",8)
            m.column(x,y,26.49,.29,.14,"bab3a9",8)
        for x,y in [(-8,15),(-7,14.4),(-6,14.1),(2.4,5.4),(3.4,4.8)]:
            m.box(x,y,25.64,.66,1.54,.39,"a3907e",-.52,top="dfc5a0")
    for i, (z, points) in enumerate(housings):
        ring = [(x-.13, y+.92) for x,y in points]
        m.prism(ring, 25.58, z, "80746a", "cdc7b7")
        face = m.wall(*ring[:2])
        if i in (0, 1, 4):
            for s in ([1.55] if i == 1 else [1.6, 4.65]):
                face.box(s, z, 1.38, 1.46, .21, "716f69", -1.56)
                face.box(s, z+.21, 1.14, 1.19, .13, glass("96acaf"), -1.56)
        if m.detail:
            face.panel(face.length*.5, 26.02, 1.31, 1.31, "474e4e", .05)
            for k in range(6):
                face.panel(face.length*.5, 26.08+k*.21, 1.33, .07, "97998e", .09)
    for x, y in [(-8.9,7),(-8.3,6),(-7.7,5),(1,8),(2,8),(12,3),(13,3)]:
        m.box(x,y,25.59,.86,.86,.54,"774534")
        m.column(x,y,26.1,.59,.88,"596336",6,.35)


def build(m):
    walls = m.walls(PLAN)
    m.cap(PLAN, 25.6, "615a57")
    for i,w in enumerate(walls):
        color = RED if i in (0,7) else "bfb6a9" if i == 1 else brick("865747")
        w.panel(w.length/2, 0, w.length, 25.6, color, 0)
        w.box(w.length/2, 25.58, w.length, .25, .5, color, -.12, "d3c1aa")
        if i in (0,7):
            frontage(m, w, i == 0)
        elif i in (1,2,4):
            for s in {1:[4.7,10,15.3], 2:[2,5.4,8.8], 4:[2,4.4]}[i]:
                for j,z in enumerate(SILLS):
                    if i == 1 and j < 2:
                        continue
                    w.panel(s, z, 1.44, 2.16, "443b35", .055)
                    w.panel(s, z+.1, 1.21, 1.92, room_window("45535a", *w.pt(s,z)), .1)
                    if m.detail:
                        w.panel(s, z+1.32, 1.23, .09, IRON, .14)
    w = walls[0]
    w.box(13.01, .01, 6.35, 1.29, .3, IRON, .64)
    w.box(13.01, .01, 6.35, .36, .15, IRON, 1.47)
    for x in (13.5,15.7):
        for d in (.1,1.26):
            m.wire(w.pt(x,.3,d), w.pt(x,1.3,d), .045, "302e2b")
        m.wire(w.pt(x,1.3,.1), w.pt(x,1.3,1.26), .045, "302e2b")
    # Residential canopy runs across the sidewalk on two slim posts.
    x = 17.3
    w.box(x, 3.01, 2.97, 4.04, .39, IRON, 2)
    for s in (x-1.39, x+1.39):
        w.box(s, 0, .098, .098, 3.04, IRON, 3.84)
    roof(m)
