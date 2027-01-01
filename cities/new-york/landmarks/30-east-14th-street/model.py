"""30–32 East 14th. Local north faces the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="30–32 East 14th Street", at=[-73.99228791, 40.7351474],
             angle=-28.88768, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 7, 13, 20.02, 48, -122])

# Photogrammetric ring in the city's metric grid, including party-wall vertices.
PLAN = [(-7.6765, -13.0709), (7.6776, -13.0709), (7.6775, -11.7082),
        (7.6763, 13.0709), (-7.6779, 13.0709), (-7.6773, 2.0168)]
trim = metal("a3a6a0")
shadow = "393834"
coping = metal("827e72")


def build(m):
    # Leave the last 24 cm for the stone skin and deep steel sash reveals.
    core = PLAN.copy()
    core[3:5] = [(7.6763, 12.83), (-7.6779, 12.83)]
    m.prism(core, 0, 22.28, brick("a48771"), cap="dbd9cb")
    front = m.wall((7.677, 12.83), (-7.677, 12.83))
    shops(m, front)
    # Broad centre pier continues through the high attic. Stagger the colour
    # of individual facing slabs very slightly across the joints.
    front.box(7.677, 6, 15.354, .15, 16.28, "aa9277", .075)
    widths = [1.477, 1.2, 1.2, 1.2, 1.2, 1.4, 1.4, 1.2, 1.2, 1.2, 1.2, 1.477]
    tones = ["dec5a1", "dcc19c", "e0c7a6", "dfc39f"]
    s = 0
    for j, w in enumerate(widths):
        for i in range(20):
            if j not in (0, 5, 6, 11) and i % 5 < 3 and i < 18:
                continue
            front.box(s+w/2, 6+i*.814, w-.04, .096, .774,
                      tones[(i*7+j*3+i*j) % 4], .192)
        s += w
    for floor in range(4):
        z = 6 + 4.07*floor
        for bank, c in enumerate((3.877, 11.477)):
            front.panel(c, z, 4.8, 2.44, shadow, .164)
            for j in range(8):
                x = c+(j-3.5)*.59
                room = c+((j//4)-.5)*2.36
                tint = room_window(["52636a", "42545e", "647783"][(floor+bank+j//4)%3],
                                   *front.pt(room, z+.1))
                front.panel(x, z+.05, .55, 2.33, tint, .185)
                if m.detail:
                    front.panel(x-.295, z+.03, .044, 2.38, trim, .205)
            for k in range(1, 6):
                if m.detail or k == 3:
                    front.panel(c, z+k*.4, 4.73, .036, trim, .215)
            front.box(c, z-.05, 4.85, .2, .085, coping, .22)
            if m.detail:
                for j in (1, 5):
                    if (bank+floor+j//4) % 4 == 1:
                        continue
                    x = c+(j-3.5)*.59
                    front.box(x, z+.04, .61, .52, .42, "ccc7b8", .44)
                    front.panel(x, z+.11, .47, .26, "525453", .72)
                    for k in range(3):
                        front.panel(x, z+.14+.08*k, .46, .025, trim, .74)
    rear = m.wall(*PLAN[:2])
    for i in range(4):
        for j in range(6):
            s, z = 1.58+2.44*j, 6.25+4.07*i
            rear.panel(s, z, 1.46, 2.18, shadow)
            rear.panel(s, z+.1, 1.26, 1.98, room_window("475564", *rear.pt(s, z)), .065)
            if m.detail:
                rear.panel(s, z+1, 1.35, .07, trim, .09)
                rear.box(s, z-.06, 1.58, .22, .13, "b7a591", .07)
    roof(m)


def shops(m, wall):
    wall.box(7.677, 0, 15.35, .1, 6, shadow, .05)
    for c, width, frame, fascia in [(3.49, 6.98, "353538", "24262a"),
                                     (12.15, 6.4, "ede6d8", "a53561")]:
        wall.box(c, 3.62, width, .48, 2.38, frame, .32)
        wall.box(c, 3.94, width-.48, .14, 1.78, fascia, .62)
        wall.box(c, 3.51, width, .81, .14, coping, .44)
        for side in (-1, 1):
            wall.box(c+side*(width/2-.1), 0, .2, .36, 3.51, frame, .24)
        step = (width-.4)/6
        for j in range(6):
            x = c+(j-2.5)*step
            door = j in (2, 3)
            wall.panel(x, .12, step-.06, 3.32, glass("364951" if door else "59717a"), .14)
            wall.box(x-step/2, 0, .065, .12, 3.5, trim, .2)
            if door and m.detail:
                wall.box(x+(.36 if j == 2 else -.36), 1, .05, .13, .69, trim, .29)
        wall.box(c, 2.61, width-.35, .11, .1, trim, .22)
    wall.box(7.965, 3, 1.97, .32, 3, "ded7c9", .24)
    wall.panel(7.965, .12, 1.45, 2.72, glass("242930"), .16)
    wall.box(7.965, 2.87, 1.95, .6, .11, coping, .36)
    wall.box(8.51, .97, .055, .1, .68, trim, .25)


def roof(m):
    for sign in (-1, 1):
        m.box(sign*7.57, 0, 22.28, .21, 26.14, .36, "b9aa97", top=coping)
        m.box(0, sign*12.95, 22.28, 14.94, .24, .36, "dbc4a4", top=coping)
    # Dark east plant enclosure, transverse vent row and rear access.
    m.box(4.2, 9.6, 22.28, 4.9, 3.44, .38, coping, top="545957")
    for x in (3, 5.35):
        m.box(x, 9.6, 22.66, 1.83, 2.56, .73, metal("919894"))
        if m.detail:
            for y in (9, 10.2):
                m.column(x, y, 23.39, .49, .08, shadow, 12)
                m.column(x, y, 23.47, .15, .05, trim, 8)
    for i in range(4):
        x = -6.2+1.82*i
        m.box(x, 1, 22.28, 1.31, 2.22, .61, "998d7c", top="545654")
        if m.detail:
            for j in range(6):
                m.box(x, .15+j*.34, 22.89, 1.22, .065, .055, trim)
    m.box(-3.9, -5, 22.28, 6.7, 2.8, 1.81, "bbac94", top="e6e0d2")
    m.box(-3.9, -6.39, 24.09, 6.79, .18, .16, coping)
    m.box(2.2, -3.5, 22.28, 2.8, 2, .47, coping, top="676b68")
    if m.detail:
        for x in range(-6, 7, 2):
            m.box(x, 0, 22.28, .05, 25.6, .035, "c9c5bb")
        for y in (-10, -8, 5):
            m.column(6.74, y, 22.28, .19, .71, coping, 8)
