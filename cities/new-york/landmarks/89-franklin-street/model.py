"""89 Franklin Street. Local north is the outward normal to the shop."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="89 Franklin Street", at=[-74.00497962, 40.71788521],
             group="building", angle=-30.8568, view=[0, 13.7, 13.5, 20.85, 38, -155],
             anchor=[0, 10, 22.5], replace=[[0, 0, 2, 6]],
             buildingCut=[[(-3.67, -13.77), (-3.08, -13.77),
                           (-3.08, 13.84), (-3.67, 13.84)]])

WEST, EAST, FRONT, BACK = -3.672, 3.713, 14.565, -9.94
STONE, LIGHT, SHADE = 'aa9988', 'cebfac', '796c62'
IRON = metal('484245')
SASH = metal('d5cfc1')


def arcade(m, wall, x, z, height, level, bay):
    # Nested archivolts with a deep inner return and a faceted projecting key.
    r = .765
    spring = z + height - r
    pane = room_window(('52616b', '495964', '60717b')[(level + bay) % 3],
                       *wall.pt(x, z))
    n = 12 if m.detail else 8
    wall.arch(x, z-.04, 1.76, height+.15, '453e3a', .045, n)
    wall.arch(x, z, 2*r, height, pane, .075, n)
    for radius, width, depth, tone in [
            (.81, .15, .19, STONE), (.96, .065, .235, LIGHT),
            (.765, .045, .112, SASH)]:
        if not m.detail and radius != .81:
            continue
        for side in (-1, 1):
            wall.box(x+side*(radius+width/2), z, width, depth-.03,
                     spring-z, tone, (depth+.03)/2)
        def point(i, rad, out):
            a = pi*i/n
            return wall.pt(x+rad*cos(a), spring+rad*sin(a), out)
        for i in range(n):
            a, b = point(i, radius, depth), point(i+1, radius, depth)
            c, d = point(i, radius+width, depth), point(i+1, radius+width, depth)
            m.quad(a, c, d, b, tone)
            m.quad(a, b, point(i+1, radius, .04), point(i, radius, .04), SHADE)
            m.quad(d, c, point(i, radius+width, .04), point(i+1, radius+width, .04), STONE)
    peak = z+height
    corners = [wall.pt(x+dx, peak+dz, .255) for dx, dz in
               [(-.105, .045), (.105, .045), (.16, .365), (-.16, .365)]]
    for i in range(4):
        m.tri(corners[i-1], corners[i], wall.pt(x, peak+.21, .39), LIGHT)
    frame = SASH if level < 2 else IRON
    wall.panel(x, z+(spring-z)*.49, 1.55, .085, frame, .112)
    if m.detail:
        wall.panel(x, spring-.04, 1.54, .075, frame, .115)
        wall.panel(x, spring, .038, r, frame, .12)
        wall.panel(x, z, .045, (spring-z)*.49, frame, .12)
        wall.box(x, z-.11, 1.95, .31, .11, LIGHT, .145)
    if (level, bay) in [(0, 1), (1, 2), (3, 1)]:
        wall.box(x, z+.03, .71, .5, .45, SASH, .31)
        wall.panel(x, z+.08, .61, .35, IRON, .57)
        if m.detail:
            for j in range(5):
                wall.panel(x, z+.11+j*.063, .6, .02, '898885', .585)


def frontage(m):
    w = m.wall((3.675, FRONT), (-3.675, FRONT))
    w.panel(3.675, 0, 7.35, 5.48, brick('724c42'), .022)
    # Separate loft door, display, and paired gallery doors.
    for i, (x, width, height) in enumerate([(1.02, 1.1, 3.35), (3.21, 2.54, 3.68),
                                            (5.88, 2.03, 3.68)]):
        w.panel(x, 0, width+.19, height+.12, IRON, .05)
        w.panel(x, .16, width, height-.16, glass('344751'), .08)
        w.box(x, height, width+.22, .23, .13, LIGHT, .13)
        w.panel(x, 2.55, width, .11, SASH, .115)
        if i == 1:
            w.box(x, 0, width+.1, .28, .38, SHADE, .15)
        else:
            if i == 2:
                w.panel(x, .12, .09, 2.43, SASH, .125)
            if m.detail:
                w.box(x+(.13 if i else .36), .95, .045, .08, .62, SASH, .16)
        if m.detail:
            for side in [-1, 1]:
                w.box(x+side*width/2, .05, .075, .15, height-.05, SASH, .105)
            w.panel(x, .05, width, .13, SASH, .12)
    w.box(3.675, 5.34, 7.35, .35, .17, LIGHT, .16)
    for level, (z, h) in enumerate([(5.69, 3.72), (10.58, 3.07),
                                    (14.81, 2.73), (18.69, 2.33)]):
        for bay in range(3):
            arcade(m, w, 1.315+2.36*bay, z, h, level, bay)
        if level < 3:
            for x in [.26, 2.495, 4.855, 7.09]:
                w.box(x, z-.13, .33, .19, h+.42, STONE, .18)
                w.box(x, z+h+.06, .46, .31, .17, LIGHT, .18)
                if m.detail:
                    w.box(x, z+h-.03, .385, .3, .065, SHADE, .16)
                    w.box(x, z-.1, .435, .31, .16, LIGHT, .18)
                    for dx in [-.105, .105]:
                        w.panel(x+dx, z+.1, .033, h-.18, SHADE, .29)
            for dz, thick, depth, tone in [(.29, .27, .185, LIGHT), (.56, .15, .37, SHADE),
                                           (.71, .13, .45, LIGHT), (.84, .12, .26, STONE)]:
                w.box(3.675, z+h+dz, 7.35, depth, thick, tone, depth/2)
    w.box(3.675, 21.48, 7.35, .17, .065, SHADE, .1)
    w.box(3.675, 22.04, 7.35, .39, .11, LIGHT, .08)


def build(m):
    yard = [(WEST, -13.773), (-1.385, -13.773), (-1.385, -15.637),
            (2.204, -15.637), (2.204, -12.968), (EAST, -12.968),
            (EAST, BACK), (WEST, BACK)]
    shell = [(WEST, BACK), (EAST, BACK), (EAST, FRONT), (WEST, FRONT)]
    m.prism(yard, 0, 9.5, brick('90675a'), cap='968f86')
    m.prism(shell, 0, 21.6, brick('927467'), cap='a7a39e')
    m.wall(shell[2], shell[3]).panel(.5*(EAST-WEST), 0, EAST-WEST, 21.6, STONE, .012)
    for x in [WEST+.092, EAST-.092]:
        m.box(x, (BACK+FRONT)/2, 21.6, .184, FRONT-BACK, .55, STONE, top=LIGHT)
    for y in (FRONT-.13, BACK+.13):
        m.box(.02, y, 21.6, 7.01, .26, .55, STONE, top=LIGHT)
    frontage(m)
    rear = m.wall(*shell[:2])
    for z in [10.62, 14.83, 18.71]:
        for x in [1.25, 3.67, 6.09]:
            rear.panel(x, z, 1.43, 2.21, IRON)
            rear.panel(x, z+.06, 1.28, 2.08, room_window('45515a', *rear.pt(x, z)), .065)
            if m.detail:
                rear.box(x, z-.115, 1.62, .27, .12, LIGHT, .09)
                rear.panel(x, z+1.05, 1.32, .09, SASH, .09)
    for a, b in [(yard[0], yard[1]), (yard[2], yard[3]), (yard[4], yard[5])]:
        wall = m.wall(a, b)
        for z in [1.2, 5.82]:
            wall.panel(wall.length/2, z, wall.length*.62, 2.15,
                       room_window('45545b', *wall.pt(wall.length/2, z)))
        wall.box(wall.length/2, 9.5, wall.length, .12, .23, LIGHT, -.06)
    # Paired long lights, raised curb, short vent cluster and central hatch.
    for x in [-1.74, .26]:
        m.box(x, 8.36, 21.6, 1.64, 4.4, .22, SHADE)
        m.box(x, 8.36, 21.82, 1.47, 4.22, .14, glass('606971'))
        if m.detail:
            for j in range(7):
                m.box(x, 6.27+.695*j, 21.96, 1.58, .055, .05, LIGHT)
            m.box(x, 8.36, 21.96, .055, 4.22, .05, LIGHT)
    for x, y, r, h in [(2.6, 11, .24, .87), (2.08, 10.3, .17, .56),
                       (-2.96, 1, .16, .52), (2.84, -5.1, .18, .46)]:
        m.column(x, y, 21.6, r, h, IRON, 8)
        m.column(x, y, 21.6+h, r+.065, .09, SASH, 8)
    m.box(-.34, -.23, 21.6, 1.04, .98, .29, SHADE, top=LIGHT)
    if m.detail:
        for j in range(12):
            m.box(.02, -8.9+1.9*j, 21.6, 6.98, .036, .018, 'bab6ae')
