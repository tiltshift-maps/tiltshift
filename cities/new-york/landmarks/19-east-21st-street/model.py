"""19 East 21st Street, looking up the block from the hardware shop."""
from art import brick, glass, metal, room_window

PLACE = dict(name="19 East 21st Street", at=[-73.98895696, 40.73981765],
             angle=-29.45, group="building", frame=320, view=[.56, -11, 12.7, 21.05, 39, 25],
             detail=52, replace=[[0, 0, 2, 2]])

# Preserve the two transverse footprint lines and register the sides to
# the walls of 17 and 21. Coordinates run along and into the block.
plan = [(-3.823, -11.352), (4.993, -11.365), (4.992, -10.421),
        (4.977, -1.242), (4.968, 3.207), (4.95, 11.351),
        (-3.881, 11.364), (-3.859, 1.951), (-3.825, -6.5)]
stone, cream, shadow = "d5bfa4", "f1dfc4", "997e68"
iron, sash = metal("363638"), metal("534c46")
buff, common = brick("cead92"), brick("aa856d")


def build(m):
    m.prism(plan, 0, 20.48, common, "d9d3c5")
    front = m.wall(*plan[:2])
    rear = m.wall(*plan[5:7])
    panel, box = front.panel, front.box
    panel(4.41, 4.37, 8.8, 16.11, buff, .025)
    # Shop and apartment portal have separate heads below a shared belt.
    panel(4.41, 0, 8.8, 4.37, stone)
    panel(3.06, .07, 5.36, 3.6, iron, .08)
    for i, (x, w) in enumerate(((1.18, 1.25), (2.82, 1.75), (4.69, 1.75))):
        panel(x, .3 if i else .14, w, 2.62 if i else 2.78,
              room_window("466270", *front.pt(x, .3)), .12)
        panel(x, 3, w, .47, glass("34434a"), .12)
        if m.detail:
            box(x, .22, w, .13, .11, sash, .13)
            if i:
                panel(x, .5, w, .28, "874838", .15)
                panel(x, 1.36, w, .06, sash, .15)
    box(3.05, 3.52, 5.56, .34, .66, metal("726452"), .2)
    box(3.05, 3.39, 5.6, .72, .14, iron, .38)
    entry = 7.26
    panel(entry, 0, 1.91, 3.68, shadow, .09)
    panel(entry, 0, 1.72, 2.83, iron, .12)
    for x in (6.86, 7.66):
        panel(x, .22, .71, 2.48, glass("374852"), .17)
    for x in (.22, 5.93, 8.55):
        box(x, 0, .43, .28, 4.24, stone, .14)
        box(x, 0, .47, .32, .55, "82786d", .18)
    if m.detail:
        for sign in (-1, 1):
            x = entry + sign*1.03
            box(x, .12, .19, .25, 3.52, cream, .21)
            box(x, 3.53, .34, .38, .18, stone, .22)
            box(entry+sign*.12, .96, .048, .06, .54, metal("ba9160"), .23)
            m.beam(front.pt(entry+sign*.18, 3.73, .31),
                   front.pt(entry+sign*.81, 3.93, .31), .08, cream, 6)
        box(entry, 3.98, 2.42, .45, .14, stone, .23)
        m.beam(front.pt(entry, 3.83, .22), front.pt(entry, 3.83, .52),
               .3, cream, 8, .22)
        box(entry, 2.99, .16, .24, .28, "ffe5b4", .25)
    for z, h, d, color in ((4.16,.15,.42,shadow), (4.31,.19,.62,cream),
                            (4.5,.21,.31,stone), (14.01,.15,.24,stone)):
        box(4.41, z, 8.78, d, h, color, .12)
    for x in (.36, 8.46):
        box(x, 4.71, .69, .24, 15.77, brick("c3a890"), .13)
        for z, w, h in ((4.71,.71,.34), (13.56,.72,.16), (13.88,.72,.26)):
            box(x, z, w, .36, h, stone, .18)
        if m.detail:
            for i in range(4):
                box(x-.27+i*.18, 13.72, .11, .38, .16, cream, .2)

    for floor in range(5):
        z = 5.23 + floor*3.13
        for wall in (front, rear):
            street = wall is front
            for i, x in enumerate((1.51, 3.48, 5.34, 7.31)):
                w = 1.23 if street else 1.06
                color = ("59707c", "405562", "677984")[(floor+2*i)%3]
                pane = room_window(color, *wall.pt(x, z))
                wall.panel(x, z, w+.16, 2.26, sash, .065)
                wall.panel(x, z+.09, w, 2.08, pane, .105)
                wall.box(x, z-.09, w+.25, .23, .12, shadow, .105)
                if m.detail:
                    wall.panel(x, z+1.12, w, .075, iron, .14)
                    if street:
                        for dx in (-w/6, w/6):
                            wall.panel(x+dx, z+.09, .036, 2.08, iron, .14)
                        wall.box(x, z+2.26, w+.18, .12, .105, stone, .09)
                        if i in (0, 3):
                            wall.box(x, z+.12, .67, .38, .41, "b7ae9e", .22)
                            wall.panel(x, z+.17, .55, .29, "565555", .43)
                            for k in range(3):
                                wall.panel(x, z+.21+k*.09, .53, .028, stone, .46)
        landing(m, front, z-.35, floor)

    # Light court above the eastern neighbor's setback.
    court = m.wall(plan[3], plan[5])
    for j in range(5):
        for x in (5.1, 7.72, 10.46):
            z = 5.47+3.13*j
            court.panel(x, z, 1.1, 1.92, sash)
            court.panel(x, z+.09, .93, 1.74,
                        room_window("576674", *court.pt(x, z)), .08)
            if m.detail:
                court.panel(x, z+.97, .93, .07, iron, .12)

    for a, b in zip(plan, plan[1:]+plan[:1]):
        wall = m.wall(a, b)
        h = .68 if a == plan[0] else .41
        wall.box(wall.length/2, 20.48, wall.length, .18, h, buff, -.09)
        wall.box(wall.length/2, 20.48+h, wall.length, .21, .08, stone, -.09)
    box(4.4, 21.8, 8.56, .075, .075, iron, -.16)
    for i in range(17):
        box(.16+i*.53, 21.24, .052, .06, .56, iron, -.16)

    # Two contiguous, unequal roof houses. Register along depth to the
    # modern footprint and keep the surveyed rises above the roof deck.
    for left, right, y, depth, top in ((.43,4.77,-3.06,2.56,24.18),
                                       (2.19,4.76,-.50,4.43,22.98)):
        x = (left+right)/2
        m.box(x, y+depth/2, 20.48, right-left, depth, top-20.58, common,
              top=False, bottom=False)
        m.box(x, y+depth/2, top-.1, right-left+.12, depth+.09, .1, "eee7d8")
    m.box(.4, -1.68, 20.48, .1, 1, 2.26, sash)
    m.box(1.64, -3.09, 22.26, 1.24, .09, .88, iron)
    if m.detail:
        for i in range(6):
            m.box(1.64, -3.16, 22.32+i*.14, 1.15, .08, .045, metal("afa99e"))
        for x, y in ((-2.63,-6.8), (-2.61,2), (3.75,7)):
            m.column(x, y, 20.48, .16, .58, iron, 8)
            m.column(x, y, 21.06, .23, .09, "b6b4aa", 8)


def landing(m, wall, z, floor):
    box = wall.box
    box(4.41, z, 3.78, 1.05, .125, iron, .58)
    box(4.41, z+1.07, 3.78, .076, .076, iron, 1.07)
    for x in (2.56, 6.26):
        box(x, z+.125, .075, .075, .95, iron, 1.07)
        box(x, z+1.07, .075, .99, .076, iron, .54)
        if m.detail:
            m.beam(wall.pt(x, z-.61, .08), wall.pt(x, z, 1), .044, iron, 4)
    if m.detail:
        for i in range(1, 20):
            box(2.56+i*.185, z+.125, .032, .042, .95, iron, 1.07)
        box(4.41, z+.32, 3.78, .05, .05, iron, 1.07)
    if floor == 4:
        return
    start, end = (3.04, 5.78) if floor%2 else (5.78, 3.04)
    for d in (.32, .86):
        m.beam(wall.pt(start, z+.12, d), wall.pt(end, z+3.13, d), .07, iron, 4)
    if m.detail:
        for i in range(1, 12):
            box(start+(end-start)*i/12, z+.1+i*.251, .26, .56, .053, iron, .59)
