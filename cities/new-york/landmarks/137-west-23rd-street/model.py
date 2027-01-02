"""Selis Manor, with x running east along 23rd Street."""
from art import brick, glass, metal, room_window, window, lit

PLACE = dict(name="Selis Manor", group="building", at=[-73.99421465, 40.74378751],
             angle=-28.97, replace=[[0, 0, 4, 4]], view=[3, -10, 14, 19.14, 36, 12],
             frame=370)

W, E, FRONT, BACK = -28.71, 36.92, -12.56, 5.31
stone = "e4ded4"
shell = brick("9c847a")
frame = metal("e1e0dc")
vent = metal("798489")
slate = metal("475561")


def build(m):
    # Rear podium returns around the southeast corner of the Hyatt base.
    m.prism([(W, FRONT), (E, FRONT), (E, BACK), (5.45, BACK),
             (5.45, 17.68), (-16.27, 17.68), (-16.27, 17.38),
             (W, 17.365)], 0, 4.6, shell, "b7b0a6")
    m.box(4.105, -3.625, 4.6, 65.63, 17.87, 29.7, shell,
          top="ccc6bb", bottom=False)
    street = m.wall((W, FRONT), (E, FRONT))
    yard = m.wall((E, BACK), (W, BACK))
    for wall in (street, yard):
        wall.box(32.815, 3.38, 65.59, .17, 1.2, stone)
        wall.box(32.815, 33.25, 65.59, .22, 1.25, stone)
        wall.box(32.815, 34.5, 65.59, .29, .11, vent)
        for i, panes in enumerate((3, 3, 3, 2, 3, 2, 3, 3, 3, 3, 2, 3, 2, 3, 3, 3)):
            s = 2.065 + i * 4.1
            width = 2.54 if panes == 3 else 1.78
            wall.panel(s, 4.64, width, 28.58, frame, .04)
            for level in range(10):
                z = 4.66 + 2.85 * level
                tint = room_window(("49606a", "566f78", "607581")[(level+i)%3],
                                   *wall.pt(s, z))
                wall.panel(s, z+.69, width-.19, 2.02, tint, .075)
                wall.panel(s, z+.09, width-.2, .49, vent, .08)
                if m.detail:
                    for j in range(1, panes):
                        wall.panel(s+width*(j/panes-.5), z+.65, .095, 2.1, frame, .11)
                    wall.panel(s, z+1.97, width-.18, .055, slate, .095)
                    if wall is street:
                        # Light aluminum eyebrows, with two open slots.
                        wall.box(s, z+2.75, width+.10, .51, .085, frame, .23)
                        for dx in (-.43, 0, .43):
                            wall.box(s+dx*width, z+2.835, .055, .46, .125, vent, .23)
                        wall.panel(s, z+.31, width-.21, .065, slate, .105)
                elif wall is street:
                    wall.panel(s, z+2.74, width+.08, .105, stone, .12)
    lobby(m, street)
    for x in (-23, -15, -7, 1):
        yard.panel(E-x, .48, 4.2, 2.73, glass("56696b"), .055)
    # The east end faces the gap to the church.
    end = m.wall((E, FRONT), (E, BACK))
    for s in (2.25, 15.62):
        end.panel(s, 4.65, 1.55, 28.55, frame)
        for i in range(10):
            z = 5.35+i*2.85
            end.panel(s, z, 1.36, 2, room_window("536473", *end.pt(s, z)), .08)
    end.box(8.935, 33.25, 17.83, .18, 1.25, stone)
    roof(m)


def lobby(m, wall):
    for x, w, n in [(-26.5, 2.4, 1), (-21, 4.6, 4), (-16, 1.5, 1),
                     (-12, 2.4, 2), (-8, 1.6, 1), (-4, 5.05, 4),
                     (1.33, 4.6, 4), (4.8, 1.45, 1), (9.9, 6.6, 5),
                     (14.5, 2, 2), (18.5, 1.7, 1), (22.5, 2.5, 2),
                     (27, 4, 3), (32.5, 4.6, 4)]:
        door = x in (1.33, 4.8, 14.5, -26.5)
        z = .04 if door else .31
        s = x-W
        wall.panel(s, z, w, 3.36-z, frame, .04)
        paint = window("889899") if x in (1.33, 4.8, 14.5, -4) else glass("51646b")
        assert w/n > .1 and z < 2.3
        for j in range(n):
            wall.panel(s-w/2+w*(j+.5)/n, z+.07, w/n-.09, 3.2-z, paint, .08)
        wall.panel(s, 2.44, w, .085, frame, .115)
        if m.detail:
            wall.panel(s, .86, w, .07, frame, .12)
    for x, w, color in [(4.8, 1.45, "542b43"), (14.5, 2, "9d3837")]:
        for sign in (-1, 1):
            wall.box(x-W+sign*(w/2+.12), 0, .24, .35, 2.78, color, .13)
        wall.box(x-W, 2.78, w+.48, .36, .58, color, .13)
    m.box(2.595, -15.19, 3.7, 7.53, 5.34, .7, "c5bcb2", top="b4afa5")
    m.box(11.2, -13.38, 2.67, 8.8, 1.74, .11, "a33b35")
    if m.detail:
        for x in (.12, 2.6, 5.08):
            for y in (-13.55, -15.18, -16.81):
                m.box(x, y, 3.635, .42, .42, .065, lit("ffdda1"))
        for x in (-18, -10, 17, 20.5):
            wall.box(x-W, 2.41, .42, .28, .2, frame)
    m.light(2.6, -15, 3.3, 6, "ffd799", False)


def roof(m):
    for x, w in [(-25.37, 6.68), (33.75, 6.34)]:
        m.box(x, -3.46, 34.3, w, 3.02, 2.1, "ac9789", top=stone, bottom=False)
        if m.detail:
            m.box(x, -3.46, 36.4, w-.24, 2.8, .12, vent)
    m.prism([(5.1, -12.56), (9.9, -12.56), (9.9, -1.9), (5.8, -1.9),
             (5.8, -7.4), (5.1, -7.4)], 34.3, 36.8, shell, stone)
    # Open well within the tall brick service core.
    m.box(2.1, -3.75, 34.3, 7.4, 7.3, 5.7, shell, top=slate, bottom=False)
    for x in (-1.33, 5.53):
        m.box(x, -3.75, 40, .54, 7.3, 6.8, shell, top=stone, bottom=False)
    for y in (-7.13, -.37):
        m.box(2.1, y, 40, 6.32, .54, 6.8, shell, top=stone, bottom=False)
    m.column(2.1, -3.75, 40, 2.85, 4.7, "98765b", 16)
    m.column(2.1, -3.75, 44.7, 3, 1.26, "cfa980", 16, upper=.12)
    if m.detail:
        for z in (40.5, 42, 43.5, 44.55):
            m.column(2.1, -3.75, z, 2.89, .09, slate, 16)
        m.wall((-1.6, -7.4), (5.8, -7.4)).panel(3.7, 40.3, 5.5, 4.9, slate)
    # Planted terrace, slatted pergola and service runs.
    m.box(17.6, -7.62, 34.3, 15, 8.9, .13, "b9a997")
    for y in (-11.5, -3.9):
        m.box(17.6, y, 34.43, 14.5, 1, .65, shell)
        m.box(17.6, y, 35.08, 14.25, .88, .73, "697149")
    for x in (13, 18):
        for y in (-9.9, -5.7):
            m.box(x, y, 34.43, .18, .18, 2.4, slate)
        m.box(x, -7.8, 36.83, .22, 4.9, .16, slate)
    for i in range(10 if m.detail else 5):
        m.box(15.5, -10+i*(.48 if m.detail else .96), 36.99, 5.6, .29, .15, "b49370")
    for x in (-18, -10, 14, 24):
        m.box(x, 1.9, 34.3, 1.48, 3.85, .75, vent)
        m.box(x+2.4, 3.2, 34.3, 3.32, .86, .59, "ede7da")
        if m.detail:
            for y in (1.05, 2.75):
                m.column(x, y, 35.05, .59, .13, slate, 10)
    for x in (-19, -10):
        m.box(x, -7, 34.3, 1, 8, .62, stone)
        m.box(x+2, -10.48, 34.3, 3, .96, .62, stone)
    for x in (-24, -14, -4):
        m.box(x, 11, 4.6, 3.7, 1.8, .39, vent, top="ddd7c7")
