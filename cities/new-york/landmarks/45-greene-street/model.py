"""Three bays of painted iron on Greene. Local positive Y runs into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="45 Greene Street", at=[-74.0020854, 40.72218012],
             group="building", angle=56.89, replace=[[0, 0, 2, 2]],
             view=[.15, -13, 14.8, 20.37, 45, -68])

L, R, F = -3.55, 3.847, -16.639
C = .15
ivory, light, shade = "eee7d8", "fff9ec", "c2b9aa"
coal = metal("35353a")


def build(m):
    box = m.box
    # Last edge follows the two adjoining segments in command 163.
    ring = [(L, F+.21), (R, F+.21), (R, 9.507), (2.402, 9.507),
            (2.403, 17.347), (1.702, 17.365), (-3.548, 17.357)]
    m.prism(ring, 0, 29, brick("a47560"), cap="967666")
    m.prism([(-3.548, 10.44), (2.402, 10.44), *ring[4:]],
            29, 29.5, brick("986c58"), cap="dad5c7")
    pent = [(1.13, -7.65), (R, -7.65), (R, 9.507), (2.402, 9.507),
            (2.402, 10.44), (-3.548, 10.44), (L, 1.93), (1.13, 1.93)]
    m.prism(pent, 29, 32.7, "87776e", cap="c4bdb1")

    # Terrace wrapping the narrow arm of the penthouse.
    box(C, -12.13, 29, 6.95, 8.84, .09, "886756")
    box(-1.19, -2.9, 29, 4.31, 9.6, .09, "886756")
    for x in (L+.09, R-.09):
        end = 1.93 if x < 0 else -7.65
        box(x, (end+16.47)/2-16.47, 29, .18, end+16.47, .91, "78665d")
    box(C, F+.19, 29, 7.02, .2, .91, "79675e")
    box(-1.6, -5.1, 29.09, 2.36, 6.21, .36, "c1ad96")
    box(-1.6, -5.1, 29.45, 2.04, 5.87, .035, glass("446d74"))
    for i in range(5):
        y = -6.65+i*1.89
        box(1.1, y, 29.23, .09, 1.72, 2.9, room_window("516370", 1.1, y, 29.23))
        if m.detail:
            box(1.03, y, 29.22, .06, .07, 2.93, coal)
    for x in (-2.63, -1.19, .25):
        box(x, 1.9, 29.24, 1.27, .1, 2.88, room_window("52606a", x, 1.9, 29.24))
    for x, y in ((2.46, -.52), (2.46, 2), (-1.4, 6.95)):
        box(x, y, 32.7, 1.67, 2.24, .23, "655e58")
        box(x, y, 32.93, 1.47, 2.04, .08, glass("8598a0"))
        for dy in (-.5, 0, .5):
            box(x, y+dy, 33.01, 1.5, .06, .05, coal)
    for x in (-2.3, -1.02, .26):
        box(x, 11.65, 29.5, 1, 1.4, .67, "817d74")
        m.column(x, 11.65, 30.17, .38, .09, coal, 10)
    if m.detail:
        for i in range(18):
            box(C, -16.02+i*.46, 29.09, 6.8, .026, .022, "665144")

    def front(x, z, w, h, depth, paint, out=0):
        assert min(w, h, depth) > 0
        box(x, F-out+depth/2, z, w, depth, h, paint)

    front(C, 0, 7.396, 29, .25, ivory)
    for step in range(3):
        front(C, .2*step, 7.26-.46*step, .2, 1.46-.34*step, coal, 1.46-.34*step)
    for sign in (-1, 1):
        x = C+sign*3
        for y, z in ((.23, .6), (.76, .6), (1.25, .2)):
            m.column(x, F-y, z, .041, .86, coal, 6)
        for h in (.46, .86):
            p = (x, F-.76, .6+h)
            m.beam((x, F-.23, .6+h), p, .047, coal)
            m.beam(p, (x, F-1.25, .2+h), .047, coal)

    # Double doors on each side of one undivided display.
    for i in (-1, 0, 1):
        x = C+2*i
        pane = room_window("66584a", x, F, .6)
        front(x, 3.23, 1.48, .97, .05, pane, .04)
        for dx in ((-.39, .39) if i else (0,)):
            w = .61 if i else 1.46
            front(x+dx, 1.17, w, 1.81, .05, pane, .04)
            front(x+dx, .73, w, .32, .08, shade, .06)
            if m.detail:
                front(x+dx, .76, w-.09, .26, .06, ivory, .1)
        front(x, 3.07, 1.7, .1, .16, light, .11)
        if i and m.detail:
            front(x+.09, 1.41, .043, .29, .12, coal, .105)

    def belt(z, height, reach, color):
        front(C, z, 7.38, height, reach+.02, color, reach)

    belt(4.49, .78, .25, ivory)
    belt(4.5, .1, .33, light)
    belt(5.14, .16, .45, light)
    # Progressively shorter loft openings. Ringed shafts terminate in flaring caps.
    levels = [(6, 10.4), (11.27, 15.35), (16.23, 19.98),
              (20.86, 24.15), (25.02, 27.45)]
    for j, (base, top) in enumerate([(.6, 4.49)]+levels):
        h = top-base
        for sign in (-1, 1):
            x = C+sign*3.35
            front(x, base-.58, .68, h+.58, .28, ivory, .26)
            front(x, base, .69, .16, .35, light, .32)
            front(x, top-.28, .69, .24, .36, light, .34)
            if m.detail:
                for dx in (-.21, -.07, .07, .21):
                    front(x+dx, base+h*.48, .054, .4*h, .06, shade, .3)
                for dz in (.22, .44):
                    front(x, base+h*dz, .68, .09, .34, light, .31)
            x = C+sign
            front(x, base-.56, .38, .62, .23, ivory, .21)
            m.column(x, F-.16, base, .138, h-.22, ivory, 12 if m.detail else 6)
            m.column(x, F-.16, top-.22, .14, .22, light, 8, upper=.225)
            if m.detail:
                for dz in (.09, h*.28, h*.33, h-.37):
                    m.column(x, F-.16, base+dz, .166, .065, light, 10)
                for dx in (-.116, .116):
                    m.ellipsoid(x+dx, F-.31, top-.13, .088, .08, .083, light, 8, 4)
        if not j:
            continue
        belt(base-.11, .11, .3, light)
        belt(top, .17, .32, shade)
        belt(top+.17, .17, .45, light)
        for i in (-1, 0, 1):
            x = C+2*i
            pane = room_window(("485965", "64717a", "525f69")[(j+i)%3], x, F, base)
            front(x, base+.04, 1.52, h-.14, .066, pane, .05)
            front(x, base+h*.48, 1.56, .085, .106, ivory, .095)
            if m.detail:
                front(x, base+.03, .045, h-.13, .081, ivory, .07)
                for dx in (-.79, .79):
                    front(x+dx, base, .088, h, .19, light, .15)
                front(x, base-.49, 1.56, .29, .045, shade, .038)
                front(x, base-.45, 1.46, .21, .065, ivory, .058)
                for dx in (-.46, .46):
                    front(x+dx, base-.39, .09, .09, .1, light, .09)
        if m.detail:
            belt(top+.36, .061, .25, shade)
    belt(27.84, .7, .27, ivory)
    for i in range(11):
        front(C+(i-5)*.63, 28.02, .26, .53, .62, light, .6)
    belt(28.55, .26, .76, ivory)
    belt(28.81, .19, .85, light)
    for x in (C-3.35, C+3.35):
        front(x, 27.88, .67, 1.33, .77, ivory, .74)
        front(x, 29.21, .69, .11, .86, light, .84)
