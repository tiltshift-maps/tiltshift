"""Bradish Johnson Building. Local X follows East 21st toward Broadway."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Bradish Johnson Building", at=[-73.98998559, 40.74021876],
             angle=-28.87, group="building", replace=[[0, 0, 6, 6]],
             view=[-4, -2, 33, 18.61, 53, 103])

PLAN = [(-26.857, -7.970), (32.296, -7.969), (24.848, 9.767),
        (15.265, 5.743), (-2.496, 5.467), (-2.497, 9.944),
        (-3.920, 9.944), (-26.857, 9.943)]
STONE = ashlar("dfcdb5")
BUFF = brick("cfae88")
CREAM = "f3e2c7"
SHADE = "937961"
FRAME = metal("403b38")
BRASS = metal("c6a05b")


def frontage(m, wall, count, broadway=False):
    long = count == 9
    step = (wall.length - .72) / count
    mid = wall.length / 2

    def belt(z, h, d, paint):
        wall.box(mid, z, wall.length, d, h, paint, d*.43)

    # Stone base, mosaic string course, attic and projecting crown.
    for course in [(13.55, .25, .48, SHADE), (13.8, .4, .59, CREAM),
                   (49.85, .48, .25, "82775b"), (50.33, .19, .46, CREAM),
                   (60.88, .34, .47, SHADE), (61.22, .42, .76, STONE),
                   (61.64, .24, .93, CREAM), (61.88, .3, .34, SHADE),
                   (62.18, .21, .52, STONE), (63.17, .23, .42, CREAM)]:
        belt(*course)

    for j in range(count+1):
        x = .36 + step*j
        width = .69 if j in (0, count) else 1.18
        wall.box(x, 0, width, .32, 13.53, STONE, .05)
        wall.box(x, 50.53, width, .43, 10.34, STONE, .09)
        if m.detail:
            for z in (13.04, 60.35):
                wall.box(x, z, width+.24, .56, .33, CREAM, .14)
            for shift in (-.29, 0, .29):
                wall.panel(x+shift*width, 51, .073, 9.1, "bba78e", .33)

    for j in range(count):
        x = .36 + step*(j+.5)
        span = step-1.42
        arcade = long and 2 <= j < 7
        entry = (long and j == 4) or (not long and not broadway and j == 1)
        wall.panel(x, .12, span, 5.18, FRAME)
        for k in (-1, 0, 1):
            wall.panel(x+k*span*.32, .27, span*.30, 3.39,
                       glass("344349" if entry else "52626a"), .08)
        wall.panel(x, 4.01, span-.24, 1.08, glass("728084"), .08)
        if entry:
            wall.box(x, 3.71, span+.75, 2.48, .31, FRAME, 1.18)
            wall.box(x, 3.85, span+.8, .12, .07, BRASS, 2.43)
            if m.detail:
                wall.panel(x, .22, .12, 3.4, BRASS, .13)
                for sign in (-1, 1):
                    s = x+sign*span*.4
                    m.beam(wall.pt(s, 5.4), wall.pt(s, 4, 2.2), .055, FRAME)
        elif broadway or (long and j >= 7):
            m.quad(wall.pt(x-span/2, 3.51, 1.13), wall.pt(x+span/2, 3.51, 1.13),
                   wall.pt(x+span/2, 4.48), wall.pt(x-span/2, 4.48), FRAME)
            wall.panel(x, 3.29, span, .24, FRAME, 1.13)

        # Deep grouped lights in the central run contrast with paired punches.
        if arcade:
            for side in ([-1, 1] if j == 2 else [1]):
                wall.box(x+side*step*.5, 14.2, .91, .31, 35.64, BUFF, .04)
        for floor in range(1, 16):
            if floor < 3:
                z, h = 6.01+(floor-1)*3.84, 3.09
            elif floor < 13:
                z, h = 14.56+(floor-3)*3.54, 2.46
            else:
                z, h = [(50.81, 1.92), (53.52, 2.85), (57.36, 2.86)][floor-13]
            grouped = arcade or floor < 3 or floor >= 13
            for offset in ([0] if grouped else [-step*.24, step*.24]):
                s = x+offset
                w = span if grouped else step*.277
                pane = room_window("536675", *wall.pt(s, z))
                if not long and not broadway and j == 0 and offset < 0 and floor == 3:
                    pane = FRAME
                if m.detail:
                    wall.panel(s, z-.07, w+.18, h+.23, FRAME, .04)
                    wall.panel(s, z, w, h, pane, .08)
                    wall.panel(s, z+h*.48, w, .105, FRAME, .12)
                    wall.panel(s, z-.12, w+.26, .105, "b79d7f", .14)
                    if grouped:
                        divisions = 4 if floor >= 13 or arcade else 3
                        for k in range(1, divisions):
                            wall.panel(s+w*(k/divisions-.5), z, .16, h, FRAME, .15)
                else:
                    wall.panel(s, z, w, h, pane, .065)
                    if grouped:
                        wall.panel(s, z, .19, h, FRAME, .12)
            if floor in (13, 14):
                wall.box(x, z+h+.14, span+.12, .21, .38, BRASS, .05)
                if m.detail:
                    for k in range(-6, 7):
                        wall.panel(x+k*span/14, z+h+.19, .19, .28, CREAM, .19)
        if m.detail:
            for k in range(-4, 5):
                s = x+k*step/9
                wall.box(s, 60.93, .27, .34, .3, CREAM, .42)
                wall.panel(s, 50, .29, .24, BRASS, .17)
            m.quad(wall.pt(x, 60.02, .32), wall.pt(x+.49, 60.62, .32),
                   wall.pt(x, 61.09, .32), wall.pt(x-.49, 60.62, .32), CREAM)


def roof(m):
    deck = "dcd6c6"
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 62.48, w.length, .27, .92, STONE, -.14)
    # Registered CityGML service volumes. Keep the rear notch free.
    for ring, height in [
        ([(-22.3, 7.55), (-15.25, 7.55), (-15.25, 4.91), (-6.65, 4.91),
          (-6.65, 5.38), (-2.54, 5.38), (-2.54, 9.88), (-22.3, 9.88)], 67.5),
        ([(14.94, 5.66), (15.51, 4.46), (18.97, 5.94), (19.43, 4.84),
          (23.53, 6.57), (22.6, 8.76), (15.25, 5.68)], 65.9)]:
        m.prism(ring, 62.48, height, brick("ac917b"), "b6a998")
    for x, y, w, d, top in [(3.06, -5.57, 14.06, 4.68, 67.4),
                             (2.1, 1.73, 10.55, 7.4, 69.7)]:
        m.box(x, y, 62.48, w, d, top-62.68, STONE, top=False)
        m.box(x, y, top-.2, w+.18, d+.18, .2, CREAM)
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*1.42, y-d/2, top-1.72, 1.16, .1, 1, FRAME)
    for x, y in [(-16, .7), (15.4, .29)]:
        m.box(x, y, 62.48, 3.15, 2.82, .51, CREAM)
        m.box(x, y, 62.99, 2.7, 2.38, .11, glass("72848a"))
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*.68, y, 63.1, .08, 2.42, .09, STONE)
            m.box(x, y, 63.1, 2.72, .08, .1, STONE)
    m.box(-9.7, .42, 62.48, 3.53, 2.45, .37, deck)


def build(m):
    m.prism(PLAN, 0, 13.8, STONE, False)
    m.prism(PLAN, 13.8, 50.4, BUFF, False)
    m.prism(PLAN, 50.4, 62.48, STONE, "ded8cb")
    frontage(m, m.wall(PLAN[0], PLAN[1]), 9)
    frontage(m, m.wall(PLAN[1], PLAN[2]), 3, True)
    frontage(m, m.wall(PLAN[-1], PLAN[0]), 3)
    for p in PLAN[:2]:
        m.column(*p, 13.8, .32, 36.55, BUFF)
        m.column(*p, 50.35, .44, 11.23, STONE)
    for i, bays, start in [(2, 3, 2), (3, 6, 2), (6, 2, 5)]:
        w = m.wall(PLAN[i], PLAN[i+1])
        w.panel(w.length/2, 13.85, w.length, 48.57, brick("a4826c"), .035)
        for floor in range(start, 13):
            z = 14.56+floor*3.54
            for j in range(bays):
                s = (j+.5)*w.length/bays if i != 6 else 16.8+j*3.5
                w.panel(s, z, 1.28, 2.17, room_window("485760", *w.pt(s, z)), .09)
    roof(m)
