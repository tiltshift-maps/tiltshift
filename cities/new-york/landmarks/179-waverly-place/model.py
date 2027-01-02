from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="181 Waverly Place", group="building",
             at=[-74.00117894, 40.73433167], angle=12.4616,
             replace=[[0, 0, 3, 3]], view=[-1, 2, 9, 19.69, 49, 143])

PLAN = [(-7.186, -15.748), (.515, -15.748), (.515, -9.796),
        (8.114, -9.796), (8.115, 12.867), (-7.185, 13.397)]
STONE = ashlar("b59680")
RED = brick("a54d3b")
IRON = metal("292734")
SILL = "d6bba1"
DARK = "372f31"
SASH = "e3dcd0"


def sash(m, wall, s, z, w=1.05, h=1.95, front=False, ac=False):
    pane = room_window("456174" if front else "394f61", *wall.pt(s, z))
    wall.panel(s, z, w, h, DARK, .028)
    wall.panel(s, z+.08, w-.15, h-.17, pane, .05)
    wall.panel(s, z+h*.51, w-.1, .065, SASH, .075)
    if m.detail:
        for sign in (-1, 1):
            wall.panel(s+sign*(w/2-.063), z+.04, .058, h-.07, SASH, .071)
        wall.panel(s, z+h-.096, w-.08, .058, SASH, .09)
        wall.panel(s, z+.03, w-.08, .063, SASH, .09)
        if front:
            wall.panel(s, z+h*.55, .032, h*.39, SASH, .076)
        wall.box(s, z+h+.005, w+.16, .13, .115, "a18370" if front else "8a4034", .04)
        if ac:
            wall.box(s, z+.1, .68, .4, .34, metal("bbb9ae"), .2)
            wall.panel(s, z+.15, .56, .21, "61636a", .414)
    wall.box(s, z-.085, w+.18, .225, .12, SILL if front else "825342", .075)


def escape(m, wall):
    mid = 6.58
    for floor in range(4):
        z = 4.27+3.21*floor
        wall.box(mid, z, 4.12, 1.14, .13, IRON, .56)
        wall.box(mid, z+1.07, 4.12, .068, .072, IRON, 1.095)
        for sign in (-1, 1):
            x = mid+sign*2.025
            wall.box(x, z+1.07, .07, 1.06, .072, IRON, .53)
            if m.detail:
                for j in range(1, 6):
                    m.wire(wall.pt(x, z+.13, j*.18), wall.pt(x, z+1.08, j*.18), .016, "322f35")
            m.beam(wall.pt(x, z-.56), wall.pt(x, z+.04, 1.04), .045, IRON, 4)
        for j in range(5):
            x = mid+(j-2)*1.0125
            wall.box(x, z+.13, .064, .064, .94, IRON, 1.095)
            if m.detail and j < 4:
                for k in range(1, 6):
                    t = x+k*.169
                    m.wire(wall.pt(t, z+.13, 1.095), wall.pt(t, z+1.07, 1.095), .015, "322f35")
        if floor:
            for out in (.28, .93):
                m.beam(wall.pt(mid-1.25, z-3.11, out),
                       wall.pt(mid+1.25, z+.02, out), .073, IRON, 4)
            if m.detail:
                for step in range(1, 15):
                    wall.box(mid-1.25+step/6, z-3.11+step*.208, .2, .73, .056, IRON, .605)
    for x in (5.12, 5.68):
        wall.box(x, 2.35, .055, .06, 2, IRON, 1.06)
    for j in range(7):
        wall.box(5.4, 2.39+j*.27, .56, .05, .047, IRON, 1.06)


def shops(m, w):
    # Two separate shopfronts with a tiled pier between them.
    w.panel(7.655, 0, 15.31, 3.7, "332f34", .025)
    w.box(7.65, 2.98, 15.28, .25, .67, "26242a", .11)
    for s, width in ((1.89, 2.94), (6.97, 2.96), (10.21, 2.45), (13.76, 2.32)):
        w.panel(s, .55, width, 2.42, "87776a", .072)
        w.panel(s, .63, width-.14, 2.26, room_window("42606b", *w.pt(s, .63)), .096)
        w.box(s, .49, width+.08, .2, .085, "958b80", .11)
        if m.detail:
            w.panel(s, 2.56, width, .045, DARK, .12)
            if s > 9:
                w.panel(s, .57, .055, 2.35, DARK, .127)
    for center, count in ((4.43, 2), (11.99, 1)):
        w.box(center, 0, count*.97+.12, .46, .15, "a1614b", .22)
        for i in range(count):
            s = center+(i-(count-1)/2)*.96
            w.panel(s, .18, .9, 2.7, "171821", .052)
            w.panel(s, .53, .69, 1.85, glass("304354"), .076)
            if m.detail:
                w.panel(s, 2.52, .69, .25, glass("465566"), .076)
                w.box(s+(.31 if i == 0 else -.31), 1, .044, .12, .32, "d2ac66", .125)
    if m.detail:
        for z in (2.96, 3.65):
            w.box(7.65, z, 15.3, .32, .055, metal("50474a"), .14)
        for s in (1, 3.3, 5.55, 7.88):
            m.beam(w.pt(s, 3.82), w.pt(s, 3.73, .48), .028, IRON, 5)
            m.column(*w.xy(s, .48), 3.61, .14, .13, IRON, 8, .045)


def build(m):
    m.cap(PLAN, 17.82, "cdc8ba")
    walls = list(m.walls(PLAN))
    for i, w in enumerate(walls):
        paint = STONE if i == 4 else RED if i == 5 else brick("855045")
        w.panel(w.length/2, 0, w.length, 17.82, paint, 0)
        # Individual parapet runs on the inside of the lot.
        top = 18.38 if i < 4 else 18.78
        w.box(w.length/2, 17.82, w.length, .23, top-17.82, paint, -.115)
        w.box(w.length/2, top, w.length, .26, .09, metal("655856"), -.13)
    tenth, wave = walls[4:]
    shops(m, tenth)
    tenth.box(6.58, 18.87, 8.35, .22, .24, STONE, -.11)
    tenth.box(6.58, 19.11, 4.8, .22, .21, STONE, -.11)
    tenth.box(6.58, 19.32, 4.85, .29, .095, IRON, -.1)
    if m.detail:
        for s in (2.43, 10.73):
            tenth.box(s, 3.72, .24, .098, 15.35, "b09280", .024)
        for z in (4.39, 16.97, 17.15):
            tenth.box(7.65, z, 15.29, .17, .07, "967864", .071)
        for s in (6.31, 6.85):
            tenth.box(s, 17.64, .42, .13, .48, SILL, .05)
    for f in range(4):
        z = 4.78+3.21*f
        for j, s in enumerate((1.08, 3.05, 4.85, 6.58, 8.3, 10.04, 12.22, 14.31)):
            sash(m, tenth, s, z, 1.13, front=True, ac=(f, j) in {(1, 6), (1, 3), (2, 5)})
        for j, s in enumerate((1.4, 6.1, 8.05, 10.13, 14.42, 16.38, 20.66, 22.74, 26.03, 28.02)):
            sash(m, wave, s, z, .87 if j in (1, 4) else 1.06, ac=(f, j) in {(0, 0), (2, 6)})
        for w, bays in ((walls[1], (1.48, 4.21)), (walls[2], (1.16, 3.07, 5.96))):
            for s in bays:
                sash(m, w, s, z, .94, 1.78)
    escape(m, tenth)
    wave.panel(1.75, 0, 3.5, 3.67, DARK, .03)
    wave.box(1.75, 3, 3.5, .24, .65, "26242a", .11)
    for s in (.86, 2.52):
        wave.panel(s, .54, 1.51, 2.38, glass("38515e"), .055)
    wave.panel(16.32, 0, 25.64, 3.98, ashlar("a48573"), .012)
    wave.box(16.32, 3.91, 25.64, .32, .19, SILL, .13)
    for s in (6.1, 8.05, 10.13, 14.42, 20.66, 22.74, 26.03, 28.02):
        sash(m, wave, s, .95, 1.05, 2.23, True)
    wave.box(17.36, 0, 2.7, .16, 3.6, "c4a791", .067)
    wave.panel(17.36, .12, 2.03, 3.18, DARK, .164)
    for s in (16.91, 17.81):
        wave.panel(s, .48, .74, 2.1, glass("34404c"), .18)
    wave.box(17.36, 3.36, 2.99, .55, .22, SILL, .26)
    wave.box(17.36, 0, 2.4, .63, .18, "847976", .32)

    # CityGML roof faces re-registered to the building envelope.
    for ring, h in [([(-.76, -.31), (4.17, -.31), (4.21, 1.92), (2.86, 1.90), (-.72, 1.92)], 21.8),
                    ([(-.72, 1.92), (2.86, 1.90), (2.90, 4.07), (-.70, 4.03)], 23.3)]:
        m.prism(ring, 17.82, h-.13, brick("856556"))
        m.prism(ring, h-.13, h, "c7c1b4")
    m.box(1.1, -.33, 17.82, 1.14, .13, 2.16, metal("68656a"))
    for x, y in ((5.52, -4.65), (5.52, -2.86), (-2.64, 6.41)):
        m.box(x, y, 17.82, 1.67, 1.44, .26, "83796e")
        m.box(x, y, 18.08, 1.45, 1.25, .81, metal("aaa99e"))
        if m.detail:
            m.column(x, y, 18.89, .48, .05, IRON, 12)
            for j in range(-2, 3):
                m.box(x, y+j*.15, 18.94, .69, .044, .03, "9f9f96")
    # Low flashing and a short duct between the paired roof units and core.
    m.box(1.68, -.49, 17.82, 5.56, .26, .19, "938575")
    m.box(4.39, -1.62, 17.82, .44, 2.76, .37, metal("a49a8c"))
    m.box(4.81, -2.8, 17.82, .4, .4, .35, metal("a49a8c"))
    if m.detail:
        for y in (-2.36, -1.66, -.96):
            m.box(4.39, y, 18.19, .46, .06, .046, "695f58")
