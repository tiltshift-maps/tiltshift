from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="12 West 27th Street", group="building",
             at=[-73.98936384, 40.74451149], angle=-29,
             replace=[[0, 0, 1, 1]], view=[0, 5, 40, 18.72, 47, -129])

# East along the block is +x. Follow the built face of No. 18 on the west.
PLAN = [(-7.36, -15.76), (-5.174, -15.759), (-5.175, -10.411),
        (-.472, -10.41), (-.471, -15.678), (7.038, -15.676),
        (7.032, 14.189), (-7.372, 14.185)]


def build(m):
    stone = ashlar("e0ceb2")
    clay = "efdcbc"
    shade = "b39877"
    iron = metal("54626a")
    dark = "323940"
    side = brick("a17a64")
    roof = "aaa69e"
    m.prism(PLAN, 0, 73, side, cap=roof)
    front = m.wall(PLAN[6], PLAN[7])
    mid = front.length / 2

    def plate(x, z, width, height, paint, depth):
        assert min(width, height, depth) > 0
        front.panel(mid+x, z, width, height, paint, depth)

    def relief(x, z, width, height, paint, reach):
        assert min(width, height, reach) > 0
        front.box(mid+x, z, width, reach+.06, height, paint, (reach-.06)/2)

    def pane(x, z, width, height, color, depth):
        paint = room_window(color, *front.pt(mid+x, z))
        plate(x, z, width, height, paint, depth)

    # Showroom, freight door and lobby. Two stacked iron galleries above.
    plate(0, 0, 14.38, 14.55, stone, .04)
    plate(0, .06, 11.8, 13.1, dark, .09)
    for i in range(8):
        x = (i-3.5)*1.46
        pane(x, .2, 1.39, 4.78, "577584" if i != 6 else "39474d", .14)
        if m.detail:
            plate(x, 3.57, 1.4, .105, iron, .19)
            if i in (0, 7):
                relief(x, .18, .075, 3.39, iron, .23)
                relief(x, 2.7, 1.42, .12, iron, .24)
    for x in (2.92, 4.38):
        relief(x, 0, .16, 5.05, iron, .26)
    for z in (5.05, 9.12):
        relief(0, z, 11.94, .78, iron, .28)
        for x in (-3.9, 0, 3.9):
            pane(x, z+.84, 3.68, 3.12, "75909a", .145)
            for shift in (-.87, .87):
                relief(x+shift, z+.8, .095, 3.2, iron, .21)
            if m.detail:
                plate(x, z+.12, 3.68, .53, dark, .315)
                for k in range(-5, 6):
                    s = mid+x+k*.316
                    m.quad(*(front.pt(s+u, z+.38+v, .35) for u,v in
                             ((-.117, 0), (0, -.25), (.117, 0), (0, .25))), "9faeb0")
        for x in (-1.95, 1.95):
            relief(x, z+.79, .19, 3.23, iron, .32)

    # Seven vertical files, darker recessed spandrels in the long middle run.
    plate(0, 14.55, 14.38, 58.45, stone, .04)
    plate(0, 18.35, 11.76, 42.62, dark, .085)
    for j in range(15):
        z = 14.55 + 3.87*j
        crown = j >= 12
        light = crown or j == 0
        for i in range(7):
            x = (i-3)*1.66
            w = 1.29 if light else 1.42
            sill = z+.38
            pane(x, sill, w, 2.64, ("496374", "597487", "425a6c")[(i+j*2)%3], .14)
            if j in (11, 14):
                for sign in (-1, 1):
                    m.tri(*(front.pt(mid+x+sign*u, sill+v, .19)
                            for u,v in ((0, 2.65), (w/2, 2.34), (w/2, 2.65))), clay)
            if m.detail:
                plate(x, sill+1.16, w+.03, .09, dark, .207)
                relief(x, sill-.1, w+.13, .105, shade if light else iron, .26)
                if 1 <= j <= 10:
                    plate(x, z+3.14, 1.44, .83, shade, .15)
                    plate(x, z+3.26, 1.25, .58, "7d7062", .2)
                    for dx in (-.44, 0, .44):
                        plate(x+dx, z+3.32, .097, .46, "c4af90", .25)
        if not light:
            relief(0, z+3, 11.71, .13, iron, .27)
    for i in range(6):
        x = (i-2.5)*1.66
        relief(x, 14.65, .26, 3.55, clay, .29)
        relief(x, 18.41, .19, 42.48, shade, .32)
        relief(x, 61.1, .32, 11.38, clay, .46)
        if m.detail:
            relief(x, 18.5, .095, 42.3, "d4be9e", .39)
            m.column(*front.xy(mid+x, .45), 61.54, .16, 10.52, clay, 8)
    for x in (-6.48, 6.48):
        relief(x, 14.5, 1.22, 59.4, stone, .39)
        relief(x, 14.68, .68, 59.5, clay, .51)
        for z in (14.1, 18.32, 61, 72.7):
            relief(x, z-.38, .91, .52, shade, .64)
            relief(x, z+.14, 1.16, .32, clay, .73)
        if m.detail:
            for dx in (-.2, .2):
                relief(x+dx, 18.85, .099, 41.64, stone, .6)
            m.column(*front.xy(mid+x, .33), 73.94, .44, .69, clay, 8, upper=.24)
    for z in (14.27, 18.2, 60.85, 72.46):
        relief(0, z, 14.32, .23, shade, .57)
        relief(0, z+.23, 14.36, .15, clay, .68)
    relief(0, 61.29, 11.96, .63, shade, .53)
    # Pitched coping above a deep bracketed frieze.
    for i in range(-10, 11):
        x = i*.56
        relief(x, 72.07, .23, .38, clay, .54)
        if m.detail:
            relief(x, 61.36, .18, .49, clay, .61)
    for sign in (-1, 1):
        a, b = sorted((mid, mid+6.15*sign))
        r = [front.xy(a, .34), front.xy(b, .34), front.xy(b, -.19), front.xy(a, -.19)]
        m.prism(r, 72.94, 73.73, stone)
        m.tri(front.pt(a,73.73,.34), front.pt(b,73.73,.34), front.pt(mid,74.51,.34), clay)
        m.tri(front.pt(b,73.73,-.19), front.pt(a,73.73,-.19), front.pt(mid,74.51,-.19), shade)
        def ridge(s, out):
            return front.pt(s, 74.51 if s == mid else 73.73, out)
        m.quad(ridge(a,.34), ridge(b,.34), ridge(b,-.19), ridge(a,-.19), clay)

    # Plain west wall. East lights clear the adjoining stepped commercial roofs.
    for edge, bays, width in ((5, 11, 1.29), (4, 3, 1.37), (2, 2, 1.15), (0, 1, 1.05)):
        wall = m.wall(PLAN[edge], PLAN[edge+1])
        for i in range(bays):
            s = (i+.5)*wall.length/bays
            low = (50 if s < 17 else 46 if s < 23.8 else 25) if edge == 5 else 9
            for j in range(15):
                z = 15.04+3.87*j
                if z < low:
                    continue
                wall.panel(s, z, width, 2.32, room_window("435865", *wall.pt(s,z)), .065)
                if m.detail:
                    wall.panel(s, z+1.24, width, .089, dark, .12)
                    wall.panel(s, z-.15, width+.21, .15, shade, .11)

    # Re-register the CityGML faces to the footprint, retaining the west recess.
    m.prism([(-7.36,-6.27), (-3.35,-6.27), (-3.35,-.13), (-5.34,-.13),
             (-5.34,3.55), (-3.42,3.55), (-3.42,10), (-7.36,10)], 73, 77.5, side, cap=roof)
    m.box(3.04, -.95, 73, 7.98, 10.62, 3.7, side, top="96938c", bottom=False)
    m.box(3.95, -.82, 76.7, 6.16, 6.34, 4.6, brick("967362"), top="dcd5c4", bottom=False)
    m.box(-6.27, -13.08, 73, 2.17, 5.33, 2.9, side, top=roof, bottom=False)
    m.box(-6.68, 9.08, 77.5, 1, 1.17, 2.59, side, bottom=False)
    m.box(-6.68, 9.08, 80.09, 1.15, 1.32, .2, dark, bottom=False)
    for y in (-3.45, 6.94):
        m.box(-5.4, y, 77.5, 3.13, 4.4, .65, iron, top="d4d1c3", bottom=False)
        if m.detail:
            for i in range(10):
                m.box(-5.44, y+(i-4.5)*.38, 78.15, 2.36, .13, .08, iron, bottom=False)
    if m.detail:
        for y in (-13.85, -12.28):
            m.box(-6.25, y, 75.9, 1.36, 1.24, .56, iron, bottom=False)
            m.column(-6.25, y, 76.46, .46, .11, dark, 8)
