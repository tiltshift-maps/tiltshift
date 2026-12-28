"""Theodorus Bailey House, east side of Broadway."""
from art import brick, glass, metal, room_window, window

# Survey vertices from Broadway north, plus the registered roof break.
N = (-11.39145, 5.79585)
S = (-12.66871, -2.02233)
R = (14.01917, 1.64442)
T = (9.93650, -5.71543)
A = (3.259, 3.4023)
B = (1.981, -4.4156)

PLACE = dict(name="Theodorus Bailey House (864 Broadway)",
             at=[-73.98996588, 40.73732075], group="building",
             view=[-9.7, 1.5, 9.2, 20.65, 46, 106],
             replace=[[0, 0, 1, 1]],
             # 866's generated southern edge lies inside this narrow band.
             buildingCut=[[(-11.50, 4.905), (13.5292496, .761238), R, N]])

iron = metal("292932")
lip = metal("48464a")
stone = "b78f80"


def build(m):
    front = m.wall(N, S)
    back = m.wall(B, A)
    m.prism([N, S, B, A], 0, 16.25, brick("aa5541"), cap="777373")
    m.prism([B, T, R, A], 0, 6.28, brick("885246"), cap="696866")
    for edge in (m.wall(S, B), m.wall(A, N), back):
        edge.box(edge.length/2, 16.25, edge.length, .22, .4, brick("91503f"), -.11)
        edge.box(edge.length/2, 16.65, edge.length, .22, .06, "baa69a", -.11)
    for edge in (m.wall(B, T), m.wall(T, R), m.wall(R, A)):
        edge.box(edge.length/2, 6.28, edge.length-.14, .18, .22, "968b80", -.10)

    # The upper sashes get markedly shorter under the attic cornice.
    c = front.length/2
    for floor, (z, h) in enumerate(((4.68, 2.82), (9.04, 2.27), (12.68, 1.40))):
        for bay in range(3):
            s = c + (bay-1)*2.58
            occupied = (floor, bay) in {(0, 0), (1, 2)}
            tint = (window if occupied else glass)(("526270", "43586b", "526878")[floor])
            front.panel(s, z, 1.22, h, iron)
            front.panel(s, z+.105, 1.02, h-.21, tint, .066)
            front.box(s, z-.135, 1.37, .21, .135, stone, .092)
            front.box(s, z+h, 1.42, .16, .245, stone, .069)
            front.panel(s, z+h*.5, 1.08, .083, iron, .107)
            if m.detail:
                front.box(s, z+h+.245, 1.51, .215, .084, "c7a294", .095)
                front.panel(s, z+.09, .032, h-.18, iron, .091)
                for jamb in (s-.564, s+.564):
                    front.box(jamb, z, .098, .116, h, iron, .061)
                if floor == 2 and bay == 1:
                    for i in range(6):
                        front.panel(s, z+.14+i*.085, 1, .05, "87837b", .082)

    # Full width black joinery. Shop left, separate loft entrance right.
    front.box(c, 0, front.length-.02, .145, 4.34, iron, .068)
    for i, s in enumerate((2.64, 4.02, 5.40)):
        front.panel(s, .84, 1.27, 2.65, room_window("344350", *front.pt(s, .84)), .175)
        if m.detail:
            front.panel(s, .19, 1.23, .47, "383438", .177)
            front.panel(s, 2.99, 1.27, .44, glass("54616b"), .205)
    front.box(4.02, .757, 4.25, .25, .085, "827f79", .154)
    for s in (1.07, 6.97):
        front.panel(s, .08, 1.16, 2.78, "393339", .184)
        front.panel(s, 2.94, 1.16, .53, glass("45515a"), .183)
        if s < c:
            front.panel(s, .29, 1.01, 2.47, glass("374654"), .215)
            front.panel(s, .025, 1.15, .25, "a39c90", .215)
        else:
            front.panel(s, 1.86, .36, .35, glass("706864"), .216)
        if m.detail:
            front.box(s-.46, 1, .047, .10, .38, metal("c6ad83"), .258)
    for s in (.19, 1.77, 6.27, 7.75):
        front.box(s, 0, .255, .26, 3.58, iron, .134)
        if m.detail:
            front.box(s, 0, .32, .31, .22, lip, .165)
    front.box(c, 3.54, 7.91, .22, .75, "302d30", .172)
    front.box(3.31, 3.715, 2.03, .106, .405, "963e30", .33)
    front.box(c, 4.29, 7.91, .38, .18, "e0d4c4", .184)
    front.box(c, 4.47, 7.91, .25, .075, stone, .12)

    for z, h, depth, paint in ((15.28, .55, .16, iron), (15.83, .23, .29, "201f26"),
                               (16.06, .13, .54, lip), (16.19, .43, .47, iron),
                               (16.62, .18, .63, lip)):
        front.box(c, z, 7.92, depth, h, paint, depth/2)
    front.box(c, 16.25, 7.92, .26, .55, iron, -.13)
    if m.detail:
        for i in range(47):
            front.box(.144+i*.166, 15.855, .087, .148, .205, lip, .354)
        for s in (.074, front.length-.074):
            front.box(s, 4.55, .092, .128, 11.25, lip, .12)

    for z, h in ((6.73, 1.14), (9.14, 2), (12.75, 1.35)):
        for s in (1.42, 4.02, 6.47):
            back.panel(s, z, 1.18, h, iron)
            back.panel(s, z+.08, 1, h-.16, room_window("475561", *back.pt(s, z)), .07)
            if m.detail:
                back.box(s, z-.12, 1.3, .23, .12, stone, .08)
                back.panel(s, z+h*.5, 1, .07, iron, .1)

    # Low service curbs, hatches and roof vents in the shadow of 860.
    for s, depth, w, d, z in ((2.1, 4.6, 2.1, 1, 16.25), (5.5, 9, 1.36, 1.52, 16.25),
                              (4, 11.2, 1.95, 1.03, 16.25), (3.5, 18, 1.55, 1.4, 6.28)):
        front.box(s, z, w, d, .34, "918980", -depth)
        front.box(s, z+.34, w+.07, d+.07, .09, "b7b4aa", -depth)
        if m.detail:
            for j in range(4):
                front.box(s+(j-1.5)*w*.22, z+.43, w*.16, d*.75, .035, metal("566069"), -depth)
    for s, depth in ((.72, 4), (6.96, 11), (5.8, 6)):
        m.column(*front.xy(s, -depth), 16.25, .145, .55, lip, 8)
