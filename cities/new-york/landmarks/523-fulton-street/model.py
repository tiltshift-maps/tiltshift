"""Fulton Mall between Duffield and Albee Square."""
from art import brick, glass, metal, room_window

# Collinear intermediate survey points omitted. Start at Duffield and walk east.
PLAN = [(-36.5377, -2.9422), (16.9303, -31.6505), (23.9431, -31.9149),
        (26.0582, 24.2814), (-5.1953, 25.4594), (-5.6176, 14.2371),
        (-16.9918, 14.6658), (-16.9197, 16.5829), (-35.7763, 17.2935)]
PLACE = dict(name="523–545 Fulton Street", at=[-73.98389316, 40.69040953],
             angle=0, group="building", view=[3, -12, 5, 19.34, 49, -32],
             replace=[[0, 0, 5, 5]],
             buildingCut=[[(-35.775, 17.292), (-35.812, 16.26), (-16.960, 15.55), (-16.921, 16.581)]])

iron = metal("292932")
coping = metal("777778")
stone = "d7cec0"
masonry = brick("57545a")


def frontage(m, w, bays, shops, face):
    L = w.length
    w.box(L/2, 4.25, L, .34, .25, stone, .09)
    w.box(L/2, 11.95, L, .22, .12, iron, .04)
    pitch = L/bays
    for floor, sill in enumerate((4.78, 8.18)):
        for i in range(bays):
            x = (i+.5)*pitch
            width = pitch*(.69 if bays > 1 else .76)
            t = (i*3 + floor*2 + face) % 5
            pane = room_window(("829498", "9baaa5", "657981", "adb7ad", "879ba2")[t],
                               *w.pt(x, sill))
            w.panel(x, sill-.12, width+.34, 2.42, "29262a", .05)
            w.panel(x, sill, width, 2.14, pane, .10)
            if m.detail:
                w.box(x, sill-.13, width+.18, .31, .10, iron, .13)
                w.box(x, sill+2.16, width+.18, .28, .09, iron, .12)
                for side in (-1, 1):
                    w.box(x+side*(width/2+.05), sill, .09, .22, 2.14, iron, .10)
                    w.panel(x+side*width*.245, sill, .085, 2.14, iron, .16)
                if t in (0, 2):
                    w.panel(x, sill+1.79, width, .35, "a5aaa2", .13)

    # Separate shopfronts with a narrower supermarket entrance and deep fascia.
    start = 0
    for i, span in enumerate(shops):
        size = L*span/sum(shops)
        x = start+size/2
        start += size
        entry = face == 0 and i == 3
        width = size-.38
        sign = (("38405a", "49495a", stone, "303239", "343339", "565352", stone)
                if face == 0 else (stone, "504e50", "474447", stone, "373640", "57545a"))
        w.panel(x, .04, size-.05, 4.15, stone, .045)
        w.panel(x, .08, width, 3.12, iron, .09)
        w.box(x, 3.23, size-.08, .42, .94, sign[i], .16)
        n = max(2, round(width/1.55))
        for j in range(n):
            s = x+(j+.5-n/2)*width/n
            door = j in (n//2-1, n//2)
            tint = room_window("455a64" if door else "72878c", *w.pt(s, .3))
            z = .12 if door else .35
            w.panel(s, z, width/n-.10, 3.10-z, tint, .14)
            if m.detail:
                w.panel(s, 2.51, width/n-.08, .09, iron, .21)
                if door:
                    w.box(s+(.30 if j<n//2 else -.30), .85, .055, .16, .62, coping, .19)
                else:
                    w.panel(s, .15, width/n-.10, .16, coping, .15)
        if entry or (face == 0 and i == 1):
            w.box(x, 3.08, width+.16, 1.22, .14, iron, .53)
            w.box(x, 2.81, width+.16, .12, .27, "384467" if not entry else "575963", 1.06)


def plant(m, x, y, length, angle):
    m.box(x, y, 12.1, 2.48, length+.42, .31, iron, angle)
    m.box(x, y, 12.41, 2.16, length, 1.23, "bcbcb2", angle)
    if m.detail:
        from math import cos, sin
        for i in range(int(length/2)):
            d = 2*i+1-length/2
            a, b = x-d*sin(angle), y+d*cos(angle)
            m.column(a, b, 13.64, .72, .10, iron, 12)
            m.column(a, b, 13.74, .48, .04, coping, 12)


def build(m):
    m.prism(PLAN, 0, 12.1, masonry, "626167")
    walls = m.walls(PLAN)
    frontage(m, walls[0], 12, [8, 10, 8, 4, 12, 10, 9], 0)
    frontage(m, walls[1], 1, [1], 1)
    frontage(m, walls[2], 10, [10, 9, 11, 8, 10, 8], 2)
    frontage(m, walls[8], 4, [9, 11], 3)

    # Raised roofs re-registered to the footprint's inside corners.
    m.prism([(-35.993, 11.54), (-17.137, 10.83), PLAN[7], PLAN[8]],
            12.1, 15.6, brick("6c5c56"), "8d7366")
    m.prism([(-5.603, 14.62), (-3.04, 14.52), (-2.9, 18.34), (-5.46, 18.44)],
            12.1, 15.5, masonry, "918f89")
    for x, y in [(-30, 14.3), (-23, 14.04)]:
        m.box(x, y, 15.6, 4.6, 2.7, .28, iron, -.0377)
        m.box(x, y, 15.88, 4.28, 2.38, .48, "cccac2", -.0377)
    for w in walls[:4]+walls[8:]:
        w.box(w.length/2, 12.1, w.length, .29, .36, masonry, -.16)
        w.box(w.length/2, 12.46, w.length+.04, .38, .09, coping, -.16)
    plant(m, 16, -25, 6.8, -.493)
    plant(m, 22, 10, 8, -.038)
    plant(m, -14, -10, 5, -.493)
    plant(m, -22, 3, 6, -.493)
    # Lighter resurfaced portion at the Duffield end.
    m.prism([(-35.9, -2.6), (-27.8, -6.95), (-20.4, 6.9),
             (-26.1, 10.65), (-35.45, 11.0)], 12.1, 12.16, "948c87")
    # Service dogleg behind the Fulton shops
    for i, w in enumerate(m.walls([(-8, -16), (0, 0), (-12, 6), (-15, 5)])[:3]):
        w.box(w.length/2, 12.1, w.length+.28, .79, .69+.06*i, "a1a2a0")
    if m.detail:
        for x, y in [(0, 21), (4, 17), (19, 20), (10, -7), (-7, 1), (22, -1)]:
            m.box(x, y, 12.1, 1.42, 1.24, .36, iron, -.038)
            m.column(x, y, 12.46, .44, .55, coping, 10)
