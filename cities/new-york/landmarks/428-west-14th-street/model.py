from math import pi, sin, cos
from art import brick, metal, glass, room_window

PLACE = dict(name="875 Washington Street", group="building",
             at=[-74.00704784, 40.74118865], angle=-29.08,
             replace=[[0, 0, 2, 2]], view=[-4, 0, 11, 19.36, 52, -177], frame=405)

X, Y = 7.61, 31.27
# Follow the standing tile wall of 49 with 5 mm clearance up to its recess.
south_corner = (8.190, -Y)
house_corner = (8.167, -28.25)
east_return = [(8.150, -25.89), (8.175, -.988), (X, -.988)]
iron = metal("353339")
cream = "dfbca0"
brown = "80584b"
red = brick("ad5e48")
lead = metal("868586")


def frontage(m, wall, side):
    avenue = side == 'west'
    length = wall.length
    if avenue:
        # Ten three-window groups, with a wider pier between groups.
        bays = [length*(i+.5)/10+k*1.91 for i in range(10) for k in (-1, 0, 1)]
    elif side == 'south':
        bays = [1.25, 4.58, 7.05, 9.5, 11.72, 14.09]
    else:
        bays = [1.2, 3.55, 5.82, 8.22, 10.65, 13.94]

    for j, z in enumerate((5.12, 8.64, 12.16, 15.68)):
        wall.panel(length/2, z+1.9, length, .2, cream, .025)
        if j in (1, 2):
            wall.panel(length/2, z-.09, length, .16, cream, .025)
        for i, s in enumerate(bays):
            blind = side == 'south' and i == 4
            pane = room_window(("476072", "394957", "576978")[(i+2*j) % 3],
                               *wall.pt(s, z))
            wall.panel(s, z, 1.07, 2.08, "914c40" if blind else iron, .054)
            if not blind:
                wall.panel(s, z+.06, .93, 1.94, pane, .085)
                if m.detail:
                    wall.panel(s, z+1.03, 1, .075, iron, .112)
            lintel = brown if avenue else cream
            wall.panel(s, z+2.08, 1.32, .34, lintel, .07)
            if m.detail:
                wall.box(s, z-.105, 1.22, .24, .105, "ba9580", .09)
                if avenue:
                    wall.box(s, z+2.35, 1.46, .32, .105, "67483f", .12)
                    wall.panel(s, z+2.13, 1.15, .16, "ba9680", .1)
            if j in (1, 2):
                wall.panel(s, z-1, 1.08, .72, "803e32", .045)
                if m.detail:
                    for k in range(4):
                        wall.panel(s, z-.94+.18*k, 1.12, .09, "bd6a50", .078)

    if m.detail:
        n = 52 if avenue else 13
        for i in range(n):
            s = (i+.5)*length/n
            wall.panel(s, 18.56, length/n-.09, .54, "634941", .15)
            wall.panel(s, 18.61, length/n-.19, .42, "967566", .18)

    # Fluted iron piers and black transoms beneath the loading canopy.
    n = 26 if avenue else 6
    step = length/n
    for i in range(n):
        s = step*(i+.5)
        if (avenue and i == 0) or (side == 'south' and i == 2):
            wall.panel(s, .08, step-.18, 3.99, red, .055)
            continue
        door = i in ((4, 12, 21, 24) if avenue else (1, 4))
        pane = room_window("435664" if door else "64808b", *wall.pt(s, .2))
        wall.panel(s, .11, step-.17, 3.77, pane, .06)
        wall.panel(s, .11, .085, 3.77, iron, .09)
        wall.panel(s, 2.82, step-.17, .1, iron, .12)
        if m.detail:
            wall.box(s-step/2+.11, .05, .22, .29, 3.94, iron, .11)
            wall.box(s-step/2+.11, 3.78, .34, .38, .18, metal("504747"), .13)
            if door:
                for d in (-1, 1):
                    wall.box(s+d*.16, .9, .043, .12, 1, metal("d1ad78"), .15)
    for i in range(20 if avenue else 4):
        s = (i+.5)*length/(20 if avenue else 4)
        m.wire(wall.pt(s, 4.51, 2.85), wall.pt(s, 12, 0), .028, iron)
        if m.detail:
            wall.box(s, 4.07, .11, 2.97, .18, iron, 1.45)
            wall.box(s, 11.92, .18, .18, .18, iron, .06)


def roof(m):
    # CityGML roof structures translated back to the block lines.
    m.box(-1.02, -5.2, 19.2, 10.06, 5.56, 4.7, metal("897d76"))
    m.box(-1.02, -5.2, 23.9, 10.19, 5.69, .11, "bcb6ae")
    m.box(5.6, 29.87, 19.2, 3.98, 2.8, 3.9, red)
    m.prism([(2.4, -Y), south_corner, house_corner,
             (4.6, -28.25), (2.37, -29.5)], 19.2, 23.5, red, "514c4a")
    for y in (-24, 10.5, 23):
        m.box(-.7, y, 19.2, 4.36, 1.76, .36, lead)
        m.box(-.7, y, 19.56, 4.12, 1.52, .13, glass("96acb2"))
        if m.detail:
            for x in (-1.75, -.7, .35):
                m.box(x, y, 19.69, .085, 1.54, .05, "d1cec9")
    m.box(-.6, -14.3, 19.2, 5.6, 10, 1.04, "756d65")
    m.box(-.6, -14.3, 20.24, 5.18, 1.18, .17, lead)
    for y in (-18, 4, 17):
        m.box(-6.37, y, 19.2, 2.45, .91, 1.42, red, top="e0d3bb")
    for x, y, w, d in ([(5.85, t, 1.55, 1.62) for t in
                        (-18, -16, -14, -12, 4, 6, 8, 10, 12, 14)] +
                       [(t, -1, 2.51, 2.52) for t in (-5.4, -2.6, .2, 3)]):
        m.box(x, y, 19.2, w, d, 1.45, lead, top="bebdb4")
        if m.detail:
            for dx in ((-.61, .61) if w > 2 else (0,)):
                for dy in ((-.61, .61) if d > 2 else (0,)):
                    m.column(x+dx, y+dy, 20.65, .45, .07, iron, 8)
    # Timber cistern, open steel trestle and full bearing deck.
    for dx in (-1.55, 1.55):
        for y in (1.7, 4.8):
            m.box(.15+dx, y, 19.2, .24, .24, 3.54, iron)
        m.wire((.15+dx, 1.7, 19.3), (.15+dx, 4.8, 22.74), .08, iron)
        m.wire((.15+dx, 4.8, 19.3), (.15+dx, 1.7, 22.74), .08, iron)
    m.box(.15, 3.25, 22.74, 4.55, 4.55, .35, iron)
    n = 20 if m.detail else 12
    m.column(.15, 3.25, 23.09, 2.21, 4.69, "99826d", n)
    for k in range(9 if m.detail else 3):
        m.column(.15, 3.25, 23.24+k*(.54 if m.detail else 2.16),
                 2.25, .068, iron, n, cap=False)
    m.column(.15, 3.25, 27.78, 2.34, .86, metal("705645"), n, upper=.08)


def build(m):
    plan = [(-X, -Y), south_corner, house_corner, *east_return, (X, Y), (-X, Y)]
    m.prism(plan, 0, 4.5, iron, cap=False, bottom=True)
    m.prism(plan, 4.5, 19.2, red, cap="514c50")
    for z, out, h, color in ((15.5, .2, .16, "ba9884"), (18.44, .12, .73, "876858"),
                              (19.17, .29, .26, brown), (19.43, .49, .18, "61483f"),
                              (19.61, .64, .13, "92725e")):
        # Keep projecting courses off the attached east face.
        m.box(-X-out/2+.15, 0, z, .3+out, 2*Y+2*out, h, color)
        for sign in (-1, 1):
            m.box(.15, sign*(Y+out/2-.15), z, 2*X-.3, out+.3, h, color)
    m.prism([(X-.3, -28.25), house_corner, *east_return,
             (X, 28.225), (X-.3, 28.225)], 19.2, 19.93, brown)
    # U-shaped steel canopy with quadrant returns at the two street corners.
    r = 3.14
    edge = [(X-.1, Y+r)]
    for j in range(13):
        a = pi/2+j*pi/12
        edge.append((-X+r*cos(a), (Y if j <= 6 else -Y)+r*sin(a)))
        if j == 6:
            edge.append((-X-r, -Y))
    edge += [(X-.1, -Y-r), (X-.1, -Y+.1), (-X+.1, -Y+.1),
             (-X+.1, Y-.1), (X-.1, Y-.1)]
    m.prism(edge, 4.24, 4.54, iron, "555353", bottom=True)
    frontage(m, m.wall((-X, Y), (-X, -Y)), 'west')
    frontage(m, m.wall((-X, -Y), (X, -Y)), 'south')
    frontage(m, m.wall((X, Y), (-X, Y)), 'north')
    roof(m)
