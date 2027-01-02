from art import brick, glass, metal, room_window

PLACE = dict(name="471 Broadway", at=[-74.00064877, 40.72133859],
             group="building", angle=57.08725, replace=[[0, 0, 1, 1]],
             view=[0, -14, 10.6, 20.55, 60, -57.5], frame=320)

# Broadway is the low Y edge. Match 473's long side in two segments.
F = -16.284
PLAN = [(-3.9295, F), (3.9327, F), (3.9265, 9.319), (3.932, 16.29),
        (-3.9215, 16.2585), (-3.9292, -15.0465)]
stone = "996f60"
edge = "75493e"
lip = "b37c64"
iron = metal("303237")
oxide = metal("a74e3d")


def build(m):
    m.prism(PLAN, 0, 20.12, brick("93604a"), cap="69554d")
    front = m.wall((0, F), (4, F))
    front.panel(0, 4.6, 7.85, 15.5, stone, .022)
    rear = m.wall((0, 16.274), (-4, 16.258))
    for i, (z, h) in enumerate([(5.23, 3), (9.24, 2.57), (12.87, 2.18), (16.15, 1.99)]):
        for x in (-2.51, 0, 2.51):
            front.panel(x, z, 1.36, h, "493334", .05)
            pane = room_window("789093", x, F, z)
            front.panel(x, z+.08, 1.18, h-.23, pane, .082)
            front.box(x, z+h*.48, 1.24, .115, .073, edge, .063)
            front.panel(x, z+.06, .069, h-.2, edge, .106)
            if m.detail:
                for k in (.24, .72):
                    front.panel(x, z+h*k, 1.18, .032, "493738", .096)
                for s in (-.64, .64):
                    front.box(x+s, z, .07, .155, h, edge, .056)
                front.box(x, z-.06, 1.43, .23, .105, "b28c79", .08)
            if i >= 2:
                rear.panel(x, z, 1.34, h, "433b36")
                rear.panel(x, z+.09, 1.14, h-.2, room_window("62787b", *rear.pt(x,z)), .07)
                rear.panel(x, z+h*.5, 1.18, .07, "352d29", .1)
                rear.box(x, z-.09, 1.5, .24, .12, "bc9983", .07)
        if m.detail and i in (0, 2):
            front.box(-2.79, z+.06, .64, .52, .42, "cdc4af", .23)
            front.panel(-2.79, z+.11, .54, .32, "514e49", .51)
        landing(m, front, z, (5.23, 9.24, 12.87)[i-1] if i else None)

    storefront(m, front)
    # Two bracket courses, the larger under the deep copper-brown crown.
    for z, depth, count in [(4.82, .36, 15), (19.78, .62, 12)]:
        front.box(0, z, 7.81, depth+.06, .19, edge, depth/2)
        front.box(0, z+.19, 7.84, depth+.15, .13, lip, depth/2+.03)
        for j in range(count):
            x = (j-(count-1)/2)*7.15/(count-1)
            front.box(x, z-.275, .194, depth, .28, edge, depth/2-.018)
            if m.detail:
                front.box(x, z-.18, .23, depth+.025, .09, lip, depth/2)
    front.box(0, 18.87, 7.27, .24, .44, edge, .08)
    if m.detail:
        for j in range(29):
            front.box((j-14)*.245, 18.99, .145, .11, .19, lip, .208)
        for z in (18.86, 19.27, 19.87):
            front.box(0, z, 7.38, .32 if z < 19.8 else .8, .065, "bb8569",
                      .13 if z < 19.8 else .34)
    roof(m)


def storefront(m, w):
    w.box(0, .01, 7.84, .14, 4.52, iron, .055)
    for x, width, bottom in [(-2.43, 2.12, .39), (0, 1.92, .08), (2.43, 2.11, .07)]:
        w.panel(x, bottom, width, 3.83-bottom, glass("4c676c"), .16)
        w.box(x, 2.69, width, .105, .084, iron, .18)
        w.box(x, 2.77 if x < 0 else bottom, .075, .113,
              1.08 if x < 0 else 3.76-bottom, iron, .19)
        if m.detail and x >= 0:
            for dx in (-.12, .12):
                w.box(x+dx, .88, .04, .15, .48, metal("bf9860"), .23)
            w.box(x, .06, width, .165, .14, iron, .2)
    for x in (-3.69, -1.17, 1.17, 3.69):
        width = .36 if abs(x)>3 else .22
        w.box(x, 0, width, .27, 3.96, iron, .135)
        w.box(x, .02, width+.073, .34, .34, metal("48474a"), .17)
        w.box(x, 3.71, width+.09, .37, .2, metal("48474a"), .17)
        if m.detail:
            w.panel(x, .45, width*.55, 3.1, "494749", .29)
            for z in (.58, 3.32):
                w.box(x, z, width*.66, .09, .112, metal("686265"), .277)
    w.box(0, 3.92, 7.79, .27, .63, iron, .11)


def landing(m, w, z, below):
    w.box(0, z-.105, 2.26, 1.08, .105, oxide, .53)
    w.box(0, z+.867, 2.27, .057, .058, oxide, 1.047)
    n = 14 if m.detail else 4
    for j in range(n+1):
        w.box(2.2*(j/n-.5), z-.02, .037, .041, .91, oxide, 1.047)
    for s in (-1.1, 1.1):
        w.box(s, z+.863, .054, 1.11, .056, oxide, .52)
        w.box(s, z, .05, .05, .89, oxide, .07)
        if m.detail:
            m.beam(w.pt(s, z-.56), w.pt(s, z-.06, .92), .043, oxide, 4)
    if below:
        for d in (.36, .94):
            m.beam(w.pt(-.45, below-.04, d), w.pt(.94, z-.02, d), .06, oxide, 4)
        if m.detail:
            for k in range(1, 13):
                w.box(-.45+1.39*k/13, below+(z-below)*k/13, .16, .62, .04, oxide, .65)
    elif m.detail:
        for x in (-1.02, -.56):
            w.box(x, 3.48, .044, .053, 2.64, oxide, 1.078)
        for k in range(8):
            w.box(-.79, 3.49+.31*k, .48, .042, .036, oxide, 1.08)


def roof(m):
    for x in (-3.8, 3.8):
        m.box(x, 0, 20.11, .19, 32.46, .44, "896555")
    for y in (-16.14, 16.12):
        m.box(0, y, 20.1, 7.45, .18, .45, "896555")
    # Low curb with a gabled glazed lantern and cross ribs.
    m.box(0, -1, 20.1, 2.26, 5.2, .29, "b7afa0")
    for side in (-1, 1):
        a, b = 1.09*side, 0
        m.quad((a,-3.55,20.39), (a,1.55,20.39), (b,1.55,21.04),
               (b,-3.55,21.04), glass("668083"))
        for k in range(7 if m.detail else 3):
            y = -3.55 + k*5.1/(6 if m.detail else 2)
            m.beam((a,y,20.38), (b,y,21.04), .055, "d1d0bf", 4)
    for y in (-3.55, 1.55):
        m.tri((-1.09,y,20.39), (1.09,y,20.39), (0,y,21.04), glass("668083"))
    m.box(0, -1, 20.99, .11, 5.2, .1, "dad4bd")
    for x,y in [(2.46,-6), (2.46,-7.65), (2.46,-9.3), (-1,-12.6), (1.6,8)]:
        m.box(x,y,20.1, 1.04,1.32,.65, "bbb4a5")
        if m.detail:
            m.column(x,y,20.74,.39,.06, "565250", 10)
    for y in (-14,-6,4,13):
        m.column(-3.34,y,20.1,.15,.85, "827467", 8)
