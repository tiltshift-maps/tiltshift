"""The Clement Clarke. Local +Y faces West 22nd, +X is the lobby end."""
from art import brick, glass, metal, room_window, ashlar

PLACE = dict(name="The Clement Clarke", group="building",
             at=[-73.99506065, 40.74275284], angle=-29.12,
             replace=[[0, 0, 4, 4]], view=[0, 9, 23, 19.14, 31, -139])

X, Y = 9.359, 13.34
STONE = ashlar("d6cec0")
IVORY = "f1e5cb"
IRON = metal("403e40")
SHADOW = "393638"
BAYS = (3.46, X, 2*X-3.46)


def shop(m, w):
    # Large openings have different opaque infills around the two entrances.
    for i, s in enumerate(BAYS):
        w.panel(s, .05, 4.56, 7.25, IRON)
        for j, dx in enumerate((-1.45, 0, 1.45)):
            w.panel(s+dx, 5.17, 1.34, 1.96,
                    room_window("719099", *w.pt(s+dx, 5.17)), .074)
        for j, (dx, width) in enumerate(((-1.61, 1.13), (0, 1.91), (1.61, 1.13))):
            tint = (("313034", "534d4b", glass("51707b")),
                    (glass("486371"), glass("365561"), glass("567782")),
                    (glass("577581"), "97948e", "372f2b"))[i][j]
            w.panel(s+dx, .12, width, 3.76, tint, .073)
            w.panel(s+dx, 3.98, width, 1.03,
                    "aaa9a2" if i+j in (2, 3) else "514a47", .073)
            if m.detail:
                w.panel(s+dx, 2.69, width, .08, IRON, .11)
        if m.detail:
            w.box(s, 5, 4.62, .23, .13, IRON, .08)
    for s in (2.69, X):
        w.box(s, 0, 2.14, .27, 2.77, IRON, .09)
        for sign in (-1, 1):
            w.panel(s+sign*.49, .13, .9, 2.49, glass("304956"), .25)
            if m.detail:
                w.box(s+sign*.12, .81, .05, .11, 1.04, "bcae97", .285)
    w.box(2.69, 2.81, 2.87, 1.84, .35, IRON, .86)
    w.box(2.69, 3.16, 2.55, .36, 1.83, "514945", .13)
    w.box(X, 8.01, 2*X, .43, .19, "c2b6a5", .16)


def diamond(m, w, s, z, a, b, color, out):
    m.quad(w.pt(s-a, z, out), w.pt(s, z-b, out),
           w.pt(s+a, z, out), w.pt(s, z+b, out), color)


def lofts(m, w):
    for s in (.78, 6.41, 12.31, 17.94):
        w.box(s, 8.2, 1.35, .27, .81, STONE, .075)
        for side in (-1, 1):
            w.panel(s+side*.31, 33.75, .23, 2.49, IVORY)
        diamond(m, w, s, 36.12, .55, .62, IVORY, .065)
        diamond(m, w, s, 36.12, .25, .25, "a08c77", .101)
    for s in BAYS:
        for floor in range(10):
            z = 8.31 + floor*3.61
            upper = floor >= 8
            arched = floor == 9
            width = 1.13 if upper else 1.28
            h = 2.86 if arched else 2.23 if floor == 7 else 2.49
            for j in (-1, 0, 1):
                c = s+j*1.57
                pane = room_window(("688292", "7794a1", "547283")[(floor+j+int(s))%3],
                                   *w.pt(c, z))
                draw = w.arch if arched else w.panel
                draw(c, z, width+.15, h+.1, SHADOW, .04)
                draw(c, z+.08, width, h-.06, pane, .08)
                w.panel(c, z+1.19, width, .082, IRON, .115)
                if arched:
                    w.panel(c, z+2.12, width, .09, IRON, .115)
                if m.detail:
                    w.box(c, z-.055, width+.23, .235, .11, "ac9982", .09)
                    if floor == 7:
                        w.box(c, z+h+.1, width+.14, .22, .13, "927b64", .08)
            if floor < 7:
                w.panel(s, z+2.8, 4.55, .58, "e7d8be")
                for j in range(-2, 3):
                    diamond(m, w, s+j*.9, z+3.09, .32, .22, "937c64", .078)
                    if m.detail:
                        diamond(m, w, s+j*.9, z+3.09, .155, .105, IVORY, .119)
                        for side in (-1, 1):
                            w.panel(s+j*.9+side*.386, z+2.82, .055, .54, "967f69", .076)
                if m.detail:
                    w.box(s, z+2.62, 4.69, .175, .095, "90785e", .065)
            elif floor == 8:
                for j in (-1, 0, 1):
                    w.panel(s+j*1.57, z+2.72, 1.15, .67, IVORY)
                    diamond(m, w, s+j*1.57, z+3.05, .39, .22, "ae967c", .08)
        for j in (-1, 1):
            w.box(s+j*.785, 37.06, .31, .24, 6.35, IVORY, .085)
            w.box(s+j*.785, 43.41, .43, .32, .22, STONE, .11)
        w.box(s, 36.94, 4.76, .27, .15, STONE, .09)
    for z, d, h, paint in ((44.45, .39, .24, STONE), (44.69, .54, .25, IRON),
                            (44.94, .39, .83, metal("564f4a")),
                            (45.77, 1.24, .35, IRON), (46.12, 1.39, .17, metal("79726a"))):
        w.box(X, z, 2*X, d, h, paint, d/2-.04)
    for c in BAYS:
        for off in (-2.43, -1.2, 0, 1.2, 2.43):
            w.box(c+off, 44.87, .21, .78, .91, "70665d", .42)
            if m.detail:
                w.box(c+off, 45.39, .32, 1.13, .34, IRON, .55)
    if m.detail:
        for i in range(72):
            w.box((i+.5)*2*X/72, 44.55, .12, .48, .17, "8f8172", .23)


def roof(m):
    # Rectify the two CityGML tiers to the same building grid as the party walls.
    core = [(3.22,7.36),(-1.56,7.36),(-1.56,6.33),(-2.91,6.33),
            (-2.91,.36),(-.42,.36),(-.42,-.38),(-3.12,-.38),
            (-3.12,-1.5),(-3.93,-1.5),(-3.93,-5.98),(-.08,-5.98),
            (-.08,-2.47),(1.62,-2.47),(1.62,-5.25),(5.12,-5.25),
            (5.12,-.15),(7.07,-.15),(7.07,-2.64),(X,-2.64),
            (X,5.44),(5.15,5.44),(5.15,6.5),(3.22,6.5)]
    m.prism(core, 47.4, 50.53, brick("8f7c6c"), "716f6b")
    for sign in (-1, 1):
        m.box(0, sign*(Y-.13), 47.4, 2*X, .26, .7, "ab917c")
        m.box(sign*(X-.13), 0, 47.4, .26, 2*Y-.52, .7, "ab917c")
    for x,y in ((-2,-3.7),(3.36,-2.63),(1,4.55)):
        m.box(x,y,50.53,2.61,3.39,.59,metal("b2b1a9"))
        m.box(x,y,51.12,2.14,2.95,.03,glass("40515a"),bottom=False)
        for j in (-1,1):
            m.box(x,y,51.15,.09,3.51,.05,"ccc6ba",angle=.61*j)
    for x,y in ((-7,1), (7.86,-5.1), (-6.2,9.7), (5.7,9.85), (-1.9,-10.85)):
        m.box(x,y,47.4,1.4,2.37,.58,"8c8174")
        m.box(x,y,47.98,1.27,2.22,.25,"b6aba0")
        if m.detail:
            for n in (-.55,.55):
                m.column(x,y+n,48.23,.43,.1,IRON,10)
    for x,y in ((-8.3,-7.4),(-4.95,-9.9),(7.88,8),(-3.8,10.3)):
        m.box(x,y,47.4,.76,4.05,.48,"866854")
        m.box(x,y,47.88,.68,3.96,.41,"707247")


def build(m):
    m.box(0,0,0,2*X,2*Y,8.2,STONE,top=False)
    m.box(0,0,8.2,2*X,2*Y,39.2,brick("a58d77"),top="d4c7b3",bottom=False)
    front = m.wall((X,Y),(-X,Y))
    shop(m,front)
    lofts(m,front)
    rear = m.wall((-X,-Y),(X,-Y))
    east = m.wall((X,-Y),(X,Y))
    for i in range(11):
        z = 4.95 + i*3.57
        for w, centers in ((rear, (1.3,2.84,5.1,6.65,8.91,10.45)),
                           (east, (22.57,24.65) if i>=7 else ())):
            for c in centers:
                w.panel(c,z,1.27,2.31,SHADOW)
                w.panel(c,z+.08,1.09,2.14,room_window("597381", *w.pt(c,z)),.074)
                if m.detail:
                    w.panel(c,z+1.19,1.12,.09,IRON,.11)
                    w.box(c,z-.08,1.39,.21,.11,"c2ac93",.065)
    roof(m)
