"""The Cell Theatre, in the former Chelsea branch of New York Savings Bank."""
from math import cos, sin, pi, sqrt
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Cell Theatre", at=[-74.00007887, 40.74573523],
             angle=151.69481, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -6.5, 7.6, 20.45, 62, -141], detail=52)

F = -8.266
stone, shadow, ivory = "dbcaaf", "998775", "f3e9d7"
iron, zinc = metal("302d30"), metal("777970")


def build(m):
    # West 23rd runs along the negative Y edge.
    plan = [(-4.018, F), (4.015, F), (4.017, -F), (-4.016, -F)]
    m.prism(plan, 0, 15.14, brick("aa543c"), cap="928e85")

    def trim(x, z, w, h, out, paint, start=-.015):
        assert w > 0 and h > 0 and out > start
        m.box(x, F-(out+start)/2, z, w, out-start, h, paint)

    # Limestone bank front and the belt supporting the residential sills.
    trim(0, .01, 8.01, 7.42, .065, ashlar("e5d7bf"))
    for z, h, out, color in [(6.78, .08, .16, shadow), (6.86, .53, .12, stone),
                              (7.39, .17, .29, shadow), (7.56, .13, .38, stone)]:
        trim(0, z, 8, h, out, color, .035)

    # Tall steel fanlight, stone archivolt and circular muntin.
    face = m.wall((-4, F), (4, F))
    spring, radius = 4.75, 1.43
    n = 24 if m.detail else 12
    for r, depth, color in [(1.64, .085, shadow), (1.60, .105, stone),
                            (1.49, .125, iron), (radius, .145, glass("8a9b9e"))]:
        face.arch(4, .10, 2*r, spring+r-.10, color, depth, n)
    for i in range(-2, 3):
        x = i*.48
        top = spring+sqrt(radius**2-x*x)
        trim(x, .11, .094 if abs(i)==2 else .047, top-.11, .184, iron, .06)
    for z in [1.34, 2.62, 3.82, spring, 5.39]:
        half = sqrt(radius**2-max(0, z-spring)**2)
        trim(0, z, 2*half, .12 if z in (2.62, spring) else .045, .20, iron, .07)
    def circle_point(i, r):
        a = 2*pi*i/n
        return (r*cos(a), F-.223, 5.38+r*sin(a))
    for i in range(n):
        m.quad(circle_point(i, .37), circle_point(i, .44),
               circle_point(i+1, .44), circle_point(i+1, .37), iron)
    m.prism([(-.16,F-.24),(.16,F-.24),(.16,F),(-.16,F)], 6.19, 6.77, stone,
            roof=[(-.26,F-.31),(.26,F-.31),(.26,F),(-.26,F)])
    for sign in (-1, 1):
        x = sign*2.78
        trim(x, .04, 1.52, 2.98, .122, shadow)
        trim(x, .08, 1.42, 2.87, .16, stone, .08)
        trim(x, .09, 1.15, 2.73, .18, "412c24", .10)
        trim(x, .12, .98, 2.60, .21, "92502d", .13)
        trim(x, 1.06, .75, 1.53, .23, glass("343d42"), .17)
        trim(x, 3.24, 1.74, .12, .32, shadow)
        trim(x, 3.36, 1.83, .07, .36, stone)
        trim(x, 4.12, 1.14, 1.81, .09, shadow)
        trim(x, 4.17, 1.05, 1.71, .11, stone, .07)
        trim(x, 4.55, .40, .94, .13, iron, .08)
        if m.detail:
            for j in range(-2, 3):
                trim(x+j*.133, 1.07, .024, 1.50, .26, iron, .20)
            for j in range(7):
                trim(x, 4.62+j*.125, .37, .024, .153, zinc, .12)
            trim(x, .25, .69, .66, .24, "713820", .19)
            trim(x-sign*.37, .89, .06, .29, .29, metal("daae66"), .20)
            a = sign*1.91
            trim(a, 2.42, .12, .49, .38, iron)
            trim(a, 2.69, .18, .26, .43, "ecc994", .25)
            trim(a, 2.95, .23, .06, .46, iron, .23)

    # Six-over-six sash, projecting hoods and planted iron boxes.
    for z, h in [(7.8, 2.19), (11, 1.88)]:
        for x in (-2.72, 0, 2.72):
            trim(x, z-.11, 1.66, h+.41, .085, shadow)
            trim(x, z-.07, 1.56, h+.32, .125, stone, .06)
            trim(x, z-.02, 1.26, h+.10, .15, ivory, .08)
            trim(x, z+.04, 1.12, h-.04, .172, room_window(
                "52636c" if z < 9 else "95a5aa", x, F, z), .12)
            trim(x, z+h/2, 1.17, .065, .20, ivory, .14)
            trim(x, z+h+.30, 1.80, .105, .25, shadow)
            trim(x, z-.11, 1.74, .09, .235, stone, .09)
            if m.detail:
                for dx in (-.19, .19):
                    trim(x+dx, z+.05, .026, h-.06, .19, ivory, .15)
                for dz in (.25, .75):
                    trim(x, z+h*dz, 1.13, .027, .21, ivory, .15)
                trim(x, z+h+.405, 1.86, .05, .28, stone)
            trim(x, z, 1.22, .24, .49, iron, .16)
            for j in (-1, 0, 1):
                m.ellipsoid(x+j*.38, F-.39, z+.24, .28, .21, .165,
                            "385748" if j else "476950", 7 if m.detail else 5, 4 if m.detail else 2)

    # Five panels and six stepped corbels under a folded metal crown.
    trim(0, 13.9, 7.86, .90, .13, zinc)
    trim(0, 13.86, 7.93, .09, .21, "a8a398")
    for i in range(6):
        x = -3.65+i*1.46
        trim(x, 13.79, .24, .98, .35, zinc, .07)
        trim(x, 14.49, .32, .22, .54, "aca99f", .10)
        if m.detail:
            trim(x, 13.91, .30, .12, .40, "bbb5a6", .14)
            if i < 5:
                trim(x+.73, 14.08, 1.08, .42, .18, "aba99f", .11)
                trim(x+.73, 14.14, .96, .30, .20, zinc, .16)
    trim(0, 14.71, 8, .19, .57, "b4aea0")
    trim(0, 14.90, 8, .14, .62, zinc)
    trim(0, 15.04, 8, .10, .67, "cac5b7")

    # Rear garden wall and low roof fittings, kept off both shared edges.
    for z in (1.1, 4.25, 7.85, 11.05):
        for x in (-2.44, 0, 2.44):
            m.box(x, -F+.025, z, 1.21, .09, 1.87, room_window("526069", x, -F, z))
            m.box(x, -F+.055, z-.10, 1.4, .16, .10, shadow)
            if m.detail:
                m.box(x, -F+.075, z+.91, 1.24, .07, .06, ivory)
                m.box(x, -F+.04, z+1.87, 1.36, .13, .14, stone)
    for x in (-3.91, 3.91):
        m.box(x, 0, 15.14, .20, 16.53, .28, "bfb5a5")
    for y in (-8.16, 8.16):
        m.box(0, y, 15.14, 7.62, .20, .28, "bfb5a5")
    for x, y in [(-2.35, -1.8), (1.74, 4.45)]:
        m.box(x, y, 15.14, 1.42, 1.85, .26, zinc)
        m.box(x, y, 15.40, 1.28, 1.7, .12, glass("697d82"))
        if m.detail:
            m.box(x, y, 15.52, .07, 1.72, .05, ivory)
    for x in (-2.68, -1.47):
        m.box(x, 6.52, 15.14, .98, 1.17, .68, "b8b6ad")
        m.column(x, 6.52, 15.82, .37, .055, iron, 12)
        if m.detail:
            m.column(x, 6.52, 15.875, .12, .04, zinc, 10)
