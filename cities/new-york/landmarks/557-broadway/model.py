"""Scholastic's through-block infill. Local +X faces Broadway."""
from art import metal, glass, room_window

PLACE = dict(name="Scholastic Building · 557 Broadway", group="building",
             at=[-73.99849953, 40.72409384], angle=-33.32247,
             view=[23, .69, 24, 19.85, 43, -49], replace=[[0, 0, 2, .8]])

red = metal("a33439")
edge = metal("d35348")
sage = metal("919779")
frame = metal("646e60")
stone = "55565a"
deck = "a39e90"
iron = metal("494b4b")
bays = [-3.71, .69, 5.09]
posts = [-5.91, -1.51, 2.89, 7.29]
levels = [0, 5.18, 10.17, 14, 17.83, 21.66, 25.49, 29.32, 33.15, 36.98, 40.81]


def elevation(m, front):
    sign = 1 if front else -1
    line = 28.713 if front else -31.379

    # Depth is measured inward from the outer steelwork.
    def bar(y, z, width, height, depth, inset, paint):
        m.box(line-sign*inset, y, z, depth, width, height, paint)

    for y in (-6.86, 8.245):
        bar(y, 0, .65, 43.02, 1.54, .78, stone)
        if m.detail:
            for i in range(1, 54):
                bar(y, i*.79, .61, .036, .06, .005, "797879")

    for i, (z, high) in enumerate(zip(levels, levels[1:])):
        for y in bays:
            sill = z+.12
            h = high-z-(1.04 if i == 1 else .89)
            x = line-sign*1.19
            paint = room_window("425863" if i%3 else "354852", x, y, sill)
            if m.detail:
                bar(y, sill, 4.32, h, .21, 1.19, paint)
            else:
                px = line-sign*1.085
                lo, hi = y-sign*2.16, y+sign*2.16
                m.quad((px,lo,sill), (px,hi,sill), (px,hi,sill+h), (px,lo,sill+h), paint)
            if m.detail:
                for k in (-1, 0, 1):
                    bar(y+k*1.04, sill, .068, h, .18, 1.025, frame)
                bar(y, sill+h*(.76 if i == 0 else .5), 4.21, .076, .22, .99, sage)
            if i == 0:
                bar(y, 0, 4.26, .19, .32, 1.01, iron)
                if not front and y == .69:
                    for dy in (-.93, .93):
                        bar(y+dy, .16, .12, 3.16, .28, .91, iron)
                    bar(y, 3.23, 2.04, .15, .29, .91, iron)
            if i%2 == 0:
                bar(y, high-.79, 4.28, .91, .44, 1.06, sage)
                if m.detail:
                    bar(y, high-.78, 4.23, .09, .24, .79, frame)

    for i in (2, 4, 6, 8, 9, 10):
        if not front and i == 9:
            continue
        high = levels[i]
        size = 1.06 if i == 2 else .86
        bar(.69, high-size, 14.47, size, 1.36, .69, red)
        if m.detail:
            for z in (high-size, high-.095):
                bar(.69, z, 14.45, .095, .28, .015, edge)
            for y in posts:
                for dy in (-.32, .32):
                    for z in (high-.24, high-size+.19):
                        bar(y+dy, z, .075, .075, .09, .005, "71292e")

    if front:
        for y in posts:
            m.column(line-.68, y, 0, .61, .78, iron, 12)
            m.column(line-.68, y, .78, .56, 39.3, "f4e8d2", 16 if m.detail else 8)
        for y in bays:
            m.column(line-.68, y, 36.96, .38,
                     3.06, "f4e8d2", 12 if m.detail else 8)
    else:
        # Built-up steel bents with flared shoulders and paired stiffeners.
        for y in posts:
            for j in range(0, 10, 2):
                low, high = levels[j], levels[j+2]-.75
                def section(r):
                    return [(line+.11, y-r), (line+1.33, y-r),
                            (line+1.33, y+r), (line+.11, y+r)]
                m.prism(section(.23), low, high, red, roof=section(.61), cap=False)
                bar(y, low, .115, high-low, .28, .04, edge)
                for side in (-1, 1):
                    m.beam((line+.11, y+side*.22, low),
                           (line+.11, y+side*.61, high), .085, edge, 4)
                    m.beam((line+.18, y+side*.49, high-.63),
                           (line+.18, y+side*1.18, high+.06), .16, red, 5)
                if m.detail:
                    for k in (1, 2):
                        bar(y, low+(high-low)*k/3, .46+.25*k, .095, .19, .09, edge)

    bar(.69, 40.81, 14.46, 2.07, 1.39, .70, red)
    for z in (41.76, 42.76):
        bar(.69, z, 14.49, .135, .54, -.06, edge)
    for y in bays:
        z = 3.65 if front else 5.07
        bar(y, z, 3.63, .16, 2.58, -.09, glass("7f9994"))
        bar(y, z-.13, 3.74, .32, .18, -1.39, frame)
        if front:
            bar(y, z-.12, 2.32, .30, .09, -1.5, "292a2b")
        for dy in (-1.19, 1.19):
            m.beam((line+sign*1.31, y+dy, z+.06),
                   (line-sign*.99, y+dy, 4.86 if front else 9.26), .053, sage, 6)
            if m.detail:
                bar(y+dy, z-.085, .085, .2, 2.54, -.13, iron)


def roof(m):
    # CityGML screen encloses a lower open well.
    x, y = 13.71, 1.78
    for s in (-1, 1):
        m.box(x+s*4.77, y, 42.7, .30, 9.56, 5.8, "878378")
        m.box(x, y+s*4.63, 42.7, 9.54, .30, 5.8, "878378")
        if m.detail:
            for i in range(7):
                m.box(x, y+s*4.78, 44+i*.56, 9.37, .12, .14, iron)
    m.box(x, y, 42.76, 8.34, 4.5, 3.88, iron)
    for dx in (-2, 2):
        m.column(x+dx, y, 46.6, 1.86, .38, "b7b8aa", 16)
        m.column(x+dx, y, 46.98, 1.61, .05, iron, 16)
        if m.detail:
            for a in (.62, 2.19):
                m.box(x+dx, y, 47.02, 3.25, .31, .12, "a7ada7", angle=a)
            m.column(x+dx, y, 47.11, .35, .17, "818582", 10)
    for x,y,w,d,h in [(-26.36,6.17,4.34,4.72,45.9), (1.55,6.68,5.84,3.68,45.7)]:
        m.box(x, y, 42.65, w, d, h-42.78, "797873")
        m.box(x, y, h-.13, w+.05, d+.05, .13, "cbc8b9")
        if m.detail:
            for j in range(5):
                m.box(x, y-d/2, 43.34+j*.24, w*.53, .17, .125, iron)
    for x in (-17, -9, 3):
        m.box(x, -4.5, 42.76, 5, 1.42, .65, "848a87", top="bfbfb1")
    if m.detail:
        m.box(-6, -4.5, 42.79, 26, .63, .36, "767871")
        for x in (-21, -16, -11, -6, -1, 4, 23):
            m.column(x, -2.83, 42.81, .27, .67, iron, 8)


def build(m):
    # Recess only the glazing. Stone jambs extend out to each street line.
    ring = [(-30.12,-7.205), (27.45,-7.192), (27.45,8.5816),
            (-1.405,8.581), (-1.427,2.258), (-2.865,.502),
            (-11.072,.531), (-12.762,2.440), (-12.752,5.524),
            (-24.158,5.565), (-24.147,8.58), (-30.12,8.58)]
    m.prism(ring, 0, 42.9, "807872", cap=deck)
    for front in (True, False):
        elevation(m, front)
    for a,b in zip(ring[5:10], ring[6:11]):
        wall = m.wall(a,b)
        for j in range(1,10):
            for k in range(int(wall.length/2.5)):
                u = 1.35+k*2.5
                z = levels[j]+.43
                wall.panel(u,z,1.57,2.3,room_window("415059", *wall.pt(u,z)), .08)
                if m.detail:
                    wall.box(u,z-.1,1.78,.43,.15,stone)
    roof(m)
