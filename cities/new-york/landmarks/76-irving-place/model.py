"""76 Irving Place. Local x runs back from the street, y towards East 19th."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="76 Irving Place", group="building",
             at=[-73.98640735, 40.73678214], angle=-28.590594,
             view=[-10, 0, 13, 20.45, 61, 102], replace=[[0, 0, 1, 1]],
             # Narrow strips inside the survey line for tile rounding at party walls.
             buildingCut=[[-5.70, -3.761, 3.83, .07], [4.131, -3.76, .944, .07],
                          [3.41, 3.899, 1.33, .07], [8.095, 3.899, 1.12, .07]])

# Clockwise NYC ring, retaining the two small returns in the south court.
PLAN = [(-3.785, 3.934), (-3.785, 2.605), (.153, 2.605), (.153, 3.934),
        (4.076, 3.934), (4.076, 2.606), (6.389, 2.606), (7.536, 3.934),
        (11.573, 3.935), (11.574, 1.459), (14.069, 1.459), (14.069, -2.263),
        (11.574, -2.263), (11.574, -3.795), (3.659, -3.795), (3.659, -3.114),
        (-.72, -3.114), (-.72, -2.791), (-3.785, -2.791), (-3.785, -3.796),
        (-12.743, -3.796), (-12.744, 3.933)]
stone = ashlar("d5c5ac")
trim = "ecdbbc"
shadow = "877264"
iron = metal("576268")
rail = metal("94a09b")
frame = "352f31"


def portal(m, w):
    s = 5.81
    w.panel(3.86, 0, 7.72, 5.8, stone, .025)
    w.box(3.86, 0, 7.72, .15, 1.06, "aa9986")
    w.box(3.86, 4.49, 7.72, .23, .13, trim)
    w.box(3.86, 5.61, 7.72, .42, .2, stone)
    w.panel(1.91, 1.99, 1.64, 2.47, frame, .07)
    w.panel(1.91, 2.08, 1.47, 2.29, glass("475659"), .10)
    w.panel(1.91, 2, .08, 2.45, frame, .14)
    w.panel(1.91, 3.19, 1.58, .08, frame, .14)
    w.panel(s, .96, 1.73, 3.48, frame, .08)
    w.panel(s, 1.28, .85, 2.24, warm("936748"), .12)
    w.panel(s, 3.75, 1.51, .52, warm("e4b579"), .12)
    for j in range(6):
        w.box(s, j*.17, 1.92, 1.92-j*.28, .17, stone, (1.92-j*.28)/2)
    for side in (-1, 1):
        x = s + side*1.1
        w.box(x, 0, .42, 1.84, .66, stone, .92)
        w.box(x, .66, .45, .55, 3.93, stone, .22)
        w.box(x, 4.42, .56, .65, .23, trim, .24)
        w.panel(s+side*.65, 1.3, .22, 2.25, glass("846451"), .13)
        if m.detail:
            m.beam(w.pt(x, .71, 1.84), w.pt(x, 1.88, .49), .068, iron)
            w.box(x, 2.26, .17, .19, 2.16, trim, .53)
            w.box(x, .72, .48, .65, 1, "b6a590", .7)
    # Abstract stepped stonework in place of the carved figures.
    for x in (1.91, s):
        w.arch(x, 4.61, 1.77, .97, "b49d83", .13)
        w.arch(x, 4.63, 1.48, .84, stone, .17)
        w.box(x, 4.62, .33, .4, .67, trim, .21)
        w.box(x, 4.48, 1.92, .52, .12, stone, .18)
    if m.detail:
        w.panel(3.6, 1.4, .66, .4, iron, .09)
        for i in range(5):
            w.panel(3.34+i*.13, 1.4, .035, .4, rail, .13)


def gallery(m, w, z, level):
    for x, out in ((1.95, 1.38), (5.78, 1.04)):
        w.box(x, z, 3.83, out, .11, iron, out/2)
        w.box(x, z+.1, 3.84, .09, .1, rail, out)
        w.box(x, z+.99, 3.84, .07, .07, iron, out)
        for j in range(17 if m.detail else 5):
            w.box(x-1.88+j*3.76/(16 if m.detail else 4), z+.18,
                  .045, .05, .82, rail, out)
        if m.detail:
            for dz in (.31, .85):
                w.box(x, z+dz, 3.81, .05, .04, rail, out)
            for dx in (-1.83, 1.83):
                w.box(x+dx, z+.99, .06, out, .06, iron, out/2)
                m.beam(w.pt(x+dx, z-.69), w.pt(x+dx, z, out), .045, iron, 4)
    if level:
        for d in (.68, 1.28):
            m.beam(w.pt(.66, z-3.54, d), w.pt(2.98, z, d), .088, iron, 4)
            if m.detail:
                m.beam(w.pt(.66, z-2.8, d), w.pt(2.98, z+.74, d), .035, rail, 4)
        if m.detail:
            for i in range(13):
                w.box(.72+i*.178, z-3.39+i*.272, .21, .66, .055, iron, .98)


def street(m):
    w = m.wall(PLAN[21], PLAN[20])
    portal(m, w)
    for i in range(5):
        z = 5.84+3.54*i
        for x in (1.94, 5.79):
            width = 1.86 if i < 4 else 1.46
            w.panel(x, z+.13, width+.22, 2.59, frame, .06)
            w.panel(x, z+.24, width, 2.37, room_window("526471", *w.pt(x, z+.24)), .1)
            w.panel(x, z+1.37, width, .085, frame, .14)
            if i == 4:
                w.panel(x, z+.22, .085, 2.4, frame, .14)
                w.box(x, z+2.72, 1.88, .32, .14, stone, .08)
            else:
                for side in (-1, 1):
                    u = x+side*1.14
                    m.column(*w.xy(u, .23), z+.12, .136, 2.57, stone, 8 if m.detail else 4)
                    if m.detail:
                        for dz in (.2, 2.54):
                            w.box(u, z+dz, .35, .42, .16, trim, .22)
                for j in range(5):
                    dx = (j-2)*.52
                    w.box(x+dx, z+2.67, .52, .5, .37-.094*abs(j-2), stone, .16)
        gallery(m, w, z, i)
    w.box(3.86, 23.71, 7.72, .32, .14, shadow)
    w.box(3.86, 23.85, 7.72, .46, .2, stone)
    if m.detail:
        for s in (.14, .61):
            w.box(s, 2.74, .053, .06, 4.21, rail, 1.45)
        for i in range(12):
            w.box(.375, 2.78+i*.343, .5, .065, .05, iron, 1.45)


def build(m):
    m.prism(PLAN[::-1], 0, 24.49, brick("ad907c"), "d6cfc2")
    front = m.wall(PLAN[21], PLAN[20])
    front.panel(3.865, 5.8, 7.728, 18.69, brick("b7a498"), .026)
    street(m)
    for i, a in enumerate(PLAN):
        w = m.wall(PLAN[(i+1) % len(PLAN)], a)
        w.box(w.length/2, 24.49, w.length, .18, .31, "97877b", -.09, "ede0cf")
        # Court lights and the stepped back elevation. Party walls stay blind.
        bays = {1: 2, 5: 1, 6: 1, 8: 1, 9: 1, 10: 2, 11: 1, 12: 1,
                13: 3, 15: 2, 17: 1}.get(i, 0)
        for j in range(bays):
            s = (j+.5)*w.length/bays
            for k in range(6):
                if i == 13 and (k < 4 or s < 1.4):
                    continue
                z = 1.75 if not k else 6.45+(k-1)*3.54
                w.panel(s, z-.09, 1.13, 2.15, frame, .04)
                w.panel(s, z, .95, 1.96, room_window("485965", *w.pt(s, z)), .075)
                if m.detail:
                    w.panel(s, z+.92, .98, .08, frame, .11)
                    w.box(s, z-.19, 1.25, .19, .12, stone, .06)
    # Bulkhead on the south notch, tucked into the corrected footprint.
    m.box(1.02, -1.66, 24.49, 3.48, 2.88, 2.83, brick("846657"))
    m.box(1.02, -1.66, 27.32, 3.62, 2.9, .18, iron)
    m.box(1.58, -.19, 24.49, .95, .09, 2.13, iron)
    for x, y in [(-9.47, -3.31), (-4.5, -2.84), (8.49, -3.28)]:
        m.box(x, y, 24.49, 1.55, .76, .82, brick("966e59"))
        m.box(x, y, 25.31, 1.62, .83, .13, stone)
        for dx in (-.39, .39):
            m.column(x+dx, y, 25.44, .17, .29, iron, 8)
    for x, y in [(-1, .48), (5.3, -.44)]:
        m.box(x, y, 24.49, 1.07, .89, .43, metal("aaa59b"))
        m.column(x, y, 24.92, .33, .09, iron, 8)
