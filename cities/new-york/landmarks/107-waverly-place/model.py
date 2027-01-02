"""107 Waverly. Local x follows the row toward MacDougal."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Asaph Stone House · 107 Waverly Place",
             at=[-73.99883189, 40.73259232], angle=-32.78384, group="building",
             view=[-.34, -14.65, 9.85, 20.95, 46, 37], detail=52,
             replace=[[0, 0, 1.4, 1.4]])

F = -15.2893
L, R = -4.2524, 3.584
stone, edge, shade = "956c60", "b78c78", "664b48"
iron, brass = metal("302f34"), metal("bf9455")
sash = "f4ebda"


def build(m):
    # The west court opens immediately behind the tall front block.
    front = [(L, F), (R, F), (3.5827, .2556), (-4.2537, .2556)]
    # Follow the registered rear neighbor only over the shared span.
    wing = [(-1.6872, .2556), front[2], (3.5815, 15.867),
            (-2.043, 15.885), (-2.045, 16.5747),
            (-4.0979, 16.5747), (-4.0974, 10.7452), (-1.688, 10.7452)]
    m.prism(front, 0, 2.23, stone, cap=False)
    m.prism(front, 2.23, 17.85, brick("ab5139"), "817f79")
    m.prism(wing, 0, 14.9, brick("936251"), "706e69")
    w = m.wall(*front[:2])
    w.box(3.91, 2.11, 7.8, .27, .16, shade, .08)
    w.box(3.91, 2.27, 7.8, .32, .11, edge, .1)

    def opening(wall, x, z, width, h, street=False, room=None, sill_trim=0):
        assert width > .14 and h > .13
        pane = room_window("536674", *(room or wall.pt(x, z)))
        wall.panel(x, z, width, h, sash if street else "c5b6a0", .035)
        wall.panel(x, z+.065, width-.14, h-.13, pane, .075)
        if street or m.detail:
            wall.panel(x, z+h/2-.04, width-.1, .08, sash, .108)
            assert 0 <= sill_trim <= .105
            wall.box(x+sill_trim/2, z-.115, width+.21-sill_trim, .23, .13, stone, .075)
        if street and z > 2:
            b, t = width*.5+.07, z+h
            wall.box(x, t, 2*b, .16, .29, stone, .055)
            if m.detail:
                for s in (-1, 1):
                    m.tri(wall.pt(x+s*b, t, .135), wall.pt(x+s*b, t+.29, .135),
                          wall.pt(x+s*(b+.09), t+.29, .135), stone)
                    wall.panel(x+s*(width-.14)/6, z+.06, .034, h-.12, sash, .12)
                for i in (1, 2, 4, 5):
                    wall.panel(x, z+i*h/6, width-.13, .035, sash, .14)

    bays = [1.36, 3.85, 6.34]
    for i, x in enumerate(bays):
        if i < 2:
            opening(w, x, .23, 1.19, 1.49, True)
            opening(w, x, 2.55, 1.28, 2.96, True)
            if m.detail:
                for j in range(7):
                    w.box(x+.16*(j-3), .15, .035, .18, 1.64, iron, .082)
        for z, h in [(7, 2.35), (11.05, 2.04), (14.83, 1.79)]:
            opening(w, x, z, 1.24, h, True)

    # Garden elevation, west light court and the hotel's recessed flank.
    # Keep the original room seeds. Recess the two concealed bays so even
    # their sill noses stay inside the party wall. The west bay is exposed.
    garden = m.wall((3.5815, 16.5747), wing[5])
    shared = m.wall(wing[2], wing[3])
    recessed = m.wall(shared.xy(0, -.20), shared.xy(shared.length, -.20))
    for z in (1.12, 4.7, 8.22, 11.76):
        for x in (1.38, 3.82):
            opening(recessed, x, z, 1.09, 1.95, room=garden.pt(x, z))
        opening(garden, 6.25, z, 1.09, 1.95, sill_trim=.04)

    for a, b, xs in [(7, 0, (2, 5.2, 8.45)),
                     (1, 2, (1.5, 4.42, 7.32))]:
        wall = m.wall(wing[a], wing[b])
        for z in (1.12, 4.7, 8.22, 11.76):
            for x in xs:
                opening(wall, x, z, 1.09, 1.95)

    # Broad brownstone entablature and recessed pair of ivory leaves.
    x = 6.34
    w.box(x, 2.27, 2.48, .22, 3.49, shade, .06)
    w.panel(x, 2.32, 1.77, 3.22, sash, .2)
    w.panel(x, 5.02, 1.47, .39, glass("323336"), .24)
    w.box(x, 4.88, 1.77, .18, .12, "dacdbc", .22)
    for s in (-1, 1):
        u = x+s*1.077
        w.box(u, 2.30, .41, .48, 3.19, stone, .17)
        w.box(u, 5.49, .49, .56, .16, edge, .19)
        w.panel(x+s*.39, 2.32, .765, 2.56, "d6c9b9", .242)
        w.panel(x+s*.39, 2.53, .67, 2.28, sash, .28)
        w.panel(x+s*.39, 2.32, .765, .19, brass, .285)
        if m.detail:
            for shift in (-.093, .093):
                w.panel(u+shift, 2.58, .047, 2.75, shade, .435)
            w.box(x+s*.1, 3.34, .072, .14, .11, brass, .324)
            w.box(x+s*.823, 4.43, .119, .22, .25, iron, .28)
    w.box(x, 5.65, 2.69, .56, .62, stone, .18)
    w.box(x, 6.27, 2.83, .77, .15, shade, .3)
    w.box(x, 6.42, 2.93, .85, .16, edge, .32)

    # Stoop and continuous ironwork, with open cross panels at the parlor.
    w.box(x, 0, 2.54, 1.04, 2.32, stone, .51)
    for j in range(10):
        d = 1.18+j*.3
        h = 2.32*(10-j)/11
        w.box(x, 0, 2.54, .30, h, stone, d)
        if m.detail:
            w.box(x, h-.065, 2.59, .37, .067, edge, d+.019)
    for u in (5.13, 7.55):
        for j in range(11):
            d = 1+j*.3
            z = 2.32-j*2.32/11
            w.box(u, z-.045, .067, .072, .99, iron, d)
        for dz in (.94, .21):
            m.beam(w.pt(u, 2.32+dz, 1), w.pt(u, 2.32/11+dz, 4), .052, iron, 6)
        w.box(u, 3.22, .075, .67, .08, iron, .685)
        if m.detail:
            px, py = w.xy(u, .73)
            m.lathe(px, py, [(.16, 2.32), (.09, 2.46), (.21, 2.72),
                             (.23, 2.78), (.12, 2.82)], iron, 8)
            m.dome(px, py, 2.8, .16, .31, "475537", 8, 4)

    w.box(2.56, 2.19, 5.02, .97, .17, shade, .47)
    for z in (2.43, 3.26):
        w.box(2.56, z, 4.96, .071, .067, iron, .89)
        for u in (.12, 5):
            w.box(u, z, .07, .9, .067, iron, .44)
    for i in range(9):
        u = .12+i*.61
        w.box(u, 2.34, .062, .064, .99, iron, .89)
        if m.detail and i < 8:
            for low, high in ((2.49, 3.27), (3.27, 2.49)):
                m.beam(w.pt(u, low, .89), w.pt(u+.61, high, .89), .024, iron, 4)
            w.box(u+.305, 2.81, .11, .12, .14, iron, .89)
    if m.detail:
        for z in (.29, 1.09):
            w.box(2.56, z, 4.95, .07, .07, iron, 3.86)
        for j in range(30):
            w.box(.12+j*.169, 0, .04, .044, 1.2, iron, 3.86)

    # Projecting bracket cornice, raised coping and lower service wing.
    for z, depth, h, color in [(17.22, .29, .13, "534039"), (17.35, .23, .47, "392e2b"),
                               (17.82, .76, .17, "604e43"), (17.99, .85, .11, iron)]:
        w.box(3.918, z, 7.82, depth, h, color, depth/2-.06)
    for j in range(13):
        w.box(.25+j*.61, 17.39, .175, .46, .43, "54423b", .305)
    for xx in (-4.14, 3.47):
        m.box(xx, -7.52, 17.85, .2, 15.51, .28, shade)
    m.box(-.32, .13, 17.85, 7.39, .22, .26, stone)
    m.box(-3.72, -3.7, 17.85, .63, 1.63, .66, brick("844739"))
    m.box(-3.72, -3.7, 18.51, .77, 1.77, .09, "baac97")
    for xx, yy, z in [(1.9, -2.4, 17.85), (.36, 13.74, 14.9)]:
        m.box(xx, yy, z, 1.36, 1.94, .17, iron)
        m.box(xx, yy, z+.17, 1.19, 1.77, .19, glass("81969c"))
        if m.detail:
            for dy in (-.45, 0, .45):
                m.box(xx, yy+dy, z+.36, 1.21, .045, .046, iron)
    m.box(2.54, 7.28, 14.9, 1.45, 2.4, .59, "afa99f")
    if m.detail:
        for y in (6.72, 7.84):
            m.column(2.54, y, 15.49, .47, .09, iron, 10)
