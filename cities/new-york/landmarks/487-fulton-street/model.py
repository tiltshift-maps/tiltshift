from art import brick, glass, metal, window

# Fulton cuts obliquely across two almost north-running party walls.
A, B = (-3.39868, -8.60107), (2.26963, -11.87033)
C, D = (3.33226, 10.13841), (-2.48035, 10.41946)
plan = [A, B, C, D]
PLACE = dict(name="487 Fulton Street", at=[-73.98574789, 40.69104448],
             group="building", replace=[[0, 0, 1, 1]], buildingCut=[plan],
             view=[-.4, -9.6, 7.9, 21.25, 46, -7], frame=320)

silver = metal("b6c2cb")
steel = metal("69747d")
satin = metal("d7d9d6")
iron = metal("30363c")
masonry = brick("926453")


def build(m):
    f = m.wall(A, B)
    c = f.length/2
    m.prism(plan, 0, 14.12, masonry, cap="a39d94")
    # Two stacks of cladding with recessed joints above the shutter hood.
    f.panel(c, 0, f.length, 14.12, steel, .012)
    for i in range(6):
        z = 3.55 + 1.75*i
        for j in (-1, 1):
            f.box(c+j*c/2, z, c-.033, .066, 1.72, silver, .056)
    for sign in (-1, 1):
        f.box(c+sign*2.93, 0, .65, .09, 3.55, silver, .059)
        f.box(c+sign*2.58, 0, .105, .16, 3.36, iron, .09)
        if m.detail:
            f.box(c+sign*2.93, 0, .65, .13, .28, steel, .065)
            f.box(c+sign*3.22, 3.55, .065, .12, 10.52, satin, .065)

    # Paired glass doors under a clear transom, with one lit display.
    f.panel(c, 0, 5.07, 3.47, iron, .027)
    for j, pane in enumerate((glass("45606c"), glass("544e48"), window("9d8264"))):
        x = c+(j-1)*1.7
        sill = .36 if j != 1 else .08
        f.panel(x, sill, 1.61, 3.22-sill, pane, .065)
        if j != 1:
            f.box(x, 0, 1.66, .13, .36, silver, .08)
        if m.detail:
            f.box(x, sill, 1.61, .055, .047, satin, .088)
            if j != 1:
                f.panel(x, 2.89, 1.61, .31, glass("344452"), .077)
    # Display plinth and wall equipment visible behind the shop glass.
    if m.detail:
        f.panel(c+2.16, .39, .47, 2.5, "776c5c", .084)
        f.panel(c+2.13, 1.47, .25, .37, iron, .098)
        f.panel(c+2.13, 1.51, .2, .29, silver, .115)
        f.panel(c-1.49, .39, 1.12, .63, "826550", .084)
        f.panel(c-1.49, 1.02, 1.12, .07, satin, .094)
        f.panel(c-1.59, 1.09, .065, .18, iron, .092)
        f.panel(c-1.59, 1.26, .48, .3, iron, .098)
        for j in (-1, 1):
            f.panel(c+1.7*j, 2.73, 1.04, .045, satin, .09)
    for j in (-1, 1):
        f.box(c+j*.85, 0, .084, .132, 3.27, steel, .094)
        if m.detail:
            f.box(c+j*.095, .84, .034, .064, .82, satin, .165)
    f.box(c, .04, .035, .055, 2.58, iron, .093)
    f.box(c, 2.59, 1.63, .115, .12, satin, .10)
    f.box(c, 0, 1.64, .26, .06, steel, .134)
    f.box(c, 3.24, 5.51, .34, .34, steel, .19)
    f.box(c-.21, 3.36, 5.05, .29, .19, silver, .256)
    f.box(c+2.47, 3.24, .53, .43, .38, iron, .228)
    if m.detail:
        f.box(c, 3.19, 5.18, .16, .052, iron, .17)
        f.box(c+2.82, 1.25, .125, .08, .24, iron, .14)
        f.box(c+2.82, 1.38, .09, .04, .08, satin, .188)
        f.box(c, 2.73, .31, .06, .125, steel, .102)

    # Parapet returns stay on our side of both party lines.
    for w in m.walls(plan):
        w.box(w.length/2, 14.12, w.length-.12, .16, .22, steel, -.097)
        w.box(w.length/2, 14.34, w.length-.09, .19, .06, satin, -.098)
    f.box(c, 14.04, f.length, .29, .16, steel, .01)
    f.box(c, 14.2, f.length, .38, .10, satin, .014)

    west = m.wall(A, D)
    def roof(x, y, z, width, depth, height, paint):
        west.box(y, z, depth, width, height, paint, x)

    # North-west stair head and a long, pale two-section curb unit.
    roof(1.45, 17.47, 14.12, 2.87, 3.12, 4.03, masonry)
    roof(1.45, 17.47, 18.15, 2.89, 3.14, .11, steel)
    roof(1.45, 17.47, 18.26, 2.62, 2.84, .04, "625d58")
    roof(1.65, 15.89, 14.12, 1.03, .09, 2.26, iron)
    roof(1.65, 15.82, 14.17, .89, .06, 2.13, steel)
    roof(1.48, 15.8, 16.91, 1.34, .24, .66, iron)
    roof(2.29, 6.05, 14.12, 2.53, 6.13, .21, iron)
    roof(2.29, 6.05, 14.33, 2.19, 5.81, .86, silver)
    for y in (4.61, 7.49):
        roof(2.29, y, 15.19, 2.29, 2.82, .09, satin)
    roof(1.14, 13.45, 14.12, 1.36, 2.04, .48, steel)
    roof(1.14, 13.45, 14.6, 1.44, 2.12, .12, silver)
    for x,y in ((4.85, .15), (4.32, 11.76)):
        m.column(*west.xy(y,x), 14.12, .17, .52, steel, 8)
        m.column(*west.xy(y,x), 14.64, .25, .09, satin, 8)
    if m.detail:
        for i in range(5):
            roof(1.48, 15.66, 16.98+.113*i, 1.28, .07, .05, steel)
        for i in range(10):
            roof(3.41, 7.47, 14.42+i*.068, .065, 2.58, .035, steel)
        for x in (.5, 4.04):
            roof(x, 7.93, 14.125, .037, 15.22, .022, "877e76")
