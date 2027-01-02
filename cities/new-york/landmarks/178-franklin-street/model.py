from art import brick, glass, metal, room_window

PLACE = dict(name="178 Franklin Street", group="building",
             at=[-74.00933263, 40.71957047], angle=-6.90619,
             replace=[[0, 0, 3, 3]], view=[0, -9, 13.6, 20.26, 54, -6])

W, D = 4.9053, 12.232
red = brick("a64f40")
rust = brick("903f35")
stone = "d3bd9c"
iron = metal("382f2c")
cap = metal("989692")


def build(m):
    box = m.box
    box(0, 0, 0, 2*W, 2*D, 23.6, red, top="878482", bottom=False)
    front = m.wall((0, -D), (W, -D))
    back = m.wall((0, D), (-W, D))

    def trim(x, z, width, h, depth, color):
        front.box(x, z, width, depth, h, color, depth/2)

    # Tall end doorways and the wider glazed loading opening between.
    for x in (-3.28, 0, 3.28):
        w = 1.85 if x else 3.46
        h = 3.98 if x else 3.63
        trim(x, 0, w, h, .065, iron)
        for side in (-1, 1):
            cx = x+side*w/4
            front.panel(cx, .74 if x else .24, w/2-.13,
                        h-(1.65 if x else .92), glass("44545a"), .095)
            if m.detail and x:
                front.panel(cx, .15, .65, .46, "574236", .095)
                trim(x+side*.135, 1.05, .055, .52, .14, stone)
        front.panel(x, h-.58, w-.18, .46, glass("26343b"), .105)
        if x:
            for side in (-1, 1):
                trim(x+side*1.025, 0, .2, h, .17, stone)
            trim(x, h, 2.4, .16, .33, stone)
            trim(x, .01, w, .13, .25, "978577")
    for side in (-1, 1):
        for x, w in ((2, .52), (4.655, .5)):
            trim(side*x, 0, w, 1.27, .085, "988676")
    trim(0, 3.84, 2.99, 1.04, .105, "37533d")
    front.panel(0, 3.94, 2.77, .84, "e2dcca", .13)

    # Second floor has keyed stone lintels. The central lights remain
    # grouped beneath one soldier course throughout the loft floors.
    for level, z in enumerate((5.34, 9.17, 12.94, 16.68, 20.48)):
        h = (2.15, 2.52, 2.46, 2.41, 2.12)[level]
        for x in (-3.31, 0, 3.31):
            w = (1.49 if level else 1.35) if x else 3.48
            trim(x, z, w, h, .082, iron)
            trim(x, z-.12, w+.18, .12, .2, stone if level != 1 else rust)
            n = 1 if x else 3
            for j in range(n):
                cx = x+(j-(n-1)/2)*w/n
                color = ("536773", "74858a", "46565c", "627884")[(j+level+int(x)) % 4]
                front.panel(cx, z+.086, w/n-.115, h-.17,
                            room_window(color, cx, -D, z), .108)
                if m.detail:
                    trim(cx, z+h*.49, w/n-.05, .065, .137, iron)
            if x and not level:
                trim(x, z+h, 2.06, .32, .16, stone)
                trim(x, z+h-.035, .32, .5, .215, "c6ac89")
            else:
                trim(x, z+h, w+.08, .22, .065, brick("b65a48"))
                if m.detail:
                    for k in range(-int(w*4), int(w*4)+1):
                        front.panel(x+k*.122, z+h, .022, .22, "803f37", .085)
                if level >= 3:
                    for side in (-1, 1):
                        trim(x+side*(w/2+.115), z+h, .23, .22, .1, stone)
        if level in (1, 2):
            for x in (-3.31, -1.19, 0, 1.19, 3.31):
                width = 1.34 if abs(x)>2 else .95
                trim(x, z+h+.34, width, .65, .052, rust)
                if m.detail:
                    front.panel(x, z+h+.36, width-.095, .54, "aa5545", .074)

    for z in (8.48, 19.48, 23.03):
        trim(0, z, 2*W, .24, .17, rust)
        trim(0, z+.24, 2*W, .105, .31, "be735d")
        if m.detail:
            trim(0, z-.095, 2*W, .095, .23, "773b34")

    # Open parapet with three small apertures on either shoulder.
    box(0, -D+.18, 23.6, 4.84, .36, .58, red)
    box(0, -D+.18, 24.18, 4.84, .42, .09, cap)
    for side in (-1, 1):
        x = side*3.66
        box(x, -D+.18, 23.6, 2.48, .36, .2, rust)
        for j in range(4):
            box(x+(j-1.5)*.74, -D+.18, 23.8, .26, .36, .43, red)
        box(x, -D+.18, 24.23, 2.48, .36, .18, red)
        box(x, -D+.18, 24.41, 2.48, .43, .08, stone)
        for a, b in ([(-D+.52, D-.36)] if side < 0 else [(-D+.52, -4.81), (6.98, D-.36)]):
            box(side*(W-.1), (a+b)/2, 23.6, .2, b-a, .32, rust, top=cap)
    box(0, D-.18, 23.6, 2*W, .36, .32, rust, top=cap)

    for i in range(6):
        z = 1.3+i*3.82
        for x in (-3.42, -1.14, 1.14, 3.42):
            back.box(x, z, 1.41, .07, 2.12, iron, .035)
            back.panel(x, z+.09, 1.22, 1.94, room_window("55656a", -x, D, z), .1)
            if m.detail:
                back.box(x, z-.11, 1.56, .16, .11, "b29880", .08)
                back.panel(x, z+1, 1.24, .075, iron, .13)

    # CityGML upper plane, registered to the four street and rear corners.
    upper = [(-1.08,-7.14), (2.27,-7.14), (2.27,-4.81), (W,-4.81),
             (W,6.98), (-3.73,6.98), (-3.73,5.08), (-.31,5.08),
             (-.31,.93), (-1.08,.93)]
    m.prism(upper, 23.6, 26, brick("80584a"), cap="aaa8a0")
    for x in (-.46, .59, 1.64):
        box(x, -7.18, 24, .96, .08, 1.69, iron)
        m.wall((0,-7.14),(1,-7.14)).panel(x,24.09,.82,1.49,
                                           room_window("697c84",x,-7.14,24),.11)
    for x, y in ((.59,-3.3), (.59,-1.58)):
        box(x, y, 26, 1.07, 1.24, .22, cap, top=glass("72858b"))
    for y in (2.45, 4.28):
        box(3.35, y, 26, 1.47, 1.45, .6, metal("868786"))
        m.column(3.35, y, 26.6, .5, .03, iron, 12)
    if m.detail:
        for y in (-.72, 1.36, 3.44):
            box(-2.7, y, 23.6, 1.26, 1.61, .24, iron, top=glass("748993"))
