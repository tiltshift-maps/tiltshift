"""The acute retail corner at Charles Street, in local east/north metres."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="37 Greenwich Avenue / 2 Charles Street",
             at=[-74.00052279, 40.73517469], group="building",
             view=[1, .7, 7.3, 20.55, 62, -128],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-.05, -5.08), (9.46, -1.08),
                           (9.41, -.97), (-.08, -4.97)]])

A, B, C = (9.46, -1.08), (6.58, 5.59), (-8.75, 2.62)
D, E, F, G = (-7.20, -5.36), (-2.44, -4.44), (-2.23, -5.50), (-.05, -5.08)
I, H = (-7.618, -3.208), (-4.05, -1.71)
iron = metal("363639")
teal, edge = "638889", "93aca7"
stone, shade = "946752", "624338"


def sash(w, s, z, h, detail, sealed=False):
    w.box(s, z-.105, 1.27, .22, .105, stone, .065)
    w.box(s, z+h, 1.33, .18, .185, stone, .055)
    w.panel(s, z, 1.08, h, shade if sealed else iron)
    if detail:
        w.box(s, z+h+.185, 1.4, .235, .06, shade, .075)
    if sealed:
        w.panel(s, z+.09, .92, h-.18, brick("ab624a"), .053)
        return
    w.panel(s, z+.075, .92, h-.15, room_window("526473", *w.pt(s, z)), .055)
    if detail:
        w.panel(s, z+h*.51, .96, .068, iron, .075)
        for side in (-.5, .5):
            w.box(s+side, z, .07, .11, h, iron, .045)


def crown(w, n, detail):
    mid = w.length/2
    for z, h, d, color in [(13.37,.11,.19,shade),(13.48,.53,.17,"784c3c"),
                            (14.01,.18,.36,shade),(14.19,.15,.52,"956552")]:
        w.box(mid, z, w.length, d, h, color, d*.4)
    if detail:
        for j in range(n):
            s = (j+.5)*w.length/n
            w.box(s, 13.53, .135, .29, .48, stone, .12)
            # Small scalloped relief in the frieze
            if j:
                for k in range(5):
                    x = s + (k-4.5)*w.length/(5*n)
                    w.box(x, 13.60+.045*(k-2)**2, .16, .07, .063, "bd8e6a", .16)


def shop(w, detail):
    mid = w.length/2
    w.box(mid, 0, w.length, .09, 4.12, teal, .04)
    for x in (mid-2.03, mid+2.03):
        w.box(x, .02, 2.54, .34, 3.56, teal, .22)
        w.panel(x, .87, 2.32, 1.91, glass("79949b"), .435)
        w.panel(x, 2.92, 2.28, .56, "eee6d4", .409)
        if detail:
            w.panel(x, .22, 2.21, .41, "46676a", .426)
            for z in (.14, .735, 2.8, 3.51):
                w.box(x, z, 2.51, .14, .076, edge, .44)
    for x in (.165, w.length-.165):
        w.box(x, 0, .32, .45, 3.59, teal, .205)
        if detail:
            w.panel(x, .21, .18, 3.24, edge, .45)
    w.box(mid, 0, 1.52, .48, .19, "aaa192", .24)
    for x, width in ((mid-.48,.39), (mid+.22,.83)):
        w.panel(x, .37, width, 2.27, window("637f83"), .14)
    w.box(mid, 3.58, w.length, .48, .31, teal, .19)
    w.box(mid, 3.89, w.length+.06, .61, .23, edge, .245)
    if detail:
        w.box(mid-.115, 1.08, .05, .11, .45, "c29853", .14)
        w.box(mid-.13, 2.87, .72, .54, .53, "aaa8a0", .26)
        for k in range(6):
            w.panel(mid-.13, 2.94+.064*k, .61, .039, iron, .547)


def escape(m, w):
    mid = w.length/2
    for j, z in enumerate((4.43, 7.65, 10.87)):
        w.box(mid, z-.11, 3.56, 1.01, .11, iron, .49)
        for x in (mid-1.74, mid+1.74):
            w.box(x, z+.87, .055, 1, .055, iron, .49)
            w.box(x, z, .055, .055, .87, iron, .04)
        w.box(mid, z+.87, 3.55, .065, .055, iron, .96)
        count = 16 if m.detail else 6
        for k in range(count+1):
            w.box(mid-1.74+3.48*k/count, z, .046, .051, .87, iron, .96)
        if j < 2:
            direction = 1 if j == 0 else -1
            for out in (.26,.80):
                m.beam(w.pt(mid+direction, z, out),
                       w.pt(mid-direction, z+3.17, out), .064, iron, 4)
            if m.detail:
                for k in range(1,14):
                    w.box(mid+direction*(1-k/7), z+3.17*k/14, .19, .59, .045, iron, .53)
    for x in (mid-1.38,mid-.91):
        w.box(x, 3.37, .04, .08, 8.36, iron, 1.)
    for k in range(28 if m.detail else 14):
        w.box(mid-1.145, 3.38+k*(.3 if m.detail else .6), .5, .047, .038, iron, 1.02)


def build(m):
    main = [A,B,C,I,H,E,F,G]
    m.prism(main, 0, 14.34, brick("bb684c"), cap="aaa9a2")
    m.prism([I,D,E,H], 0, 4.4, brick("955744"), cap="807c74")
    front, side = m.wall(A,B), m.wall(B,C)
    shop(front, m.detail)
    for j, z in enumerate((4.57,7.79,11.01)):
        h = (2.12,2.03,1.87)[j]
        for x in (1.26,front.length/2,front.length-1.26):
            sash(front, x, z, h, m.detail)
        for x in (1.43,4.08,6.62,9.18,12.02,14.28):
            sash(side, x, z, h, m.detail, x==1.43 and j>0)
    crown(front, 10, m.detail)
    crown(side, 20, m.detail)
    escape(m, front)
    for x in (1.43,4.08,6.62,9.18,12.02):
        sash(side, x, .96, 2.23, m.detail)
    side.box(14.28, 0, 1.58, .19, 3.29, stone, .07)
    side.panel(14.28, .19, 1.26, 2.94, "303d39", .18)
    side.panel(14.28, 2.64, 1.08, .39, glass("597075"), .2)
    side.box(14.28, 0, 1.78, .52, .19, "a69a88", .25)
    if m.detail:
        for z in (.41,1.42):
            side.panel(14.28, z, .96, .85, teal, .212)
        side.box(14.28, 3.29, 1.85, .31, .14, shade, .12)
    for w in m.walls(main):
        w.box(w.length/2, 14.34, w.length, .14, .29, "82756c", -.07)
    # Low roof furniture, light over the stair, and party-wall flue.
    side.box(5.65, 14.34, .96, 1.16, .63, "696c68", -1.86)
    side.box(5.65, 14.97, 1.09, 1.28, .09, "cbc7b9", -1.86)
    side.box(11.9, 14.34, 1.54, 2.17, .32, "ded9c9", -3.6)
    side.box(11.9, 14.66, 1.27, 1.89, .09, glass("71848b"), -3.6)
    side.box(14.86, 14.34, .64, 1.25, 1.61, brick("884d3d"), -4.59)
    side.box(14.86, 15.95, .79, 1.41, .15, "ad9983", -4.59)
    if m.detail:
        for i in range(4):
            side.box(11.9, 14.75, 1.32, .054, .05, "ded9c9", -4.35+.5*i)
        for i in range(5):
            side.panel(5.65, 14.46+i*.091, .72, .052, iron, -1.26)
