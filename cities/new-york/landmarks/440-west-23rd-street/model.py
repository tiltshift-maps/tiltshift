"""440 W 23rd, Fitzroy row. Local north faces the street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="440 West 23rd Street", at=[-74.00299916, 40.74696023],
             group="building", angle=-29.03, view=[0, 3, 11.5, 20.19, 39, -142],
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[-3.63, -.35, .58, 15.96]])

W, F = 3.9216, 8.338
iron = metal("343337")
cap = metal("554941")
stone = ashlar("e0d2bf")
trim = "ede0c9"
shade = "937f71"
roof = "978e80"


def rail(m, x, y, z, width, height, count):
    b = m.box
    b(x, y, z+height-.055, width, .07, .055, iron)
    b(x, y, z+.1, width, .05, .05, iron)
    for i in range(count+1):
        u = x + width*(i/count-.5)
        b(u, y, z, .042, .045, height-.04, iron)
        if m.detail and i % 2 == 1:
            b(u, y, z+height*.55, .085, .075, .13, cap)


def opening(m, wall, s, z, w, h, arch=False, guard=False):
    pane = room_window("536371", *wall.pt(s, z, .06 if wall.sn == 0 and wall.cs > 0 else 0))
    wall.panel(s, z, w, h, iron)
    wall.panel(s, z+.07, w-.16, h-.13, pane, .06)
    if arch and m.detail:
        # Segmental heads over the alternating tall and short sash proportions.
        for i in range(6):
            a, b = i/3-1, (i+1)/3-1
            def point(t, rise, out):
                return wall.pt(s+t*w/2, z+h+.14*(1-t*t)+rise, out)
            for low, high, material, out in [(-.07, 0, pane, .06), (0, .08, iron, .07),
                                             (.08, .17, trim, .08)]:
                m.quad(point(a, low, out), point(b, low, out),
                       point(b, high, out), point(a, high, out), material)
    wall.box(s, z-.115, w+.28, .24, .12, trim, .09)
    if m.detail:
        for side in (-1, 1):
            wall.box(s+side*(w/2+.05), z, .095, .095, h, stone, .035)
        wall.panel(s, z+.05, .045, h-.09, iron, .09)
        for fraction in ([.39, .78] if guard else [.53]):
            wall.panel(s, z+h*fraction, w, .064, iron, .095)
    if guard:
        x, y = wall.xy(s)
        m.box(x, y+.17, z-.15, w+.18, .42, .135, shade)
        rail(m, x, y+.35, z, w+.12, .96, 10 if m.detail else 4)
        for sign in (-1, 1):
            m.box(x+sign*(w/2+.06), y+.18, z+.9, .05, .35, .06, iron)


def build(m):
    b = m.box
    front = m.wall((0, F), (-W, F))
    rear = m.wall((0, -F), (W, -F))
    # Three CityGML planes, translated together to the current footprint.
    b(0, 0, 0, 2*W, 2*F, 19.8, brick("997464"), top=False, bottom=False)
    b(0, 5.844, 19.8, 2*W, 4.988, .3, stone, top=roof, bottom=False)
    b(0, .245, 19.8, 2*W, 6.21, 3.3, brick("ab907a"), top="c2b295", bottom=False)
    b(0, -5.599, 19.8, 2*W, 5.478, .01, roof, bottom=False)
    front.panel(0, 0, 2*W, 3.18, ashlar("c4b29f"), .012)
    front.panel(0, 3.18, 2*W, 16.1, stone, .012)
    front.box(0, 3.09, 7.83, .22, .16, trim, .08)
    for s in (-2.55, 0, 2.55):
        for z, h in ((4.02, 3.06), (8.65, 2.54), (12.6, 2.14), (16.12, 1.56)):
            opening(m, front, s, z, 1.25, h, True, z == 4.02)
        if s >= 0:
            opening(m, front, s, .62, 1.12, 1.98)
            if m.detail:
                for i in range(-3, 4):
                    front.box(s+i*.14, .62, .035, .05, 1.98, iron, .125)
        for z in (7.95, 11.95, 15.96):
            opening(m, rear, s, z, 1.45, 2.28)
    # Flush paired entry on the viewer's left, with a dark transom.
    front.box(-2.55, .08, 1.64, .18, 2.85, metal("402d25"), .06)
    front.panel(-2.55, 2.39, 1.48, .43, glass("362f2a"), .17)
    for sign in (-1, 1):
        front.panel(-2.55+sign*.375, .49, .56, 1.68, glass("756955"), .18)
        front.box(-2.55+sign*.88, .08, .13, .27, 2.86, trim, .1)
        if m.detail:
            front.box(-2.55+sign*.095, .96, .045, .06, .37, metal("d9aa62"), .22)
            front.box(-2.55+sign*1.06, 2.31, .16, .22, .34, cap, .18)
    front.box(-2.55, .01, 1.94, .55, .1, trim, .26)
    rail(m, -1.06, F+2.12, .12, 5.55, 1.21, 36 if m.detail else 12)
    for x in (-3.83, 1.71, 3.62):
        b(x, F+1.06, 1.26, .06, 2.12, .07, iron)
        for i in range(10 if m.detail else 2):
            b(x, F+.2+i*(.2 if m.detail else 1.9), .04, .054, .054, 1.23, iron)
    b(-1.06, F+2.12, 0, 5.65, .25, .17, shade)
    m.column(1.71, F+2.12, .1, .069, 2.58, iron, 8)
    m.column(1.71, F+2.12, 2.68, .14, .41, glass("e0d0aa"), 8, .22)
    m.column(1.71, F+2.12, 3.09, .26, .18, iron, 8, .045)
    for z, d, h, paint in ((18.64,.22,.15,cap),(18.79,.32,.74,iron),
                           (19.53,.65,.28,cap),(19.81,.83,.29,iron)):
        front.box(0, z, 7.84, d, h, paint, d/2)
    for s in (-3.64,-3.3,-1.49,-1.15,1.15,1.49,3.3,3.64):
        front.box(s, 18.56, .2, .43, .97, cap, .31)
        if m.detail:
            front.box(s, 19.16, .25, .42, .36, iron, .49)
            front.box(s, 18.44, .15, .21, .18, iron, .29)
    # Garden duplex and first terrace above it.
    for z in (.22, 3.84):
        opening(m, rear, 0, z, 4.25, 2.83)
    b(0, -F-.66, 7.68, 5.5, 1.36, .17, cap)
    rail(m, 0, -F-1.29, 7.85, 5.42, 1, 24 if m.detail else 8)
    for sign in (-1, 1):
        b(sign*2.71, -F-.65, 8.79, .06, 1.32, .06, iron)
        b(sign*(W-.08), 5.84, 20.1, .16, 4.98, .39, shade)
        b(sign*(W-.08), -5.6, 19.81, .16, 5.47, .44, shade)
    for y, sign, z in ((3.35, 1, 20.1), (-2.86, -1, 19.81)):
        wall = m.wall((0, y), (-sign*W, y))
        for s in (-2.22, 0, 2.22):
            opening(m, wall, s, z+.19, 1.62, 2.24)
        rail(m, 0, sign*7.83, z, 7.5, 1.02, 30 if m.detail else 10)
    b(0, -.55, 23.1, 1.57, 1.94, .19, cap)
    b(0, -.55, 23.29, 1.36, 1.73, .09, glass("839599"))
    for x in (-3.29, -2.32, 3.27):
        b(x, -1.92, 23.1, .74, .88, .62, metal("b8ac98"))
        m.column(x, -1.92, 23.72, .27, .06, iron, 8)
