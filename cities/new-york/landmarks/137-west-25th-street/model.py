"""137–139 West 25th. Local X follows the street toward Sixth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="137–139 West 25th Street", group="building",
             at=[-73.99342212, 40.74508336], angle=-28.982,
             replace=[[0, 0, 3, 3]], view=[0, -11.6, 18, 19.35, 24, 22], frame=350)

W, D = 10.265, 13.613
ivory = brick("e4dfd2")
stone = "c9bba7"
cream = "f6edda"
iron = metal("423e39")
edge = metal("72685c")
roof = "b6afa2"
slate = metal("586167")


def build(m):
    m.box(0, 0, 0, W*2, D*2, 48.5, brick("997459"), top=roof, bottom=False)
    front = m.wall((-W, -D), (W, -D))
    back = m.wall((W, D), (-W, D))

    def face(x, z, width, height, color, out):
        assert min(width, height) > 0
        front.panel(W+x, z, width, height, color, out)

    def trim(x, z, width, height, color, depth):
        assert min(width, height, depth) > 0
        front.box(W+x, z, width, depth, height, color, depth/2)

    def sash(x, z, width, height, count, transom):
        assert min(height-0.24, width/count-0.16, transom, height-transom) > 0
        face(x, z, width, height, iron, .155)
        for j in range(count):
            u = x + ((j+.5)/count-.5)*width
            tint = ("526471", "667888", "495968", "748390")[int(u*11+z*3) % 4]
            face(u, z+.11, width/count-.135, height-.22,
                 room_window(tint, u, -D, z), .18)
        face(x, z+transom, width, .085, iron, .21)
        if m.detail:
            trim(x, z-.055, width+.08, .09, edge, .275)
            for j in range(1, count):
                trim(x+width*(j/count-.5), z+.04, .08, height-.08, iron, .245)

    # Service entry to the west, two shopfronts and recessed dark east lobby.
    face(0, 0, 2*W, 5.32, stone, .045)
    for x, w in [(-8.24, 2.55), (-4.32, 4.68), (1.66, 5.95), (7.25, 3.18)]:
        face(x, .04, w, 4.73, iron, .085)
        lobby = x > 6
        if x > -8:
            for sign in (-1, 1):
                face(x+sign*w*.237, .18, w*.445, 2.83, glass("324454"), .115)
                if m.detail:
                    trim(x+sign*.19, .97, .055, .74, metal("ccab69"), .206)
        sash(x, 3.55, w-.16, 1.14, 2 if lobby else 3, .75)
        if not lobby:
            trim(x, 3.04, w, .48, edge if x < 0 else cream, .32)
    for x, w in [(-9.89, .72), (-1.64, .6), (5.15, .93), (9.54, 1.4)]:
        trim(x, .02, w, 1.28, "8e7d6c", .27)
        trim(x, 1.3, w, 3.43, stone, .29)
        trim(x, 4.73, w+.04, .2, cream, .37)
    trim(0, 5, 20.51, .32, stone, .41)
    trim(0, 5.32, 20.49, .12, cream, .49)

    # Three iron-framed loft floors. Four lights at centre, triples outside.
    face(0, 5.44, 2*W, 11.79, "a79a88", .05)
    for i in range(3):
        z = 5.44+3.93*i
        for x, w, n in [(-7.5, 3.75, 3), (-3.82, 3.14, 2), (0, 4.05, 4),
                        (3.82, 3.14, 2), (7.5, 3.75, 3)]:
            sash(x, z+.29, w, 2.99, n, 2.09)
        trim(0, z+3.35, 18.98, .39, iron, .23)
        if m.detail:
            trim(0, z+3.41, 18.89, .21, edge, .26)
    for x in (-9.46, -5.51, -2.14, 2.14, 5.51, 9.46):
        trim(x, 5.44, .18, 11.79, iron, .35)
        if m.detail:
            trim(x, 5.49, .068, 11.69, edge, .39)
    trim(0, 17.23, 20.52, .5, stone, .43)
    trim(0, 17.73, 20.52, .135, cream, .53)

    # White brick shaft with broad outer piers, paired and triple windows.
    face(0, 17.865, 2*W, 30.635, ivory, .06)
    for i in range(8):
        z = 18.08+i*3.71
        for x in (-8.03, 8.03):
            sash(x, z, 1.74, 2.58, 1, 1.32)
        if i == 7:
            sash(0, z, 11.42, 2.54, 8, 1.84)
        else:
            for x in (-4.18, 4.18):
                sash(x, z, 3.03, 2.65, 2, 1.96)
            sash(0, z, 4.69, 2.65, 3, 1.96)
            if m.detail:
                for x in (-2.5, 2.5):
                    trim(x, z, .22, 2.65, cream, .245)
                    trim(x, z+2.36, .29, .13, stone, .29)
        if m.detail:
            trim(0, z+2.67, 11.54, .11, stone, .195)
    for side in (-1, 1):
        trim(5.97*side, 17.865, .43, 29.47, cream, .32)
        if m.detail:
            for i in range(23):
                trim(5.97*side, 18.58+i*1.1, .16, .17, stone, .425)
        for u in (6.5, 9.62):
            x = side*u
            for z in (41.35, 45.14):
                trim(x, z, 1.04, 1.84, stone, .35)
                trim(x, z+1.58, 1.19, .36, cream, .61)
                if m.detail:
                    trim(x, z+.15, .77, 1.21, edge, .382)
                    for off, size in [(-.33, .25), (0, .53), (.33, .25)]:
                        trim(x+off, z+.69, size, .56, stone, .51)
                    trim(x, z+.29, .55, .45, cream, .55)
        trim(side*8.12, 47.91, 4.17, .59, iron, .55)
    trim(0, 43.45, 20.51, .22, edge, .63)
    trim(0, 46.83, 11.7, .23, cream, .48)
    # Shallow broken-slope pediment and dark coping.
    for l, r, a, b in [(-6.05, -1.16, 48.07, 49.06),
                        (-1.16, 1.16, 49.06, 49.06), (1.16, 6.05, 49.06, 48.07)]:
        m.quad((l, -D-.27, 47.06), (r, -D-.27, 47.06),
               (r, -D-.27, b), (l, -D-.27, a), ivory)
        m.beam((l, -D-.27, a), (r, -D-.27, b), .235, iron, 6)
        if m.detail:
            m.beam((l, -D-.28, a-.28), (r, -D-.28, b-.28), .084, edge, 5)

    for i in range(11):
        z = 5.88+i*3.77
        for j in range(9):
            s = W+(j-4)*2.22
            back.panel(s, z, 1.58, 2.55, iron, .045)
            back.panel(s, z+.1, 1.39, 2.35, room_window("586572", *back.pt(s, z)), .08)
            if m.detail:
                back.panel(s, z+1.3, 1.47, .095, iron, .11)
                back.box(s, z-.09, 1.76, .32, .12, stone, .06)
    rooftop(m)


def rooftop(m):
    # Four raised perimeter structures, registered to the footprint edges.
    for ring, h in [
        ([(6.26,-8.96),(W,-8.96),(W,.69),(7.37,.69),(7.37,-2.65),(6.26,-2.65)], 51.2),
        ([(-W,-7.97),(-6.37,-7.97),(-6.37,-4.53),(-7.51,-4.53),(-7.51,-2.67),(-W,-2.67)], 51.5),
        ([(6.55,4.69),(W,4.69),(W,D),(6.55,D)], 51.8),
        ([(-W,4.6),(-10,4.23),(-6.55,4.23),(-6.55,12.68),(-7.18,D),(-W,D)], 51.9)]:
        m.prism(ring, 48.5, h, "998777", cap="dfd8c9")
    for x, y, w, d in [(0,D-.12,13,.24), (-W+.13,.84,.26,7.02),
                       (W-.13,2.69,.26,3.96), (0,-D+.14,20.49,.28)]:
        m.box(x, y, 48.5, w, d, .46, stone)
    for x in (-8.28, 8.28):
        m.box(x, -11, 48.5, 3.66, 3.3, .45, stone)
        m.box(x, -11, 48.95, 3.16, 2.95, .81, slate)
        if m.detail:
            for i in range(6):
                m.box(x, -12.2+i*.48, 49.76, 3.04, .08, .06, edge)
    # Glazed roof lantern and ribs
    m.box(.42, 1, 48.5, 6.38, 6.45, .42, slate)
    m.prism([(-2.52,-1.96),(3.36,-1.96),(3.36,3.96),(-2.52,3.96)],
            48.92, 49.95, glass("789298"), roof=[(-1.82,.84),(2.66,.84),(2.66,1.16),(-1.82,1.16)])
    m.box(.42, 1, 49.95, 4.69, .37, .11, slate)
    if m.detail:
        for i in range(-3, 4):
            for side in (-1, 1):
                m.beam((.42+i*.7, 1+side*2.96, 48.95),
                       (.42+i*.7, 1+side*.16, 50), .055, slate, 4)
    for i in range(5):
        x = (i-2)*2.38
        y = 10.57+(i%2)*.98
        m.box(x, y, 48.5, 2, 2.83, 1.09, "dad8cc")
        for dy in (-.65, .65):
            m.column(x, y+dy, 49.59, .56, .1, slate, 8)
            if m.detail:
                m.column(x, y+dy, 49.69, .21, .08, edge, 6)
    # West water tank on steel trestle
    x, y = -5.04, .38
    for dx in (-1.36, 1.36):
        for dy in (-1.36, 1.36):
            m.box(x+dx, y+dy, 48.5, .24, .24, 3.58, iron)
            if m.detail:
                m.beam((x+dx,y+dy,48.55), (x-dx,y+dy,52.05), .074, iron)
    m.box(x, y, 52.08, 3.84, 3.84, .29, slate)
    n = 16 if m.detail else 10
    m.column(x, y, 52.37, 1.89, 3.58, "ab7953", n)
    for z in (52.38, 53.28, 54.49, 55.76):
        m.column(x, y, z, 1.94, .096, iron, n)
    m.column(x, y, 55.95, 1.91, .86, "c7a784", n, upper=.12)
