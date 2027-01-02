"""Corner shop and two loft floors below the screened roof terrace."""
from art import brick, glass, metal, room_window

PLACE = dict(name="119–121 University Place", at=[-73.99196693, 40.73459758],
             angle=-29.775689, group="building", view=[-1.8, -2.6, 6.9, 20.1, 40, 56],
             detail=52, replace=[[0, 0, 1.4, 1.4]])

X, Y = 5.6368, 8.14725
plan = [(-5.63648, -Y), (5.63708, -Y), (5.63612, Y), (-5.63745, Y)]
iron = metal("303139")
edge = metal("59483e")
clay = brick("b56549")
sill = "875341"


def elevation(m, wall, university):
    length = wall.length
    bays = 8 if university else 6
    step = length / bays
    for i in range(bays):
        s = step * (i + .5)
        for floor, (z, h) in enumerate(((4.52, 2.42), (8.05, 2.08))):
            width = .99 if university else .89
            pane = room_window(("485460", "54636b", "414958")[(i+floor) % 3],
                               *wall.pt(s, z))
            wall.panel(s, z, width, h, iron, .032)
            wall.panel(s, z+.07, width-.14, h-.14, pane, .066)
            wall.panel(s, z+h*.56, width-.1, .085, iron, .099)
            if m.detail:
                for dx in (-1, 1):
                    wall.box(s+dx*(width/2-.035), z, .07, .09, h, edge, .056)
                wall.box(s, z-.115, width+.19, .24, .115, sill, .07)
                if university:
                    wall.box(s, z+h, width+.22, .18, .14, edge, .045)
                    wall.box(s, z+h+.14, width+.29, .22, .055, sill, .06)
                elif not floor:
                    for j in range(6):
                        wall.panel(s, z+.22+j*.12, width-.19, .043, "838588", .105)

    # Shop glazing meets the corner. The last bay on 13th and first
    # on University have their own covered entries.
    wall.box(length/2, 3.69, length, .24, .36, "e5dfcd", .04)
    wall.box(length/2, 4.05, length, .31, .115, edge, .06)
    wall.box(length/2, 11.92, length, .33, .12, "947765", .05)
    if university:
        wall.box(length/2, 11.36, length, .17, .56, brick("a45542"), .025)
        wall.box(length/2, 11.31, length, .23, .07, sill, .05)
    elif m.detail:
        for j in range(13):
            wall.panel(.48+j*.86, 11.47, .105, .34, "60392c", .034)
    for i in range(bays):
        s = (i+.5)*step
        hood = i == (0 if university else bays-1)
        door = hood or (university and i == 4)
        z = .06 if door else .33
        wall.panel(s, z, step-.09, 3.66-z,
                   room_window("324857" if door else "476777", *wall.pt(s, z)), .055)
        if not door:
            wall.box(s, 0, step-.09, .18, z, "85847d", .056)
        wall.panel(s, 2.51, step-.09, .085, iron, .09)
        if door:
            wall.box(s, .02, .074, .15, 2.5, iron, .055)
            if m.detail:
                for dx in (-.14, .14):
                    wall.box(s+dx, .89, .045, .11, .51, metal("cfbd98"), .105)
        if hood:
            # Triangular cheeks and sloping canvas.
            a, b = s-step*.47, s+step*.47
            def wedge(u):
                return wall.pt(u, 2.58, .08), wall.pt(u, 2.58, 1.32), wall.pt(u, 3.83, .08)
            l, r = wedge(a), wedge(b)
            m.quad(l[1], r[1], r[2], l[2], iron)
            m.tri(*l, iron)
            m.tri(*r[::-1], iron)
            wall.box(s, 2.43, b-a, .1, .16, iron, 1.29)
        elif m.detail:
            wall.box(s, 3.75, .065, .48, .06, iron, .29)
            m.column(*wall.xy(s, .51), 3.61, .123, .15, iron, 8, .04)
    for i in range(bays+1):
        wall.box(max(.045, min(length-.045, i*step)), 0, .09, .18, 3.69, iron, .049)


def build(m):
    m.prism(plan, 0, 11.72, clay, "94423c")
    south, west = m.wall(*plan[:2]), m.wall(plan[3], plan[0])
    elevation(m, south, False)
    elevation(m, west, True)

    # Rear services on two levels, red terrace and mixed edge screens.
    m.box(2.51, 5.69, 11.72, 6.24, 4.9, 2.68, clay, top="5a5350")
    m.box(-3.12, 5.69, 11.72, 5.02, 4.9, .58, "655958", top="544d49")
    m.box(5.53, -2.45, 11.72, .2, 11.38, 2.55, "853f39")
    m.box(-5.53, .10, 11.72, .2, 16.08, .48, clay)
    m.box(0, -8.04, 11.72, 11.27, .2, .48, clay)
    m.box(-5.14, -2.16, 11.72, .16, 8.92, 2.35, metal("aab5b7"))
    m.box(-4.21, -6.65, 11.72, 1.75, .26, 2.51, clay)
    m.box(1.06, -6.65, 11.72, 8.79, .15, 2.33, "ad5043")
    m.box(-5.14, -2.16, 14.07, .23, 8.92, .08, iron)
    m.box(1.06, -6.65, 14.05, 8.79, .21, .08, edge)
    for x in (-4.44, -2.93, -1.49):
        m.box(x, 6.99, 12.3, 1.06, 1.33, .74, metal("aba99a"))
        m.column(x, 6.99, 13.04, .42, .09, iron, 10)
        if m.detail:
            m.column(x, 6.99, 13.13, .13, .055, "aaa99f", 8)
    m.box(.42, 4.34, 14.4, 1.13, 1.4, .24, metal("888780"))
    if m.detail:
        for i in range(32):
            m.box(-5.23, -6.47+i*.276, 11.74, .053, .042, 2.3, metal("879799"))
        for i in range(8):
            m.box(-2.98+i*1.12, -6.55, 11.72, .08, .11, 2.33, edge)
        for j in range(3):
            m.box(-3.99+j*1.15, 3.94, 12.3, .84, .65, .26, metal("7b8386"))
