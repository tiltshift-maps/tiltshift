"""Westside Tavern and the four flats above it, viewed across West 23rd."""
from art import brick, metal, glass, room_window, lit, window

PLACE = dict(name="360 West 23rd Street", group="building",
             at=[-74.00098011, 40.74606512], angle=-28.31,
             view=[0, 8, 9, 19.92, 57, -120], detail=48,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-3.29, .75, .62, 22.58]])

# Front is local north. The light court bites into the east wall.
W, E, R = -3.602, 4.345, 2.668
F, J, B = 12.744, -.739, -14.342
PLAN = [(W, B), (R, B), (R, J), (E, J), (E, F), (W, F)]
IRON = metal("323136")
PALE = "f2e2c6"
GOLD = metal("c59b56")


def build(m):
    for a, b in zip(PLAN, PLAN[1:] + PLAN[:1]):
        paint = brick("ebd9b8") if a == (E, F) else brick("ac7760")
        m.quad((*a, 0), (*b, 0), (*b, 18.49), (*a, 18.49), paint)
    m.cap(PLAN, 18.49, "d9d6cd")
    front = m.wall((E, F), (W, F))
    back = m.wall((W, B), (R, B))
    court = m.wall((R, B), (R, J))
    for level, z in enumerate((4.62, 8.24, 11.73, 15.14)):
        for i, s in enumerate((1.47, 3.96, 6.45)):
            h = (2.39, 2.16, 2.04, 1.92)[level]
            sash(m, front, s, z, 1.36, h, True)
            if m.detail and (level, i) in ((0, 0), (2, 2)):
                front.box(s, z+.07, .78, .41, .44, "a89f8e", .21)
                for k in range(4):
                    front.panel(s, z+.14+k*.078, .62, .035, IRON, .43)
    for z in (1.14, 4.8, 8.34, 11.83, 15.22):
        for s in (1.05, 3.13, 5.21):
            sash(m, back, s, z, 1.15, 1.86)
        for s in (1.62, 4.1, 8.6, 11.85):
            sash(m, court, s, z, .92, 1.74)
    tavern(m, front)
    crown(m, front)


def sash(m, wall, s, z, w, h, street=False):
    pane = room_window("465566" if street else "53616a", *wall.pt(s, z))
    wall.panel(s, z, w, h, "382e2b", .028)
    wall.panel(s, z+.085, w-.17, h-.17, pane, .052)
    if street or m.detail:
        wall.panel(s, z+h*.49, w-.12, .075, IRON, .077)
        wall.box(s, z-.12, w+.21, .24, .12, PALE if street else "cfb193", .076)
    if street:
        wall.box(s, z+h, w+.32, .175, .19, "dcc7a6", .053)
        if m.detail:
            wall.box(s, z+h+.19, w+.42, .24, .07, PALE, .09)
            for side in (-1, 1):
                wall.panel(s+side*(w/2-.044), z, .055, h, "665447", .07)


def tavern(m, f):
    # Dark shop with two folding window groups and a separate house entrance.
    f.box(3.025, 0, 6.01, .22, 3.29, "2c2325", .08)
    for mid in (1.23, 4.82):
        f.panel(mid, .8, 1.89, 2.27, glass("39444b"), .214)
        for j in range(4):
            x = mid + (j-1.5)*.62
            f.box(x, .76, .083, .105, 2.37, IRON, .23)
            if m.detail:
                f.panel(x, .8, .032, 2.25, GOLD, .293)
        if m.detail:
            f.panel(mid, .13, 1.93, .53, GOLD, .212)
            f.panel(mid, .17, 1.85, .45, "392f2b", .234)
    for mid, width, light in ((3.03, 1.19, window("624331")), (6.99, 1.46, glass("38404a"))):
        out = .22 if mid < 6 else .07
        f.box(mid, 0, width+.22, out+.05, 3.26, IRON, (out-.05)/2)
        f.panel(mid, .37, width-.18, 2.14, light, out+.026)
        f.panel(mid, 2.68, width-.13, .43, glass("665443"), out+.026)
        for side in (-1, 1):
            f.panel(mid+side*width*.5, .04, .044, 3.16, GOLD, out+.03)
        if m.detail:
            f.box(mid+.35, .94, .05, .1, .43, GOLD, out+.055)
    f.box(6.99, 3.26, 1.86, .41, .19, "bfa888", .16)
    f.box(3.025, 3.29, 6.04, .46, .91, IRON, .185)
    f.box(3.03, 4.2, 6.06, .56, .1, "211e20", .23)
    f.panel(3.025, 3.37, 5.87, .045, GOLD, .44)
    if m.detail:
        for x in (.62, 1.87, 3.12, 4.37, 5.62):
            f.box(x, 4.18, .055, .45, .055, IRON, .578)
            f.box(x, 4.08, .23, .21, .11, IRON, .78)
            f.box(x, 4.046, .17, .14, .034, lit("ffca7e"), .78)
    # The projecting blue blade is deliberately blank.
    f.box(2.72, 4.38, .34, .91, 2.66, IRON, .42)
    for side in (-1, 1):
        f.box(2.72+side*.18, 4.56, .034, .65, 2.29, lit("477eff"), .46)


def crown(m, f):
    for z, depth, h, paint in ((17.57, .21, .13, "c0a786"),
                               (17.7, .29, .45, "dcc7a9"),
                               (18.15, .48, .16, PALE),
                               (18.31, .58, .18, "d0ba9c")):
        f.box(3.97, z, 7.93, depth, h, paint, depth/2-.03)
    if m.detail:
        for i in range(21):
            f.box(.26+i*.37, 17.88, .155, .19, .27, PALE, .289)
    for a, b in zip(PLAN, PLAN[1:] + PLAN[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 18.49, wall.length, .18, .29, "bcb2a2", -.09)
    # Low curb with a dark skylight, hatch and small capped masonry flues.
    m.box(-2.46, 6.51, 18.49, 1.35, 2.51, .29, metal("948a7e"))
    m.box(-2.46, 6.51, 18.78, 1.14, 2.32, .12, glass("5a6265"))
    if m.detail:
        for y in (5.82, 6.51, 7.2):
            m.box(-2.46, y, 18.9, 1.16, .054, .048, "cecbc0")
    m.box(-1.78, -2.25, 18.49, 1.45, 1.76, .25, "bbb4aa")
    m.box(-1.78, -2.25, 18.74, 1.52, 1.83, .11, "ece7db")
    for x, y, h in ((3.74, 9.1, .94), (2.1, -6.1, .86), (-2.96, -12.45, 1.23)):
        m.box(x, y, 18.49, .69, 1.21, h, brick("aa7c66"))
        m.box(x, y, 18.49+h, .8, 1.32, .14, "c7b99e")
        for dy in (-.29, .29):
            m.column(x, y+dy, 18.63+h, .17, .28, metal("675950"), 8)
