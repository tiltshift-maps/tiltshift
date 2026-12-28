"""Hatch's two cast-iron fronts and the stepped through-lot loft."""
from art import brick, metal, glass, room_window

PLACE = dict(name="836 Broadway Building", at=[-73.99058496, 40.73358028],
             group="building", view=[-23, 6, 16, 19.68, 54, 112],
             replace=[[0, 0, 2, 2]])

# Survey, CCW from the northwest corner. Party masonry continues into
# the joint, but end piers and dormers stop clear of the mapped returns.
PLAN = [(-22.76, 14.28), (-25.68, -2.04), (3.02, -7.17),
        (2.25, -11.47), (9.63, -12.78), (8.17, -20.94),
        (15.91, -22.32), (20.85, 5.28), (5.70, 13.23), (5, 9.31)]
SLATE = metal("344054")
SASH = "302831"
FLOORS = (6.7, 12.45, 17.44, 22.0, 26.25)


def front(m, w, broad):
    iron, rim, shadow = (("ac5041", "d2795d", "76352e") if broad else
                         ("e4ded0", "fff5df", "aeaa9f"))
    start, end = (0.94, 0.06) if broad else (0.09, 0.36)
    width = w.length-start-end
    mid = start+width/2
    bays = 3 if broad else 4
    pitch = width/bays
    w.panel(mid, 0, width, 26.25, iron, .035)

    def band(z, height, depth, color):
        w.box(mid, z, width, depth, height, color, depth/2)

    def head(x, z, span, rise, curved, color, out):
        # Segmental or shouldered head, including the filled spandrel below the moulding.
        profile = ((-1, 0), (-.5, .75), (0, 1), (.5, .75), (1, 0)) if curved else (
            (-1, 0), (-.81, .25), (-.74, 1), (.74, 1), (.81, .25), (1, 0))
        for (u, a), (v, b) in zip(profile, profile[1:]):
            l, r = x+u*span/2, x+v*span/2
            h, k = z+a*rise, z+b*rise
            m.quad(w.pt(l, z-.02, out), w.pt(r, z-.02, out),
                   w.pt(r, k, out), w.pt(l, h, out), color)
            m.quad(w.pt(l, h, out+.02), w.pt(r, k, out+.02),
                   w.pt(r, k+.108, out+.02), w.pt(l, h+.108, out+.02), rim)

    def pane(x, sill, span, height, split, out=.09, blind=False):
        paint = iron if blind else room_window("516477", *w.pt(x, sill if sill > 1 else 2.5))
        w.panel(x, sill-.08, span+.16, height+.16, shadow if blind else SASH, out)
        w.panel(x, sill, span, height, paint, out+.03)
        if not blind and m.detail:
            w.panel(x, sill+height*.46, span, .092, SASH, out+.07)
            if split:
                w.panel(x, sill, .08, height, SASH, out+.07)

    for j, z in enumerate(FLOORS):
        band(z-.36, .36, .32, shadow if broad else iron)
        band(z-.07, .13, .46, rim if j < 4 else SLATE)
        if m.detail:
            band(z-.58, .12, .24, rim)
            band(z-.21, .08, .39, iron)
    band(25.92, .34, .67, SLATE)

    for i in range(bays+1):
        x = start+i*pitch+(.21 if i == 0 else -.21 if i == bays else 0)
        w.box(x, 0, .42, .22, 25.92, iron, .175)
        if m.detail:
            w.panel(x, 1, .18, 24.1, shadow, .31)
            w.panel(x, 1, .11, 24.1, rim, .335)
            for z in FLOORS:
                w.box(x, z-.54, .57, .32, .4, iron, .24)
                w.box(x, z-.21, .65, .36, .14, rim, .28)
                w.panel(x, z-.48, .24, .2, shadow, .42)
            w.box(x, 0, .55, .35, .78, shadow, .2)

    for i in range(bays):
        center = start+(i+.5)*pitch
        for side in (-1, 1):
            index = 2*i+(side+1)//2
            x = center+side*pitch*.213
            span = pitch*.351
            door = index in ((0, 3, 5) if broad else (1, 6))
            base = .13 if door else .68
            pane(x, base, span, 5.7-base, True)
            if m.detail:
                head(x, 5.76, span+.16, .25, True, SASH, .14)
                w.box(x, 3.96, span+.17, .2, .16, SASH, .16)
                if door:
                    w.box(x, .04, span+.24, .42, .09, "97877b", .23)
                    for d in (-.14, .14):
                        w.panel(x+d, 1.06, .055, .76, "dfa966", .22)
            for level, (z, stop) in enumerate(zip(FLOORS, FLOORS[1:])):
                h = stop-z-1.31
                pane(x, z+.24, span, h, level != 0, blind=not broad and index == 0)
                if m.detail:
                    head(x, z+.24+h+.081, span+.16, .25, level in (0, 3), shadow, .16)
                    w.box(x, z+.07, span+.24, .2, .13, rim, .13)
                    for d in (-1, 1):
                        w.panel(x+d*(span/2+.11), z+.22, .065, h, rim, .16)
            if m.detail and broad:
                for z in (6.2, 12.01, 16.99):
                    w.panel(x, z, .23, .12, rim, .37)
                for dx in (-.35, .35):
                    w.box(x+dx, 25.18, .18, .43, .72, SLATE, .27)

        # Dormers break through the pitched slate apron.
        paired = not broad or i == 1
        size = pitch*(.98 if broad and paired else .56 if broad else .61)
        tint = iron if broad else SLATE
        w.box(center, 26.28, size, 1.04, 3.32, tint, -.28)
        for d in ((-.22, .22) if paired else (0,)):
            pane(center+size*d, 26.52, size*(.347 if paired else .64), 2.75,
                 broad, .265, not broad and i == 0 and d < 0)
        w.box(center, 29.58, size+.2, 1.19, .2, tint, -.25)
        if broad:
            if paired:
                head(center, 29.78, size+.16, 1.56, True, iron, .3)
                if m.detail:
                    arc = [w.pt(center+u*size, 29.83+h, .38) for u, h in
                           ((-.52, 0), (-.4, .72), (-.25, 1.23), (0, 1.57),
                            (.25, 1.23), (.4, .72), (.52, 0))]
                    for a, b in zip(arc, arc[1:]):
                        m.beam(a, b, .127, shadow, 5)
                    for k in range(-5, 6):
                        w.box(center+k*.32, 30, .12, .12, .14, rim, .34)
                w.box(center, 31.26, .45, .38, .44, rim, .17)
            else:
                m.tri(w.pt(center-size*.54, 29.78, .31), w.pt(center+size*.54, 29.78, .31),
                      w.pt(center, 30.56, .31), iron)
            for d in (-1, 1):
                w.box(center+d*(size/2-.11), 26.33, .19, .18, 3.29, rim, .28)
            if m.detail:
                w.box(center, 29.78, size+.25, .35, .1, rim, .25)
                if not paired:
                    for d in (-1, 1):
                        m.beam(w.pt(center, 30.6, .36), w.pt(center+d*size*.54, 29.83, .36),
                               .09, rim, 4)


def build(m):
    masonry = brick("966456")
    m.prism(PLAN, 0, 26.25, masonry, cap=False)
    roof = PLAN.copy()
    walls = list(m.walls(PLAN))
    for j in (0, 7):
        w = walls[j]
        shift = -.36 if j == 7 else 0
        roof[j], roof[j+1] = w.xy(shift, -1.15), w.xy(w.length+shift, -1.15)
        front(m, w, j == 0)
        w.box(w.length/2, 31.36, w.length, .34, .34, SLATE, -1.08)
    for j, w in enumerate(walls):
        k = (j+1) % len(PLAN)
        m.quad((*PLAN[j], 26.25), (*PLAN[k], 26.25), (*roof[k], 31.4),
               (*roof[j], 31.4), SLATE if j in (0, 7) else masonry)
        if j not in (0, 7):
            v = m.wall(roof[j], roof[k])
            v.box(v.length/2, 31.39, v.length, .2, .31, "bca892", -.1)
    m.cap(roof, 31.4, "dfd9ca")
    for j, count in ((2, 1), (3, 3), (4, 2), (5, 3), (6, 10)):
        w = walls[j]
        for row, z in enumerate((6.95, 12.7, 17.69, 22.25, 26.72)):
            if j == 6 and row == 0:
                continue
            for i in range(count):
                x = w.length*(i+.5)/count
                w.panel(x, z, 1.18, 2.48, room_window("47545e", *w.pt(x, z)))
                if m.detail:
                    w.panel(x, z+1.15, 1.2, .11, SASH, .07)
                    w.panel(x, z-.12, 1.46, .15, "cea589", .09)

    # Work in the orthogonal frame of the southern Broadway lot line.
    base = walls[1]
    def plant(x, y, z, a, b, h, tint):
        m.box(*base.xy(x, -y), z, a, b, h, tint, base.angle)

    plant(40.36, -7.12, 31.4, 5.56, 10.84, 2.1, brick("826152"))
    plant(40.36, -7.12, 33.48, 5.64, 10.92, .16, "c4bdae")
    tx, ty = base.xy(40.36, 9.75)
    m.column(tx, ty, 33.64, 2.02, 3.5, "906347", 16)
    m.column(tx, ty, 37.14, 2.21, .87, "695245", 16, upper=.18)
    if m.detail:
        for z in (33.85, 34.78, 35.72, 36.93):
            m.column(tx, ty, z, 2.055, .077, SLATE, 16, cap=False)
    plant(16, 8, 31.4, 14, 5.7, .38, "656369")
    for y in (6.7, 9.3):
        for i in range(7):
            x = 10.36+i*1.88
            plant(x, y, 31.78, 1.5, 2.12, 1.04, "a1a3a0")
            if m.detail:
                plant(x, y, 32.82, .97, 1.36, .07, "49535a")
    for x, y in ((6, 13), (34, 7)):
        for d in (-1, 1):
            plant(x+d*1.5, y, 31.4, .13, 2, .89, "766656")
        plant(x, y, 32.29, 4.7, 2, .12, "b6b3a7")
    plant(26, 7, 31.4, 3.8, 3.68, 1.62, brick("976555"))
    plant(26, 7, 33.02, 3.93, 3.82, .17, "796e64")
