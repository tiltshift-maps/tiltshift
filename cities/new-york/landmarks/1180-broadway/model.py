"""Hatch's narrow cast-iron front on Broadway, above West 28th."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

NW, SW = (-10.23, 10.03), (-11.31, 1.72)
SE, NE = (8.83, -9.44), (12.61, -2.63)
plan = [NW, SW, SE, NE]
PLACE = dict(name="1180 Broadway", at=[-73.98845012, 40.74538676],
             group="building", frame=360, view=[-10, 5.6, 12, 20.61, 38, 76],
             replace=[[0, 0, 2, 2]])

iron = metal("ddcdb1")
edge = metal("f1e2c6")
recess = "967f69"
sash = metal("403e3d")
bronze = metal("64554a")


def build(m):
    m.prism(plan, 0, 20.91, brick("947664"), "d7c6a8")
    f = m.wall(NW, SW)
    mid = f.length / 2

    def strip(z, h, depth, color):
        f.box(mid, z, f.length, depth+.02, h, color, (depth-.02)/2)

    strip(0, 4.72, .055, bronze)
    # Separate transomed office entrance and broad shop with rolling grille.
    f.box(1.08, .02, 1.94, .08, 4.62, metal("969492"), .09)
    f.panel(1.08, .1, 1.72, 2.94, sash, .14)
    for s in (.67, 1.49):
        f.panel(s, .15, .79, 2.44, "828485", .155)
        f.panel(s, .84, .65, 1.6, glass("364650"), .17)
        if m.detail:
            f.box(s + (.29 if s < 1 else -.29), .91, .04, .08, .28, bronze, .19)
    f.panel(1.08, 2.67, 1.56, .3, glass("38424a"), .16)
    f.panel(1.08, 3.27, 1.69, 1.15, "a9aaaa", .15)
    f.box(5.19, .08, 5.66, .07, 3, metal("969590"), .08)
    for s in (2.25, 8.13):
        f.box(s, 0, .18, .22, 3.16, sash, .135)
    if m.detail:
        for j in range(23):
            f.panel(5.19, .16+j*.125, 5.62, .028, "67676a", .13)
    f.box(5.18, 3.06, 6.22, .43, 1.61, "cf961e", .255)
    f.box(5.18, 3.06, 6.23, .49, .09, "926022", .265)

    # Each broad sash has two small radiused upper corners.
    def opening(s, z, h, width, radius, tint, out):
        r = radius
        f.panel(s, z, width, h-r, tint, out)
        f.panel(s, z+h-r, width-2*r, r, tint, out)
        n = 5 if m.detail else 2
        for sign in (-1, 1):
            x = s + sign*(width/2-r)
            def arc(j):
                a = pi*j/(2*n)
                return f.pt(x+sign*r*cos(a), z+h-r+r*sin(a), out)
            for j in range(n):
                m.tri(f.pt(x, z+h-r, out), arc(j), arc(j+1), tint)

    for floor, (base, head) in enumerate(((4.72,8.65), (9.15,12.49),
                                          (13,16.1), (16.61,19.61))):
        h = head-base
        strip(base, h, .055, iron)
        for bay in (-1, 0, 1):
            s = mid + bay*2.43
            color = ("526274", "47596b", "586878")[(bay+floor)%3]
            pane = room_window(color, *f.pt(s, base+.13))
            opening(s, base+.04, h-.12, 2.09, .31, recess, .073)
            opening(s, base+.1, h-.24, 1.98, .26, sash, .09)
            opening(s, base+.16, h-.39, 1.83, .19, pane, .11)
            rail = base + h*(.62 if floor == 0 else .47)
            f.box(s, rail, 1.91, .11, .088, sash, .13)
            if m.detail:
                if floor == 2:
                    f.panel(s, rail+.088, .06, head-.23-rail-.088, sash, .14)
                f.box(s, base, 2.13, .23, .085, edge, .14)
        for k, dx in enumerate((-3.90, -1.215, 1.215, 3.90)):
            s = mid+dx
            w = .51 if k in (0, 3) else .285
            f.box(s, base, w, .15, h, iron, .12)
            f.box(s, base, w+.07, .24, .19, edge, .15)
            f.box(s, head-.16, w+.13, .32, .16, edge, .18)
            if m.detail:
                f.box(s, head-.28, w+.04, .24, .12, recess, .155)
                f.panel(s, base+.26, w*.65, h-.63, "c6b496", .206)
                if floor < 2 and k in (0, 3):
                    for dz in (1.04, 2.05):
                        f.box(s, base+dz, .54, .21, .21, iron, .145)
                        f.box(s, base+dz+.049, .11, .10, .11, bronze, .27)
                if floor == 0:
                    for offset in (-.124, 0, .124):
                        f.box(s+offset, head-.325, .075, .14, .2, iron, .28)
        if floor < 3:
            strip(head+.077, .293, .18, iron)
            strip(head, .077, .26, edge)
            strip(head+.37, .074, .29, bronze)
            strip(head+.444, .056, .35, edge)

    strip(19.61, .16, .31, edge)
    strip(19.77, .76, .14, recess)
    for j in range(11):
        s = mid+(j-5)*.787
        f.box(s, 19.77, .19, .41, .76, iron, .28)
        f.box(s, 20.31, .32, .57, .22, edge, .34)
        if m.detail:
            f.box(s, 19.86, .12, .14, .37, edge, .51)
            f.box(s, 20.23, .26, .54, .08, bronze, .31)
    strip(20.53, .11, .67, bronze)
    strip(20.64, .18, .73, iron)
    strip(20.82, .09, .78, edge)

    # Long north parapet on the diagonal block grid. Pale rear patch
    # and a low hood toward Broadway, below the adjoining tower.
    n = m.wall(NE, NW)
    for a, b in ((SW, SE), (SE, NE), (NE, NW)):
        side = m.wall(a, b)
        side.box(side.length/2, 20.91, side.length-.19, .19, .28, "beac94", -.105)
    n.box(5.55, 20.91, 9.7, 6.77, .045, "e7e3d8", -3.93)
    n.box(18.96, 20.91, 2.74, 2.35, 1.27, "857466", -1.66)
    n.box(18.96, 22.18, 2.94, 2.55, .15, metal("595758"), -1.66)
    for s in (12.4, 14.05):
        n.box(s, 20.91, 1.45, 1.25, .56, "aa9783", -1.27)
        n.box(s, 21.47, 1.36, 1.16, .09, "786e61", -1.27)
    if m.detail:
        for s in (3.1, 3.56):
            n.box(s, 20.955, .19, 5.6, .13, "b3aea2", -4)
        m.column(*n.xy(10.98, -5.55), 20.91, .16, .77, bronze, 8)
    back = m.wall(SE, NE)
    for z in (5.6, 9.8, 13.58, 17.14):
        for s in (1.48, 3.89, 6.3):
            back.panel(s, z, 1.26, 2.19, sash)
            back.panel(s, z+.1, 1.08, 1.97, room_window("505966", *back.pt(s, z)), .065)
            if m.detail:
                back.box(s, z-.09, 1.44, .22, .12, "c2ab90", .09)
                back.panel(s, z+1.05, 1.13, .075, sash, .083)
