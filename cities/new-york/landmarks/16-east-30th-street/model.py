"""East 30th is local +Y. The glass oriel occupies the east third."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="Best Western Premier Empire State Hotel", group="building",
             at=[-73.98553357, 40.74531049], angle=-28.97,
             replace=[[0, 0, 2, 2]],
             view=[0, 5, 33, 18.92, 35, -171])

INK = metal("283544")
ZINC = metal("84949f")
SMOKE = glass("465968")
WALL = "999693"
BACK = -9.10
FRONT = 10.41
WEST, EAST = -5.912, 5.896
PARTY, RETURN = -5.35, 18.12
ROOF = 62.48


def build(m):
    box = m.box
    # Deck, areaway and party walls. The rear projection of Sky House
    # is overhead here and well behind the guest-room slab.
    def plan(y, west):
        return [(west, BACK), (EAST, BACK), (EAST, y), (west, y)]

    center, span = (EAST+PARTY)/2, EAST-PARTY
    box(center, 0, 0, span, 30.156, .12, "aba9a4", bottom=False)
    box(center, -12.089, .12, span, 5.978, 1.42, WALL,
        top="807f79", bottom=False)
    for x in (-5.18, 5.72):
        box(x, -12.08, 1.54, .27, 5.96, .65, WALL, bottom=False)
        box(x, 12.74, .12, .32, 4.66, 1.86, ashlar("535459"), bottom=False)
    # Entry landing is higher toward the street, with ramp on the west.
    for i in range(4):
        box(1.65, 13.258+i*.52, .12, 7.42, .52, .1*(i+1),
            "cccbc7", bottom=False)
    m.quad((-5.01, 10.42, .12), (-2.06, 10.42, .12),
           (-2.06, 15.07, .52), (-5.01, 15.07, .52), "babbb8")
    box(center, .655, .12, span, 19.51, 3.68, ashlar("56575b"),
        top=False, bottom=False)
    for x in (-4.6, 4.55):
        box(x, 10.45, .12, .96, .1, 2.26, INK)
    box(-.82, 10.46, .12, 6.24, .14, 3.56, glass("564f45"))
    box(-2.74, 10.56, .12, 2.26, .13, 2.48, glass("987953"))
    for x in (-3.84, -2.74, -1.64, -.64, .36, 1.36, 2.26):
        box(x, 10.58, .12, .085, .16, 3.56, INK)
    box(-.82, 10.59, 2.54, 6.22, .17, .12, INK)
    m.light(-2.62, 10.95, 2.34, 4, "ffc986")
    for x in (-5.17, 5.38):
        box(x, 14.38, .12, .25, .25, 3.09, INK)
    box(.215, 14.42, 2.97, 10.91, .4, .55, INK)
    box(.21, 12.67, 3.53, 11.11, 4.66, .12, glass("86b6b9"))
    for i in range(7):
        box((i-3)*1.75+.24, 12.62, 3.33, .11, 4.6, .2, INK)
    for x in (-1.13, .83, 2.79):
        box(x, 14.77, .52, 1.86, .59, .67, "aaa79f")
        box(x, 14.77, 1.19, 1.79, .55, .45, "567440")
    if m.detail:
        for x in (-4.89, -2.14):
            for i in range(4):
                box(x, 10.84+1.28*i, .12, .055, .055, 1.04+i*.11, INK)
            m.beam((x, 10.83, 1.15), (x, 14.72, 1.48), .043, ZINC)

    # Twenty-one room tiers over the lobby. The inclined section recedes
    # independently of the two flat terraces above it.
    dz = (ROOF-3.8)/21
    for i in range(21):
        z = 3.8+i*dz
        recess = min(3, max(0, i-14))
        y = FRONT - .93*recess - (1.1 if i >= 17 else 0) - (1.27 if i >= 19 else 0)
        slope = -.93 if 14 <= i < 17 else 0
        terrace = i in (16, 18, 20)
        # Restore the survey line only above the intact garage roof.
        west = PARTY if z < RETURN else WEST
        base = z
        if z < RETURN < z+dz:
            m.prism(plan(y, PARTY), z, RETURN, WALL, cap=False)
            m.quad((WEST, BACK, RETURN), (WEST, y, RETURN),
                   (PARTY, y, RETURN), (PARTY, BACK, RETURN), WALL)
            base, west = RETURN, WEST
        m.prism(plan(y, west), base, z+dz, WALL, roof=plan(y+slope, west),
                cap="838589" if terrace else False)
        if terrace:
            box(0, y+slope, z+dz-.22, 11.82, .52, .22, INK)
            box(0, y+slope+.1, z+dz, 11.6, .09, .96, glass("91acb7"))
            for j in range(7):
                box((j-3)*1.92, y+slope+.16, z+dz, .06, .08, 1, ZINC)
            box(0, y+slope+.16, z+dz+1, 11.62, .1, .06, INK)

        def pane(left, right, low, high, depth, color):
            assert left < right and low < high
            a, b = y+depth+slope*low/dz, y+depth+slope*high/dz
            m.quad((right, a, z+low), (left, a, z+low),
                   (left, b, z+high), (right, b, z+high), color)

        for j in range(3):
            x = (j-1)*3.88
            projecting = j == 2 and 9 <= i < 13
            off = 1.05 if projecting else .06
            if projecting:
                box(x, y+.49, z, 3.88, 1.04, dz, SMOKE,
                    bottom=i == 9, top=INK if i == 12 else False)
            l, r = x-1.94, x+1.94
            if j == 0 and z < RETURN:
                l = PARTY+.04
            assert l+.05 < x-.998 and x+.998 < r-.05
            light = room_window(("63869c", "7495a6", "52768c")[(i*7+j*2+i//4)%3],
                                x, y, z)
            pane(l, r, 0, dz, off, INK)
            pane(l+.04, r-.04, .08, .59, off+.026, SMOKE)
            pane(l+.05, r-.05, .68, dz-.07, off+.03, light)
            if m.detail:
                for k in (-1, 0, 1):
                    mid = x+k*.97
                    pane(mid-.028, mid+.028, 0, dz, off+.06, INK)
                pane(l, r, .24, .305, off+.05, ZINC)
                pane(l, r, .56, .64, off+.06, INK)
                if slope == 0:
                    box(l+.02, y+off+.024, z, .07, .15, dz, INK)
                    if j == 2:
                        box(r-.02, y+off+.024, z, .07, .15, dz, INK)
                    if (i+3*j)%8 == 2:
                        box(x-.48, y+off+.095, z+.33, .86, .16, .22, INK)

        # Flat rear elevation with punched lights and shadowed lintels.
        for j in range(5):
            x = (j-2)*2.17
            tint = room_window("526978", x, BACK, z+.75)
            box(x, BACK-.035, z+.56, 1.55, .09, 1.88, INK)
            m.quad((x-.69, BACK-.1, z+.66), (x+.69, BACK-.1, z+.66),
                   (x+.69, BACK-.1, z+2.35), (x-.69, BACK-.1, z+2.35), tint)
            if m.detail:
                box(x, BACK-.09, z+.63, .065, .09, 1.74, ZINC)
                box(x, BACK-.095, z+.49, 1.69, .23, .12, "c4beb3")
        if m.detail:
            for x in (WEST, EAST):
                if i >= 6:
                    box(x, (BACK+y+slope)/2, z+dz-.12, .055,
                        y+slope-BACK, .085, "85837f")

    # Low curbs, screened central plant and paired round roof housings.
    for x in (-5.79, 5.78):
        box(x, -1.98, ROOF, .18, 14.22, .71, WALL, bottom=False)
    box(0, -8.98, ROOF, 11.36, .2, .71, WALL, bottom=False)
    box(0, -.82, ROOF, 8.85, 6.66, .46, INK, bottom=False)
    box(-1.93, -.65, ROOF+.46, 3.31, 5.6, 3.24, "b5b6b4", bottom=False)
    box(1.93, -.64, ROOF+.46, 3.5, 5.3, 2.58, ZINC, bottom=False)
    for x in (-2.13, 2.13):
        m.column(x, -6.26, ROOF, 1.77, .71, INK, 16)
        m.column(x, -6.26, ROOF+.71, 1.61, 4.22, "888078", 16)
        m.column(x, -6.26, ROOF+4.93, 1.69, .9, ZINC, 16, upper=.23)
        if m.detail:
            for h in (.82, 1.55, 2.59, 3.71, 4.8):
                m.column(x, -6.26, ROOF+h, 1.64, .078, INK, 16)
    if m.detail:
        for i in range(8):
            box(1.92, 2.02, ROOF+.7+i*.27, 3.26, .18, .12, INK)
        for y in (-2, .73):
            m.column(1.94, y, ROOF+3.04, 1.05, .16, INK, 16)
            m.column(1.94, y, ROOF+3.2, .3, .12, ZINC, 10)
