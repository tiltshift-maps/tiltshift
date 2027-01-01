"""Silver panel front on a deep, skew-ended Broadway row house lot."""
from art import brick, glass, metal, room_window

SW = (-12.59178, -1.37400)
SE = (10.54752, -4.61426)
NE = (11.42537, 1.65405)
NW = (-9.30579, 4.55701)
LOT = [SW, SE, NE, NW]
# One metre inside the north edge, following the splayed rear boundary.
PLACE = dict(name="1147 Broadway", at=[-73.98921176, 40.74417313],
             group="building", angle=0, frame=320, view=[10.8, -1.4, 11, 21.08, 49, -54],
             detail=54, replace=[[0, 0, 2, 2]],
             buildingCut=[[(-9.838, 3.596), (11.284, .656), NE, NW]])

pearl = metal("d9d5c9")
zinc = metal("aaa79f")
iron = metal("303640")
blue = metal("153947")
edge = metal("335766")


def build(m):
    face = m.wall(SE, NE)
    c = face.length / 2
    # Recess the retail line behind the two projecting cheeks.
    m.prism([SW, face.xy(0, -.62), face.xy(2*c, -.62), NW],
            0, 5.46, brick("927165"), cap=False)
    m.prism(LOT, 5.46, 19.14, brick("ac9182"), cap="b9b6aa")
    face.box(c, 0, 2*c, .62, .14, "827e73", -.31)
    face.panel(c, .14, 6.3, 4.21, blue, -.59)
    for s in (.21, 4.88, 6.12):
        face.box(s, .14, .39 if s != 4.88 else .22, .69, 4.22, blue, -.28)
    # Narrow office entry to the right of the shop.
    for i, s in enumerate((.94, 2.025, 3.11, 4.195, 5.46)):
        door = i in (0, 4)
        width = .83 if i == 4 else .98
        pane = room_window("426270", *face.pt(s, .45))
        face.panel(s, .48, width, 1.77, pane, -.55)
        face.panel(s, 2.36, width, .89 if i < 4 else 1.81, pane, -.55)
        if m.detail:
            face.box(s, .24, width, .08, .17, edge, -.51)
            if door:
                face.box(s+.31, .93, .045, .09, .55, pearl, -.46)
            if i < 4:
                face.panel(s, 3.39, width, .83, iron, -.54)
                if i in (0, 3):
                    for j in range(7):
                        face.box(s, 3.43+j*.11, width, .09, .04, edge, -.48)
    face.box(c, 4.35, 6.31, .81, 1.11, blue, -.17)
    for z in (4.35, 5.31, 5.43):
        face.box(c, z, 6.31, .14, .065, edge, .26)

    # Two paired stories separated by a projecting belt. The fourth story
    # alone has a continuous intermediate sash rail.
    for s in (.31, 2*c-.31):
        face.box(s, 5.46, .62, .16, 13.68, pearl, .058)
    levels = [(5.5, 2.97), (8.97, 1.84), (12.08, 3.62), (16.98, 1.72)]
    for row, (z, h) in enumerate(levels):
        face.panel(c, z, 5.12, h, iron, .036)
        for i in range(4):
            s = c + (i-1.5)*1.26
            tint = ("647988", "80929a", "526878", "758b96")[(i+row*3)%4]
            face.panel(s, z+.065, 1.18, h-.13, room_window(tint, *face.pt(s, z)), .069)
            if m.detail:
                face.box(s-.63, z, .058, .09, h, iron, .09)
        if row == 2:
            face.box(c, z+1.93, 5.08, .09, .09, iron, .1)
        end = levels[row+1][0] if row < 3 else 19.14
        belt = row == 0
        face.box(c, z+h, 6.32 if belt else 5.095, .25 if belt else .12,
                 end-z-h, zinc if belt else pearl, .12 if belt else .054)
        if m.detail:
            face.box(c, z-.032, 5.1, .11, .045, iron, .113)
            if row in (1, 2):
                face.panel(c, z+h, .021, end-z-h, zinc, .127)
    face.box(c, 19.14, 6.33, .34, .32, pearl, -.045)
    face.box(c, 19.46, 6.33, .43, .075, iron, -.035)

    for a, b in ((SW, SE), (NE, NW), (NW, SW)):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 19.14, wall.length, .17, .31, "92786c", -.09)
        wall.box(wall.length/2, 19.45, wall.length, .19, .06, zinc, -.095)

    # Keep the street half open. Cluster service equipment behind it.
    side = m.wall(SW, SE)
    side.box(5.3, 19.14, 4.8, 2.35, 1.74, "95847a", -2)
    side.box(5.3, 20.88, 4.97, 2.51, .13, zinc, -2)
    side.box(7.75, 19.14, 4.3, .59, .56, zinc, -4.33)
    for x, d in ((9, 1.64), (10.86, 1.64), (12.74, 1.64), (9.93, 3.17)):
        side.box(x, 19.14, 1.46, 1.17, .23, iron, -d)
        side.box(x, 19.37, 1.33, 1.08, .79, pearl, -d)
        if m.detail:
            m.column(*side.xy(x, -d), 20.16, .39, .045, iron, 10)
            m.column(*side.xy(x, -d), 20.205, .115, .035, zinc, 8)
    if m.detail:
        for d in (4.85, 5.08):
            side.box(11.48, 19.14, 7.87, .106, .18, pearl, -d)
        for x in (4.6, 6.02):
            m.column(*side.xy(x, -3.85), 19.14, .19, .91, iron, 8)
