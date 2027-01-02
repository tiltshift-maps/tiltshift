"""Greek Revival rowhouse on the south side of East 17th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="120 East 17th Street", group="building",
             at=[-73.98783285, 40.73588597], angle=-29.06,
             replace=[[0, 0, 2, 2]], frame=320,
             view=[0, 8.95, 5.8, 21.45, 43, -147])

IRON = metal("292931")
SASH = "343039"
STONE = "956957"
EDGE = "b68972"
BRICK = brick("af5944")
FRONT = 9.28


def sash(m, wall, s, z, h, width=.95, shade="638092", street=False):
    assert width > .24 and h > .32
    pane = room_window(shade, *wall.pt(s, z))
    wall.box(s, z, width, .10, h, SASH, .025)
    wall.panel(s, z+.08, width-.16, h-.16, pane, .098)
    if street or m.detail:
        wall.box(s, z+h*.5-.033, width-.09, .065, .066, IRON, .10)
    wall.box(s, z+h, width+.16, .18, .145, STONE, .065)
    if m.detail:
        wall.box(s, z+h+.145, width+.24, .235, .052, EDGE, .09)
        for side in (-1, 1):
            wall.box(s+side*(width/2-.04), z, .045, .082, h, IRON, .068)
    if street and z < 3:
        wall.box(s, 1.72, width, .13, z-1.72, SASH, .045)
        wall.box(s, 1.75, width+.02, .34, .24, IRON, .19)
        if m.detail:
            wall.box(s, 1.99, width+.06, .38, .055, SASH, .20)
            wall.box(s, z-.06, width+.02, .17, .06, IRON, .075)
    else:
        wall.box(s, z-.11, width+.15, .225, .11, STONE, .085)


def portal(m, w):
    # Distinct projecting architrave, plain pilasters and glazed transom.
    s = 1.08
    w.box(s, 1.72, 1.29, .19, 2.87, IRON, .07)
    w.panel(s, 4.01, 1.08, .39, glass("806952"), .19)
    w.box(s, 1.72, .96, .13, 2.21, "49332d", .15)
    w.panel(s, 2.82, .58, .88, glass("54606a"), .234)
    w.panel(s, 1.73, .9, .19, metal("bf9453"), .24)
    for side in (-1, 1):
        p = s+side*.775
        w.box(p, 1.72, .29, .31, 2.70, STONE, .145)
        w.box(p, 4.42, .36, .38, .17, EDGE, .175)
        if m.detail:
            w.box(p, 4.35, .33, .35, .07, "77534a", .16)
            w.box(p, 1.72, .33, .37, .19, "805548", .17)
            w.box(s+side*.19, 1.99, .32, .07, .42, IRON, .22)
            w.panel(s+side*.19, 2.04, .235, .32, "52392f", .27)
    if m.detail:
        w.box(s, 2.5, .68, .065, .19, IRON, .22)
        w.box(s, 2.72, .29, .07, .055, metal("d3ae6e"), .235)
        w.box(s+.407, 2.63, .056, .13, .18, metal("bf9453"), .24)
        w.box(s, 3.93, 1.26, .125, .08, SASH, .18)
    w.box(s, 4.59, 1.85, .36, .54, STONE, .16)
    w.box(s, 5.13, 2.07, .53, .12, "785347", .24)
    w.box(s, 5.25, 1.89, .4, .12, EDGE, .19)
    if m.detail:
        w.box(s, 4.76, 1.89, .08, .062, EDGE, .35)
        w.box(s, 5.04, 1.95, .16, .09, "ab7965", .33)


def stoop(m):
    x = 3.069-1.08
    m.box(x, FRONT+.35, 0, 1.94, .70, 1.72, STONE)
    for i in range(7):
        y = FRONT+.70+.245*(i+.5)
        h = 1.505-.215*i
        m.box(x, y, 0, 1.94, .245, h, "916150")
        if m.detail:
            m.box(x, y+.12, h-.048, 1.96, .085, .055, EDGE)
    end = FRONT+2.415
    for a in (x-.934, x+.934):
        m.beam((a, FRONT+.23, 2.49), (a, FRONT+.70, 2.49), .036, IRON)
        m.beam((a, FRONT+.70, 2.49), (a, end, .985), .036, IRON)
        count = 13 if m.detail else 4
        for j in range(count+1):
            t = j/count
            m.box(a, FRONT+.70+1.715*t, 1.48-1.48*t, .038, .038, 1.01-.02*t, IRON)
    # Gate across bottom step and adjacent areaway fence.
    for left, right, y, n in [(-3.04, x-.934, end, 25), (x-.934, x+.934, end+.04, 11)]:
        for z in (.18, .935):
            m.box((left+right)/2, y, z, right-left, .054, .05, IRON)
        count = n if m.detail else 5
        for j in range(count+1):
            m.box(left+(right-left)*j/count, y, 0, .038, .038, 1.07, IRON)


def roof(m):
    for side in (-1, 1):
        m.box(side*2.979, 0, 11.44, .18, 18.55, .24, BRICK, top="b4a99c")
    m.box(0, -9.18, 11.44, 5.778, .18, .21, BRICK)
    for z, reach, h, color in [(10.94, .12, .33, SASH), (11.27, .26, .14, IRON),
                               (11.41, .43, .13, "49424a"), (11.54, .47, .07, IRON)]:
        m.box(0, FRONT+reach/2-.02, z, 6.13, reach+.04, h, color)
    if m.detail:
        for z, y in [(11.20, .13), (11.44, .44), (11.61, .47)]:
            m.box(0, FRONT+y-.035, z, 6.12, .11, .038, "665962")
    for x, y in [(2.56, 6.83), (-2.56, 7.4)]:
        m.box(x, y, 11.44, .68, .94, .82, brick("884b3c"))
        m.box(x, y, 12.26, .76, 1.02, .11, "a87966")
        if m.detail:
            for d in (-.21, .21):
                m.box(x, y+d, 12.355, .35, .28, .015, IRON)
    m.box(-1.86, -2.3, 11.44, 1.85, 3.02, .52, "898079", top="bbb8ae")
    m.box(.6, 1.48, 11.44, .98, 1.56, .22, IRON, top=glass("70818b"))
    if m.detail:
        for j in range(5):
            m.box(.6, .72+.38*j, 11.66, 1.01, .043, .045, "bbb8ae")
        for y in (-6.7, -5.6):
            m.column(1.9, y, 11.44, .14, .38, IRON, 8)
            m.column(1.9, y, 11.82, .21, .075, "b9b1a6", 8)


def build(m):
    # Rear low wall abuts the L-shaped return of 35 Irving.
    ring = [(-3.069, -9.275), (3.069, -9.275), (3.069, FRONT), (-3.069, FRONT)]
    m.prism(ring, 0, 1.72, "86594c", cap=False)
    m.prism(ring, 1.72, 11.44, BRICK, cap="938e89")
    back, east, front, west = m.walls(ring)
    for i, s in enumerate((1.08, 3.07, 5.05)):
        if i:
            sash(m, front, s, 2.45, 1.98, street=True)
            front.box(s, .17, .94, .12, 1.15, IRON, .04)
            front.panel(s, .24, .8, 1, glass("45535b"), .12)
            if m.detail:
                for j in range(-3, 4):
                    front.box(s+j*.114, .18, .026, .065, 1.13, IRON, .14)
                front.box(s, .84, .92, .065, .038, IRON, .16)
        sash(m, front, s, 5.83, 1.89, shade=("566878", "75838a", "526578")[i], street=True)
        sash(m, front, s, 8.87, 1.71, shade="839ba7", street=True)
    for z in (2.52, 5.83, 8.87):
        for s in (1.13, 3.27, 5.28):
            if z > 5 or s < 2:
                sash(m, back, s, z, 1.57, .86)
        for s in (7.8, 11.55):
            sash(m, east, s, z, 1.55, .79)
    if m.detail:
        m.column(-2.91, FRONT+.063, 0, .068, 11.22, IRON, 8)
        for z in (1.48, 4.9, 8.23, 10.76):
            m.column(-2.91, FRONT+.063, z, .085, .085, "68555a", 8)
    portal(m, front)
    stoop(m)
    roof(m)
