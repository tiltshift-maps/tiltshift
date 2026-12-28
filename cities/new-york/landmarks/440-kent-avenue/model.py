"""Schaefer Landing North. Local +X runs along the court toward Kent."""
from art import glass, metal, room_window, pavers

PLACE = dict(name="Schaefer Landing North", at=[-73.96927968, 40.70921894],
             angle=-8.79, group="building", replace=[[0, 0, 3, 3]],
             frame=320, view=[0, 0, 38, 18.24, 60, -71])

# Counterclockwise from the river end of the south elevation.
PLAN = [(-15.40,-8.92), (19.68,-8.92), (19.24,-6.97), (21.71,-6.97),
        (18.86,7.04), (16.10,7.04), (15.69,8.92), (-19.52,8.92),
        (-19.00,7.20), (-21.62,7.20), (-18.96,-7.14), (-15.79,-7.14)]
STONE = "e1c4ab"
FRAME = metal("456468")
PANEL = metal("729593")
TRIM = metal("a1b8b3")
ROOF = 72.6
STEP = (ROOF - 4.06) / 23


def elevation(m, wall, side):
    end = side in (3, 9)
    corner = side % 3 != 0
    bays = 1 if corner else 4 if end else 10
    w = wall.length / bays
    mid = wall.length / 2
    # Double-height frames pair the central rooms across seven floor pairs.
    if not corner:
        wall.panel(mid, 4.06+3*STEP, wall.length, 16*STEP, STONE, .04)
        wall.box(mid, 4.06+3*STEP-.12, wall.length, .23, .17, STONE, .055)
        for j in range(bays+1):
            s = max(.12, min(j*w, wall.length-.12))
            wall.box(s, 0, .47 if j and j<bays else .24, .23, 4.06+2*STEP,
                     STONE, .04)
            if m.detail:
                wall.panel(s, 4.06+3*STEP, .046, 16*STEP, "ae9784", .066)
                wall.box(s, ROOF-3*STEP, .2, .21, 3*STEP, PANEL, .06)
    for floor in range(24):
        z = 0 if not floor else 4.06+(floor-1)*STEP
        h = STEP if floor else 4.06
        shaft = 4 <= floor < 20 and not corner
        if m.detail:
            wall.panel(mid, z, wall.length, .057, "af9988" if shaft else FRAME, .082)
        if floor in (3, 20, 21):
            wall.box(mid, z, wall.length, .26, .14, TRIM, .05)
        for j in range(bays):
            s = (j+.5)*w
            pair = shaft and j in (bays//2-1, bays//2) and 5 <= floor <= 18
            sill = .56 if shaft else .15 if floor in (0,3,20) else .43
            height = h-sill-(.48 if shaft else .27)
            width = w-(.91 if shaft else .19 if corner else .54 if floor<3 else .32)
            if pair and floor % 2:
                wall.panel(s, z+h-.5, width, 1.1, PANEL, .095)
                if m.detail:
                    wall.panel(s, z+h-.14, width, .085, FRAME, .115)
            pane = room_window("62858c" if shaft else "547c83", *wall.pt(s,z+sill))
            wall.panel(s, z+sill, width, height, pane, .105)
            if m.detail:
                wall.panel(s, z+sill, .09, height, FRAME, .145)
                wall.panel(s, z+sill+height*.31, width, .074, FRAME, .145)
                wall.panel(s, z+sill+height, width+.06, .095, FRAME, .14)
                wall.panel(s, z+sill-.08, width+.06, .08, TRIM, .14)
                if corner:
                    wall.panel(s, z+.19, w, .06, FRAME, .105)
    # Small glazed guards at the four upper corner stacks.
    if side in (2, 4, 8, 10):
        for floor in (21,22,23):
            z = ROOF-(24-floor)*STEP
            wall.box(mid, z, wall.length, .91, .17, FRAME, .39)
            wall.panel(mid, z+.17, wall.length, .82, glass("7eabaa"), .84)
            wall.box(mid, z+.99, wall.length, .09, .075, TRIM, .84)


def build(m):
    m.prism(PLAN, 0, ROOF, PANEL, cap=pavers("d2c5b4"))
    walls = m.walls(PLAN)
    for i, wall in enumerate(walls):
        elevation(m, wall, i)
        wall.box(wall.length/2, ROOF-.19, wall.length, .38, .28, TRIM)
        wall.box(wall.length/2, ROOF+.09, wall.length, .22, .77, PANEL)
        if m.detail:
            wall.box(wall.length/2, ROOF+.86, wall.length, .3, .08, "e2e0d3")

    # Lobby canopy folds around the southeast corner above the paired doors.
    for i, span in ((0, 5.35), (1, walls[1].length), (2, walls[2].length), (3, 4.1)):
        wall = walls[i]
        s = wall.length-span/2 if i == 0 else span/2
        wall.box(s, 3.25, span, 1.55, .23, FRAME, .73)
        if m.detail:
            for j in range(4):
                wall.box(s+span*(j/4-.375), 3.48, .11, 1.5, .12, TRIM, .74)
    for s in (.9, 1.92):
        walls[3].panel(s, .05, 1.02, 3.2, FRAME, .18)
        walls[3].panel(s, .13, .89, 2.93, glass("344e50"), .21)

    # CityGML planes after registration to the longer footprint edges.
    rooms = [
        ([(-16.25,-3.04),(-10.29,-3.13),(-10.28,-.35),(-12.18,-.33),
          (-12.15,4.8),(-16.15,4.88)], 75.7),
        ([(11.98,-2.79),(17.59,-2.68),(17.41,3.81),(11.86,3.71)], 75.8),
        ([(.71,3.82),(8.81,3.81),(8.77,6.9),(.68,6.85)], 75.8),
        ([(.69,-3.01),(8.79,-3.03),(8.81,3.81),(.71,3.82)], 82.3)]
    for ring, top in rooms:
        m.prism(ring, ROOF, top, "b79979", cap="b8b6a9")
        if m.detail:
            for wall in m.walls(ring):
                wall.box(wall.length/2, top-.18, wall.length, .2, .18, "eee4d3")
    if m.detail:
        for y in (-.9, 1.4):
            m.box(8.83, y, 78, .12, 1.4, 1.85, FRAME)
            for j in range(7):
                m.box(8.91, y, 78.12+j*.24, .1, 1.4, .08, TRIM)
        for x in (-8.7, -5.2):
            for y in (-5, 1):
                m.box(x, y, ROOF, .15, .15, 2.42, FRAME)
            m.box(x, -2, ROOF+2.42, .15, 6.2, .18, FRAME)
        for j in range(11):
            m.box(-6.95, -5+j*.6, ROOF+2.6, 4, .14, .13, "a38a73")
        for x in (-12,-3,10,14,17):
            m.box(x, -5.9, ROOF, 2, .8, .49, "968778")
            m.box(x, -5.9, ROOF+.49, 1.88, .7, .38, "80874d")
