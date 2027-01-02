"""Spring Street frontage, rear light court and narrow return on Mercer."""
from art import brick, metal, glass, room_window

W = 14.78
C = W/2
PLACE = dict(name="109–111 Spring Street", group="building",
             at=[-73.999868213608, 40.723627997356], angle=-32.6897,
             view=[C, 1, 16, 20.38, 36, 23], frame=370, detail=52,
             replace=[[8.69, 17.09, 3, 3]])

russet = brick("ab6049")
common = brick("956350")
cream = "f3e6cd"
sand = "dcb68b"
iron = metal("383438")
bronze = metal("594a43")
roof = "d3cbc0"


def build(m):
    # The low roof fills the western rear notch only at shop level.
    plan = [(0, 0), (W, 0), (14.776, 23.716), (22.612, 23.716),
            (22.611, 31.391), (7.08, 31.391), (7.08, 25.28), (-.005, 25.28)]
    m.prism(plan, 0, 26.1, common, roof)
    m.prism([plan[-1], plan[-2], plan[-3], (-.006, 31.391)], 0, 6.6, common, "77716b")
    f = m.wall(*plan[:2])
    f.panel(C, 5.65, W, 19.8, russet, .022)
    f.panel(C, 0, W, 5.65, cream)
    # Paired shopfronts with transoms over the full triplets.
    bays = [C+x for x in (-5.69, -3.47, -1.25, 1.25, 3.47, 5.69)]
    for i, x in enumerate(bays):
        frame = "877769" if i < 3 else "3d3335"
        door = i in (1, 4)
        z = .52 if door else 1.19
        f.panel(x, z, 1.98, 5.22-z, frame, .07)
        f.panel(x, 4.03, 1.74, 1.03, glass("546368"), .1)
        pane = room_window("577079", x, 0, z)
        f.panel(x, z+.16, 1.73, 3.62-z, pane, .11)
        if door:
            f.box(x, z, .09, .1, 3.33, frame, .14)
            for k in range(3):
                f.box(x, 0, 1.99, .29, .18*(3-k), iron, .16+.29*k)
            if m.detail:
                for sign in (-1, 1):
                    a = x+sign*.94
                    f.box(x+sign*.15, 1.58, .04, .08, .48, sand, .19)
                    f.box(a, .14, .05, .05, 1.01, iron, .76)
                    m.wire((a, -.76, 1.15), (a, 0, 1.55), .035, iron)
        else:
            f.box(x, 1.05, 2, .28, .14, cream, .15)
    for i, x in enumerate((.34, C-4.58, C-2.36, C, C+2.36, C+4.58, W-.34)):
        w = .62 if i % 3 == 0 else .25
        f.box(x, 0, w, .34, 5.26, cream, .19)
        f.box(x, 4.91, w+.14, .46, .37, cream, .21)
        f.box(x, 0, w+.05, .41, 1.03, "dfd1bc", .2)
        if m.detail:
            for a in (-.22, .22):
                f.box(x+a*w, 1.18, .049, .09, 3.51, "ffefd6", .37)
            f.box(x, 1.03, w+.08, .48, .13, cream, .2)
    f.box(C, 5.28, W, .62, .37, cream, .26)
    f.box(C, 5.65, W, .51, .15, bronze, .24)

    for row, (z, h) in enumerate(((6.35, 3.32), (11, 3.12), (15.52, 3), (19.93, 2.81))):
        for x in (.31, C, W-.31):
            f.box(x, z-.49, .55, .21, h+.92, russet, .1)
            if m.detail:
                t = z+h+.39
                m.quad(f.pt(x, t-.16, .23), f.pt(x+.15, t, .23),
                       f.pt(x, t+.16, .23), f.pt(x-.15, t, .23), bronze)
        for x in bays:
            f.panel(x, z, 1.8, h, bronze, .067)
            f.panel(x, z+.1, 1.6, h-.2, room_window("617985", x, 0, z), .096)
            f.panel(x, z+h*.48, 1.76, .092, iron, .126)
            if m.detail:
                for dx in (-.28, .28):
                    f.panel(x+dx, z+.09, .039, h-.18, bronze, .149)
                f.panel(x, z+h*.76, 1.6, .043, bronze, .135)
                for dx in (-.93, .93):
                    f.box(x+dx, z, .13, .24, h, russet, .125)
                    for y in (z, z+h-.24):
                        f.box(x+dx, y, .245, .34, .24, sand, .145)
                    f.box(x+dx, z+h*.5, .15, .29, .075, sand, .14)
        for x in (C-3.47, C+3.47):
            f.box(x, z-.16, 6.55, .35, .16, sand, .15)
            f.box(x, z+h, 6.57, .37, .23, sand, .16)
        # Cast iron landings, returns, diagonal stair and hanging ladder.
        f.box(C, z-.2, 5.38, 1.26, .16, iron, .61)
        f.box(C, z+.85, 5.38, .079, .086, iron, 1.2)
        for k in range(9):
            f.box(C-2.65+k*.6625, z-.04, .055, .055, .89, iron, 1.2)
        for side in (-2.65, 2.65):
            f.box(C+side, z+.85, .07, 1.16, .086, iron, .58)
            m.wire((C+side, 0, z-.91), (C+side, -1.15, z-.15), .042, iron)
        if m.detail:
            for k in range(24):
                m.wire((C-2.55+k*.22, -1.2, z-.05), (C-2.55+k*.22, -1.2, z+.86), .017, iron)
        if row < 3:
            rise = (4.65, 4.52, 4.41)[row]
            for dx in (-.34, .34):
                m.wire((C+dx, -.81, z-.08), (C+1.71+dx, -.81, z+rise-.12), .057, iron)
            for k in range(13 if m.detail else 0):
                f.box(C+1.71*k/13, z+rise*k/13, .71, .22, .052, iron, .81)
    for x in (C+1.12, C+1.67):
        f.box(x, 5.61, .055, .055, 2.48, iron, 1.26)
    for k in range(8):
        f.box(C+1.395, 5.74+k*.31, .55, .05, .047, iron, 1.26)

    # Slotted frieze under a deep bracketed cornice.
    f.box(C, 23.67, W, .36, .13, sand, .16)
    f.box(C, 23.8, W, .35, 1.54, russet, .15)
    for x in (.23, 2.82, 5.03, C-.14, C+.14, W-5.03, W-2.82, W-.23):
        f.box(x, 23.85, .205, .68, 1.49, bronze, .33)
        if m.detail:
            f.box(x, 24.59, .225, .88, .7, bronze, .47)
            f.box(x, 24.43, .24, .76, .16, sand, .39)
    if m.detail:
        for x in bays:
            for k in range(11):
                f.panel(x+(k-5)*.16, 24, .076, .48, bronze, .355)
    f.box(C, 25.34, W, 1.03, .57, bronze, .48)
    f.box(C, 25.91, W, 1.15, .19, metal("897868"), .52)
    returns(m, plan)
    rooftop(m)


def returns(m, p):
    # The Mercer end has its own narrow shop. Plain yard windows on the flank.
    g = m.wall(p[3], p[4])
    d = g.length/2
    g.panel(d, 0, g.length, 5.6, bronze)
    for i in range(3):
        x = d+2.31*(i-1)
        g.panel(x, .42, 2, 4.6, glass("53646c"), .08)
        g.box(x, 3.69, 2.12, .15, .16, iron, .11)
        if i == 1:
            g.box(x, 0, .12, .15, 3.69, iron, .11)
    for z in (5.6, 25.4):
        g.box(d, z, g.length, .64, .48, bronze, .3)
    for wall, count, start, spacing, first in (
            (g, 3, d-2.31, 2.31, 0), (m.wall(p[1], p[2]), 7, 2.05, 3.21, 1),
            (m.wall(p[2], p[3]), 3, 1.32, 2.55, 2),
            (m.wall(p[6], p[7]), 3, 1.2, 2.32, 0),
            (m.wall(p[5], p[6]), 2, 1.62, 2.96, 0)):
        for z in (6.92, 11.19, 15.62, 20.1)[first:]:
            for j in range(count):
                x = start+j*spacing
                w = 1.55 if wall is g else 1.18
                wall.panel(x, z, w, 2.63, room_window("526672", *wall.pt(x, z)))
                wall.panel(x, z+1.31, w, .084, bronze, .061)
                if m.detail or wall is g:
                    wall.box(x, z-.13, w+.32, .24, .13, sand, .095)
                    wall.box(x, z+2.63, w+.36, .25, .21, sand, .1)
                if m.detail:
                    wall.panel(x, z, .067, 2.63, bronze, .081)


def rooftop(m):
    # Low curbs and ridge glazing on the white membrane.
    m.box(11.18, 16.1, 26.1, 4.63, 3.21, .29, bronze)
    for side in (-1, 1):
        a, b = (8.92, 13.44) if side < 0 else (13.44, 8.92)
        y = 16.1+side*1.55
        m.quad((a, y, 26.39), (b, y, 26.39), (b, 16.1, 27.09),
               (a, 16.1, 27.09), glass("70909a"))
        m.tri((a, y, 26.39), (a, 16.1, 27.09), (a, 32.2-y, 26.39), bronze)
        if m.detail:
            for k in range(9):
                x = 8.92+k*.565
                m.wire((x, y, 26.4), (x, 16.1, 27.1), .039, cream)
    m.box(16.49, 25.41, 26.1, 9.14, 3.34, 4.19, brick("795749"))
    m.box(16.49, 25.41, 30.29, 9.28, 3.49, .21, "514c49")
    for k in range(6):
        x = 12.8+1.46*k
        m.box(x, 23.71, 26.6, 1.27, .11, 3.19, glass("405865"))
    for x, y in ((1.02, 21.2), (1.02, 23.4), (13.4, 29.58)):
        m.box(x, y, 26.1, 1.26, 1.69, .77, "a0988c")
        if m.detail:
            m.column(x, y, 26.87, .49, .09, iron, 10)
            m.column(x, y, 26.96, .23, .08, roof, 8)
    for x in (.13, W-.14):
        m.box(x, 11.8, 26.1, .24, 23.4, .26, "b2a08d")
