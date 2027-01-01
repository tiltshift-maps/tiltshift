"""927 Broadway. Three tiers of round heads above a metal shop front."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, edges, convex_parts

# NYC footprint in local metres, walking north on Broadway.
A = (11.219313, -5.753475)
B = (11.956145, 1.150361)
C = (-4.177838, 2.872352)
D = (-4.579243, 2.915199)
E = (-10.816775, 6.542730)
F = (-12.641798, 7.604143)
G = (-14.803400, 3.683478)
H = (.884307, -4.650360)
PLAN = [A, B, C, D, E, F, G, H]

# Command 174 occupies the very end of the west party wall. Cull only
# buried faces there, retaining its complete tall return above our roof.
REAR = [(-13.003891, 6.947386), (-12.523409, 6.681994), (-14.329201, 3.431567)]
BODY = PLAN[:6] + REAR + [H]
# Clip the low north shell only within our shared wall and the thickness
# of our projecting front. Both neighbors keep their representative points.
CUTS = convex_parts([(12.23455, 1.12065), D, E, (-10.92, 5.20),
                     (-4.75, 1.6), (12.08, -.30)])
PLACE = dict(name="927 Broadway", at=[-73.98980497, 40.74023955],
             group="building", angle=0, view=[6, -5, 8.8, 20.52, 56, -122],
             replace=[[0, 0, 2, 2]], buildingCut=CUTS)

iron = metal("303139")
cream = "f7e6bd"
shade = "49323a"
plum = brick("764c58")
rim = metal("baaa89")


def arcade(m, w, s, sill, bay):
    spring = sill + 1.52
    pane = room_window(("547185", "728b97", "466276")[bay], *w.pt(s, sill))
    n = 18 if m.detail else 8

    def at(r, a, depth):
        return w.pt(s + r*cos(a), spring + r*sin(a), depth)

    def band(inner, outer, depth, color, teeth=False):
        for j in range(n):
            a, b = pi*j/n, pi*(j + (.52 if teeth else 1))/n
            m.quad(at(inner, a, depth), at(outer, a, depth),
                   at(outer, b, depth), at(inner, b, depth), color)

    # Share the spring point across the fan and both lower lights.
    center = w.pt(s, spring, .325)
    for j in range(n):
        m.tri(center, at(.625, pi*j/n, .325), at(.625, pi*(j+1)/n, .325), pane)
    for offset in (-.3125, .3125):
        w.panel(s+offset, sill, .625, 1.52, pane, .325)
    band(.625, .69, .35, iron)
    band(.69, .775, .375, cream)
    band(.775, 1.015, .33, shade)
    band(1.015, 1.09, .39, cream)
    if m.detail:
        band(.89, 1.015, .37, "ddcfac", True)
    for side in (-1, 1):
        w.panel(s+side*.657, sill, .065, 1.52, iron, .35)
        w.box(s+side*.732, sill, .085, .105, 1.52, cream, .338)
    w.box(s, sill-.11, 1.64, .22, .12, cream, .37)
    w.panel(s, sill+.92, 1.26, .073, iron, .37)
    if m.detail and bay == 0 and sill < 14:
        w.box(s, sill, .82, .48, .47, metal("c1bbb0"), .55)
        w.panel(s, sill+.07, .69, .33, iron, .805)
        for k in range(4):
            w.panel(s, sill+.1+.08*k, .68, .027, "939997", .83)


def shop(m, w, L):
    w.panel(L/2, 0, L, 7.96, iron, .32)
    # Display, recessed entrance surround, second display, residential door.
    for i, (s, width) in enumerate(((1.19, 1.93), (2.91, 1.36),
                                    (4.58, 1.81), (6.22, 1.08))):
        door = i in (1, 3)
        z = .12 if door else .34
        w.panel(s, z, width, 3.28-z, glass(("66828a","364959","819496","293748")[i]), .36)
        if door:
            for side in (-1, 1):
                w.box(s+side*width/2, 0, .10, .25, 3.31, iron, .425)
            w.panel(s, 2.53, width, .11, iron, .40)
            if m.detail:
                w.box(s-.35, .93, .04, .08, .57, rim, .43)
    w.box(L/2, 3.30, L, .21, 1.18, metal("414049"), .38)
    w.box(L/2, 4.48, L, .38, .14, iron, .43)
    for i in range(4):
        s = L/2+(i-1.5)*1.39
        w.panel(s, 4.76, 1.32, 1.98, room_window("758a93", *w.pt(s, 4.76)), .375)
        if i in (1, 2):
            w.panel(s, 5.34, 1.34, .07, iron, .407)
    w.box(L/2, 7.82, L, .32, .18, iron, .40)
    if m.detail:
        for i in range(24):
            w.box((i+.5)*L/24, 4.36, .115, .12, .12, iron, .51)


def build(m):
    m.prism(BODY, 0, 19.27, brick("926359"), "898380")
    w = m.wall(A, B)
    L = w.length
    w.box(L/2, 0, L, .31, 19.27, plum, .15)
    shop(m, w, L)
    for z in (8.4, 11.9, 15.4):
        for i in range(3):
            arcade(m, w, (i+.5)*L/3, z, i)
        for j in range(4):
            width = L/3-1.54
            s = min(L-width/4, max(width/4, j*L/3))
            w.box(s, z+1.43, width if j in (1,2) else width/2, .14, .1, cream, .35)

    w.box(L/2, 18.39, L, .22, .18, shade, .39)
    w.box(L/2, 18.94, L, .44, .22, plum, .49)
    w.box(L/2, 19.16, L, .72, .15, rim, .48)
    for j in range(4):
        s = .34+j*(L-.68)/3
        for k in range(4):
            w.box(s, 18.23+.18*k, .29+.043*k, .25+.075*k, .16, shade, .43)
    if m.detail:
        for j in range(27):
            w.box((j+.5)*L/27, 18.72, .136, .2, .21, plum, .43)
    for a, b in edges(BODY):
        v = m.wall(a, b)
        v.box(v.length/2, 19.27, v.length, .14, .32, "a69584", -.08)
    w.box(L/2, 19.97, L-.36, .05, .055, iron, -.17)
    for j in range(9 if m.detail else 3):
        w.box(.18+j*(L-.36)/(8 if m.detail else 2), 19.55, .042, .05, .42, iron, -.17)
    # Low service fittings along the shaded roof.
    for s in (1.47, 2.88, 4.29):
        w.box(s, 19.27, .95, 1.21, .49, metal("aaa79c"), -8)
        w.box(s, 19.76, .67, .84, .06, iron, -8)
    m.box(-7.25, 2.35, 19.27, 2.55, 1.65, .86, "a2907d", -.49, top="cdc8b9")
