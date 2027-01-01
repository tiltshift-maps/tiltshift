"""Washington Street just north of Jane. Dimensions in local metres."""
from art import brick, metal, glass, window

PLACE = dict(name="785 Washington Street", at=[-74.00791602, 40.73832318],
             group="building", frame=320, view=[-7.7, -.8, 5.75, 20.78, 62, 58],
             replace=[[0, 0, 1.2, 1.2]])

# Shared edges of tile command 220, except the free west face whose
# endpoints intersect the extended NYC photogrammetric frontage.
NW, SW = (-7.952, 2.868), (-8.293, -4.57)
N, S = (-1.562, 2.805), (-1.625, -4.632)
NE, SE = (8.25, 2.805), (8.188, -4.695)
clay = brick("904e47")
iron = metal("555656")
zinc = metal("a7a99e")
shadow = "362e30"


def build(m):
    w = m.wall(NW, SW)
    mid = w.length / 2
    # Deep reveals separating the two banks of factory sashes.
    m.prism([SW, S, N, NW], 0, 11.53, clay, cap="b9b3a7")
    m.prism([S, (6.813, -4.632), SE, NE, N], 0, 8.8,
            brick("865249"), cap="514b48")
    for a, b in [(NW, SW), (SW, S), (S, N), (N, NW)]:
        edge = m.wall(a, b)
        edge.box(edge.length/2, 11.53, edge.length, .19, .39, clay, -.095)
        edge.box(edge.length/2, 11.92, edge.length, .22, .08, zinc, -.095)

    # Two occupied sections out of ten, fixed across LODs.
    for floor, sill in enumerate((4.41, 8.04)):
        w.panel(mid, sill-.08, 6.18, 2.39, shadow, .024)
        w.box(mid, sill-.09, 6.22, .18, .09, zinc, .055)
        for i, shade in enumerate(("769094", "7d9292", "627d82", "8a9c98", "758b8c")):
            c = mid + (i-2)*1.2
            mat = window if (floor, i) in ((0, 1), (1, 3)) else glass
            w.panel(c, sill, 1.16, 2.22, mat(shade), .052)
            if m.detail:
                w.panel(c, sill, .036, 2.22, zinc, .074)
        for i in range(6):
            w.box(mid+(i-2.5)*1.2, sill, .085, .085, 2.25, zinc, .078)
        for j in range(1, 4):
            w.panel(mid, sill+j*.555, 6, .048, zinc, .098)
        if m.detail:
            w.box(mid, sill+2.25, 6.2, .12, .085, iron, .03)

    # Frosted loading doors and separate entry at the Jane Street end.
    for c, width, count in [(2.48, 3.85, 3), (5.98, 1.86, 2)]:
        w.panel(c, .03, width+.13, 3.25, shadow, .03)
        for i in range(count):
            x = c + (i-(count-1)/2)*width/count
            w.panel(x, .14, width/count-.065, 2.98,
                    glass("617573" if count == 3 else "96a29b"), .064)
            if m.detail and count == 2:
                w.box(x + (.36 if i == 0 else -.36), .9, .045, .14, .42, zinc, .16)
        w.box(c, 2.43, width, .12, .09, iron, .09)
        w.box(c, .02, width+.12, .25, .1, "938777", .1)
        if m.detail:
            for i in range(count+1):
                w.box(c-width/2+i*width/count, .1, .065, .11, 3.1, iron, .08)

    # Suspended apron with translucent lights between steel joists.
    w.box(mid, 3.43, 7.08, 3.52, .07, glass("939b8e"), 1.76)
    w.box(mid, 3.16, 7.18, .16, .37, zinc, 3.53)
    for i in range(5):
        w.box(mid+1.75*(i-2), 3.22, .13, 3.48, .21, iron, 1.74)
    for c in (mid-3.32, mid, mid+3.32):
        w.box(c, 7.02, .25, .19, .22, iron, .1)
        m.beam(w.pt(c, 7.14, .15), w.pt(c, 3.49, 3.53), .035, zinc, 6)
    if m.detail:
        for j in range(1, 5):
            w.box(mid, 3.5, 7.08, .072, .055, zinc, j*.69)
        for i in range(5):
            w.box(mid+1.75*(i-2), 3.5, .09, 3.45, .06, zinc, 1.73)
        for c in (1.05, 6.38):
            w.box(c, 3.9, .19, .23, .12, iron, .11)

    # Roof step faces the rear court.
    back = m.wall(S, N)
    back.panel(3.7, 8.92, 5.85, 2.33, iron)
    for i in range(4):
        back.panel(1.6+i*1.4, 9, 1.31, 2.12,
                   (window if i == 2 else glass)("577278"), .07)
    rear = m.wall(SE, NE)
    for i in range(3):
        rear.panel(1.62+i*2.02, 6.25, 1.28, 1.84, glass("506468"))
    for a, b in [(S, SE), (SE, NE), (NE, N)]:
        edge = m.wall(a, b)
        edge.box(edge.length/2, 8.8, edge.length, .18, .42, clay, -.1)
        edge.box(edge.length/2, 9.22, edge.length, .21, .08, zinc, -.1)

    # Pale raised strips on the high roof, plant and dark framed
    # glazing on the lower one. Equipment locations are approximate.
    for i in range(4):
        m.box(-6.9+1.2*i, -.85, 11.53, .91, 6, .13, "d1ccbb")
    for y in (-3.95, 2.17):
        m.box(-5.1, y, 11.53, 4.8, .12, .2, zinc)
    m.box(4.87, -3.02, 8.8, 5.42, 2.14, .23, iron)
    for i in range(7):
        m.box(2.59+i*.76, -3.02, 9.03, .68, 1.96, .045, glass("465963"))
    for x, y, size in ((1.07, .55, 1.65), (3.27, .2, 1.85), (5.69, .33, 2.05)):
        m.box(x, y, 8.8, size, 1.61, .32, iron)
        m.box(x, y, 9.12, size-.14, 1.48, .63, metal("958876"))
        if m.detail:
            m.column(x, y, 9.75, .47, .04, iron, 12)
            for j in range(-3, 4):
                m.box(x, y+j*.104, 9.79, .68, .038, .025, zinc)
    m.box(3.56, 1.65, 8.8, 6.9, .51, .56, zinc)
    for x in (-2.51, -3.17):
        m.column(x, -3.68, 11.53, .135, .96, zinc, 8)
        m.column(x, -3.68, 12.49, .19, .09, iron, 8)
