"""Arlo Williamsburg. Local +X follows North 10th towards Wythe."""
from art import brick, glass, metal, room_window, circle

PLACE = dict(name="Arlo Williamsburg", at=[-73.95882821, 40.72163415],
             group="building", angle=-39, replace=[[0, 0, 4, 4]],
             view=[0, -2, 17, 19.15, 56, -14])

PLAN = [(-34.998, -12.771), (30.329, -12.435), (30.101, 18.355),
        (11.269, 18.458), (11.124, 9.020), (-34.982, 9.481), (-34.986, 4.149)]
clay = brick("b47154")
iron = metal("35363a")
rust = metal("a45230")
stone = "d7c9b5"
wood = "87513a"
coal = "464044"


def build(m):
    # The restaurant turns the corner below a recessed guest wing.
    m.prism(PLAN, 0, 4.3, clay, cap="998c80")
    shell = [PLAN[0], (1.62, -12.583), (1.62, -6.9), (30.288, -6.9),
             (30.187, 6.8), (-34.984, 6.8)]
    m.prism(shell, 4.3, 31.2, clay, cap="d5bea0")
    street, cheek, inset, end, garden, back = m.walls(shell)
    base, front = m.wall(*PLAN[:2]), m.wall(*PLAN[1:3])

    def pane(w, s, z, width, h, split=True):
        tint = ("567683", "465d69", "77919a", "526775")[int(s*7+z*3) % 4]
        w.panel(s, z, width, h, room_window(tint, *w.pt(s, z)), .088)
        if m.detail:
            w.panel(s, z-.07, width+.15, h+.14, iron, .045)
            if split:
                w.panel(s, z, .074, h, iron, .135)

    def rail(w, length, z, depth, bays):
        for offset in ([.48, 1.03] if m.detail else [1.03]):
            m.wire(w.pt(0, z+offset, depth), w.pt(length, z+offset, depth), .045, iron)
        count = bays*(4 if m.detail else 1)
        for i in range(count+1):
            s = i*length/count
            m.wire(w.pt(s, z, depth), w.pt(s, z+1.03, depth), .028, iron)
        for s in ((0, length) if depth else ()):
            m.wire(w.pt(s, z+1.03), w.pt(s, z+1.03, depth), .04, iron)

    # Brick blade, blind bay, narrow stair lights and large picture lights.
    for s in (.28, 3.6, 6.15, 9.55, 13.45):
        end.box(s, 4.31, .35, .27, 26.89, clay)
    pane(end, 11.48, 4.5, 3.19, 2.17, False)
    for k in range(7):
        z = 7.05 + 3.45*k
        pane(end, 4.98, z+.36, .97, 2.52, False)
        if k < 6:
            pane(end, 11.48, z+.12, 3.23, 3.03, False)
        else:
            end.panel(11.48, z+.12, 3.23, 3, rust, .08)
        for s, width in ((1.91, 2.98), (4.88, 2.29), (11.49, 3.55)):
            end.box(s, z-.1, width, .23, .18, brick("9d5940"))
        if m.detail:
            end.panel(1.91, z+.2, 2.81, 2.81, brick("a96249"), .05)
        # Corten eggcrate along North 10th.
        for i in range(11):
            pane(street, (i+.5)*3.32, z+.16, 3.01, 3.07)
        street.box(18.3, z-.16, 36.61, .5, .31, rust, .19)
        for i in range(2):
            pane(cheek, 1.38+i*2.88, z+.2, 2.53, 2.97)
        for i in range(5):
            pane(inset, 1.83+i*3.53, z+.12, 2.99, 3.03)
        for i in range(3):
            pane(back, 3+i*3.37, z+.42, 1.98, 2.44)
        # Balcony slabs with black guards, then the screened upper gallery.
        for i in range(18):
            pane(garden, (i+.5)*3.62, z+.04, 2.92, 3.15)
        garden.box(32.57, z-.21, 65.14, 1.69, .21, stone, .83)
        if k < 6:
            rail(garden, 65.14, z, 1.61, 18)
        else:
            for i in range(18):
                garden.panel((i+.5)*3.62, z, 3.39, 3.29, rust, 1.57)
            garden.box(32.57, 30.99, 65.14, 1.69, .21, stone, .83)
    for i in range(12):
        street.box(.07+i*3.32, 6.89, .31, .53, 24.31, rust, .24)
    street.box(18.3, 30.85, 36.61, .5, .35, rust, .19)
    for z in (24.3, 31.2):
        inset.box(14.3, z-.32, 28.6, 4.51, .32, iron, 2.24)
        rail(inset, 28.6, z, 4.4, 9)
        for i in range(6):
            s = 1+i*5.29
            m.wire(inset.pt(s, z-2.28), inset.pt(s, z-.3, 4.29), .11, iron)

    # Edge guards and planting at the lower terrace and roof.
    rail(m.wall((1.7, -12.41), (30.13, -12.26)), 28.42, 4.3, 0, 10)
    rail(m.wall((-34.7, -12.49), (1.48, -12.31)), 36.18, 31.2, 0, 11)
    rail(m.wall((29.93, 6.53), (-34.75, 6.53)), 64.68, 31.2, 0, 18)
    rail(m.wall((-34.71, 6.53), (-34.71, -12.49)), 19.02, 31.2, 0, 6)
    for x in (4, 10, 16, 22, 28):
        m.box(x, -11.42, 4.3, 3.5, .83, .59, wood)
        m.box(x, -11.42, 4.89, 3.36, .73, .56, "627341")
        if m.detail:
            m.column(x, -9.17, 4.3, .11, .76, iron, 6)
            m.column(x, -9.17, 5.06, .69, .09, stone, 10)
    for i in range(10):
        pane(base, 2.05+3.58*i, .32, 3.08, 3.59)
    for i in range(4):
        pane(inset, 2.04+4.23*i, 4.44, 3.7, 2.23)
    for i in range(6):
        pane(front, 17.63+i*2.34, .12, 2.04, 3.17)
    for i in range(6):
        front.box(16.46+i*2.34, .01, .16, .34, 3.47, iron, .08)
    for s in (5.35, 8.63, 11.86, 15.14):
        front.box(s, .05, .24, .29, 3.44, clay, .04)
    front.box(18.65, 3.49, 22.6, 1.66, .22, stone, .81)
    front.panel(11.7, 0, 3.44, 3.46, "58372c", .08)
    if m.detail:
        for z in (.94, 2.44):
            for radius, out, color in ((.69, .13, "b08d54"), (.62, .17, glass("39464a"))):
                rim = circle(11.7, z, radius, 16)
                for a, b in zip(rim, rim[1:]+rim[:1]):
                    m.tri(front.pt(11.7, z, out), front.pt(*a, out), front.pt(*b, out), color)
        front.panel(11.7, 0, .045, 3.46, iron, .22)
        for s in (9.42, 13.95):
            front.box(s, 1.43, .13, .26, .73, iron, .12)
    for x in (15, 20, 25):
        m.box(x, 12, 4.3, 3.37, 2.46, 1.32, "776f67")
        if m.detail:
            m.column(x, 12, 5.62, .88, .12, iron)
    # Deck, pool coping, lounges and gridded pavilion.
    m.box(-20, -2, 31.2, 18, 11, 3.04, iron)
    m.box(-20, -2, 34.24, 18.32, 11.35, .25, "48565d")
    if m.detail:
        for i in range(8):
            for j in range(5):
                m.box(-27.88+2.25*i, -6.4+2.2*j, 34.49, 2.12, 2.08, .06, "293c4b")
    for i in range(8):
        pane(m.wall((-29, -7.5), (-11, -7.5)), 1.12+i*2.25, 31.34, 2.08, 2.66)
    m.box(-19.9, -4.4, 34.49, 6.83, 5.24, .16, "617553")
    for x in (-32, -8.4):
        m.box(x, -3, 31.2, 2.64, 4.73, .74, "948679")
        if m.detail:
            for y in (-4, -2):
                m.column(x, y, 31.94, .85, .13, iron)
    for x in (-8, 10.6):
        m.box(x, 3.98, 31.2, 1.15, 4.02, .59, wood)
        m.box(x, 3.98, 31.79, 1, 3.92, .65, "5c743e")
    m.box(1, .5, 31.2, 15, 5.6, .29, "f2ebdb")
    m.box(1, .5, 31.49, 14.2, 4.77, .07, "51afbb")
    for i in range(6):
        m.box(-5+i*2.3, 4.96, 31.2, 1.66, 1.42, .47, "90b8cc")
    m.box(24.71, -2.72, 31.2, 11, 8.29, 4.16, clay)
    tower(m)


def tower(m):
    # Circular lounge bears on the brick lift head and a projecting steel disk.
    x, y = 22, -1
    n = 24
    for u, v in ((16.8, -1), (19, 3.6), (24, 4.3)):
        m.column(u, v, 31.2, .35, 4.16, iron, 8, cap=False)
    m.prism(circle(x, y, 7.53, n), 35.36, 35.91, iron, cap=stone, bottom=True)
    m.column(x, y, 35.91, 6.39, 6.27, wood, n)
    rim = circle(x, y, 6.48, n)
    for i, w in enumerate(m.walls(rim)):
        for z in (36.23, 39.19):
            w.panel(w.length/2, z, w.length-.21, 2.57,
                    room_window("37515d", *w.pt(w.length/2, z)), 0)
        if m.detail and i % 2 == 0:
            w.box(.08, 35.94, .25, .32, 6.18, wood, -.065)
    m.column(x, y, 42.18, 6.77, .22, iron, n)
    m.column(x, y, 42.4, 6.77, 1.52, coal, n, upper=.38)
    if m.detail:
        for a, b in zip(circle(x, y, 6.77, n), circle(x, y, .38, n)):
            m.wire((*a, 42.41), (*b, 43.92), .045, iron)
