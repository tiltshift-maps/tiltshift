"""Gansevoort, south side facing the plaza. Local east and north in metres."""
from art import brick, metal, glass, room_window

LOT_SW, SE = (-4.46, -13.31), (3.79, -13.51)
NE, NW = (4.45, 13.43), (-3.81, 13.39)
# Retain the original window stations on both south-facing walls.
LOT_W = (LOT_SW[0] + .65 * 11.31 / 26.70, -2)
E = (SE[0] + .66 * 11.51 / 26.94, -2)
# Command 81 bends twice, then ends short of our facade. Round to
# the inside of the 5 mm mesh grid, returning to the lot at its corner.
SW, BEND, W = (-4.295, -13.314), (-4.105, -5.825), (-4.020, -2)
HOUSE_SW = (-3.83, 6.487)
UPPER, CORNER = (-3.790, 8.175), (-3.665, 12.49)
RETURN = (-3.832, 12.49)
PLACE = dict(name="34 Gansevoort Street", at=[-74.00596798, 40.73919615],
             angle=0, group="building", view=[0, 12, 10, 20.38, 62, 148], frame=320,
             replace=[[0, 0, 2, 2]])

iron = metal("35353a")
lip = metal("545051")
trim = "534849"
cream = metal("c1bdb3")


def sash(w, s, z, main=False, ac=False):
    width = 1.18 if main else 1.36
    h = 2.12 if main else 1.86
    paint = room_window("58707b" if main else "4b626c", *w.pt(s, z))
    w.box(s, z, width, .10, h, iron, .035)
    w.panel(s, z+.09, width-.17, h-.18, paint, .10)
    w.box(s, z-.10, width+.16, .22, .10, lip, .08)
    if main:
        w.box(s, z+h, 1.40, .24, .19, iron, .09)
        w.box(s, z+h+.19, 1.64, .34, .11, lip, .14)
    if w.model.detail:
        w.box(s, z+h*.5, width-.14, .07, .07, iron, .11)
        if main:
            w.box(s, z+h+.13, 1.52, .31, .06, iron, .115)
            w.box(s, z+h+.30, 1.70, .39, .045, iron, .15)
            w.box(s, z-.04, 1.39, .27, .046, iron, .095)
        if ac:
            w.box(s, z+.10, .74, .43, .45, cream, .23)
            w.panel(s, z+.17, .60, .30, lip, .46)
            for i in range(4):
                w.panel(s, z+.2+i*.07, .57, .023, cream, .475)


def retail(m, f):
    f.box(4.13, 0, 8.14, .14, 4.23, trim)
    for s, width in [(1.03, 1.22), (3.42, 2.64), (7.06, 1.32)]:
        f.box(s, .04, width+.12, .18, 3.60, iron, .10)
        f.panel(s, .15, width, 3.39, room_window("49606a", *f.pt(s, .15)), .205)
    f.box(7.06, .06, 1.31, .10, 2.68, "774934", .18)
    for s in (6.74, 7.38):
        f.panel(s, 1.11, .42, .82, glass("393638"), .25)
        if m.detail:
            for z in (.19, 2.04):
                f.panel(s, z, .44, .54, "61392c", .245)
            f.box(s, .92, .09, .08, .13, cream, .26)
    for s in (.21, 1.89, 4.99, 6.21, 7.93):
        f.box(s, 0, .26, .25, 3.73, trim, .13)
        if m.detail:
            f.box(s, .01, .32, .32, .40, lip, .16)
            f.box(s, 3.61, .36, .32, .13, lip, .16)
            f.panel(s, .56, .13, 2.89, "463c3d", .27)
    f.box(4.13, 3.74, 8.08, .36, .15, iron, .17)
    # Suspended loading canopy with four ties and pendant shades.
    f.box(4.13, 4.13, 8.22, 2.12, .13, lip, 1.04)
    f.box(4.13, 4.01, 8.20, .13, .22, iron, 2.08)
    for s in (.32, 2.86, 5.40, 7.94):
        m.beam(f.pt(s, 8.91), f.pt(s, 4.21, 2.06), .036, iron)
        if m.detail:
            f.box(s, 8.8, .19, .20, .21, iron)
            f.box(s, 4, .08, 2.06, .13, iron, 1)
    if m.detail:
        for i in range(39):
            f.box(.15+i*.209, 4.25, .042, 2.05, .04, "716b65", 1.04)
        for s in (1, 4.13, 7.26):
            x, y = f.xy(s, 1.48)
            m.column(x, y, 3.42, .028, .72, iron, 6)
            m.column(x, y, 3.26, .23, .17, iron, 10, upper=.063)


def build(m):
    body = brick("bc5843")
    back = brick("976451")
    m.prism([SW, SE, (3.88, -9.84), E, W, BEND], 0, 9, back, cap="595659")
    main = [W, E, NE, NW, RETURN, CORNER, UPPER, HOUSE_SW]
    m.cap(main, 19.3, "47464b")
    for a, b in zip(main, main[1:] + main[:1]):
        base = 9 if a == W else 0
        m.quad((*a,base), (*b,base), (*b,19.3), (*a,19.3), body)
    f = m.wall(NE, NW)
    retail(m, f)
    for level, z in enumerate((4.83, 8.16, 11.49, 14.82)):
        for i, s in enumerate((1.48, 4.13, 6.78)):
            sash(f, s, z, True, i == 1 and level >= 2)
    # Bracketed metal cornice and recessed frieze.
    for z, depth, height, paint in ((17.55,.25,.15,iron), (17.70,.19,.66,lip),
                                    (18.36,.66,.18,iron), (18.54,.76,.12,lip),
                                    (18.66,.84,.15,iron)):
        f.box(4.13, z, 8.24, depth, height, paint, depth/2-.025)
    f.box(4.13, 18.81, 8.24, .12, .49, "595359", .044)
    for i in range(13):
        s = .23+.65*i
        f.box(s, 17.94, .19, .43, .42, iron, .28)
        if m.detail:
            f.box(s, 18.17, .25, .49, .15, lip, .31)
            f.box(s, 17.86, .16, .28, .08, iron, .21)
    rear = m.wall(LOT_W, E)
    for z in (9.90, 12.98, 16.08):
        for s in (1.53, 4.12, 6.71):
            sash(rear, s, z)
    low = m.wall(LOT_SW, SE)
    for z in (1.22, 5.42):
        for s in (3.12, 5.15):
            sash(low, s, z)
    # North-west roof house follows the oblique party wall.
    house = [HOUSE_SW, (-.98,6.43), (-.81,13.35), (-3.80,13.34),
             (-3.822,12.49), CORNER, UPPER]
    m.prism(house, 19.3, 21.25, brick("654e48"), cap=False)
    m.prism(house, 21.25, 21.4, lip, cap="575257")
    door = m.wall(house[1], house[2])
    door.panel(1.32, 19.31, 1, 1.83, iron)
    for i in range(6):
        m.box(-.7+i*.99, 13.17, 19.3, .07, .07, .86, iron)
    m.box(1.775, 13.17, 20.12, 5.06, .08, .07, iron)
    for a,b in ((W,E),(SE,(3.88,-9.84)),((3.88,-9.84),E),(SW,SE),(W,BEND),(BEND,SW)):
        w = m.wall(a,b)
        # Allow for the west wall's slope across the depth of the coping.
        inset = .005 if (a, b) == (W, E) else 0
        w.box((w.length+inset)/2, 19.3 if (a, b) == (W, E) else 9,
              w.length-inset, .16, .27, lip, -.09)
    for x,y,z,dx,dy in [(-3,4,19.3,1.38,1.6),(-1.3,-4,9,4.1,1.75),
                         (-2.6,-10,9,2.2,2.68),(2,-8,9,1.64,1.8)]:
        m.box(x,y,z,dx,dy,.25,iron)
        m.box(x,y,z+.25,dx-.15,dy-.15,.81,metal("898889"))
        if m.detail:
            for j in range(int(dx)):
                m.column(x+j-(int(dx)-1)/2,y,z+1.06,.38,.08,iron,10)
            for j in range(4):
                m.box(x,y-dy/2+.08,z+.39+j*.14,dx-.34,.08,.055,lip)
