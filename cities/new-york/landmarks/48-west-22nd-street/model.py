"""Parish & Schroeder loft. Street is local north, east is viewer's left."""
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="48 West 22nd Street", group="building",
             at=[-73.99256825, 40.74169417], angle=-28.85076,
             replace=[[0, 0, 2, 3]], view=[0, 10, 9, 20.53, 29, -144], frame=320)

F = 13.822
W = 3.406
stone = ashlar("dfcdb1")
light = "f4e4c9"
shade = "a49176"
iron = metal("928574")
sash = metal("c2b69f")
shop = metal("343941")
party = brick("956457")


def build(m):
    # West wall follows the two existing tiers only below their rooflines.
    for z, top, end in [(0, 8.24, -13.21), (8.24, 15.14, -4.43)]:
        ring = [(-W, -F), (W, -F), (W, F), (-W, F), (-W, 11.69),
                (-2.82, 11.69), (-2.82, end), (-W, end)]
        m.prism(ring, z, top, party, cap=False)
    m.box(0, 0, 15.14, 2*W, 2*F, 6.23, party, top="ccc9bd", bottom=False)
    for lo, hi, z in [(-13.21, -4.43, 8.24), (-4.43, 11.69, 15.14)]:
        m.quad((-W, lo, z), (-W, hi, z), (-2.82, hi, z), (-2.82, lo, z), party)

    def front(x, z, width, h, depth, color, start=0):
        assert width > 0 and h > 0 and depth > start
        m.box(x, F+(depth+start)/2, z, width, depth-start, h, color)

    front(0, 0, 6.8, 21.37, .045, stone)
    # Shop, left commercial door and right apartment entrance.
    front(0, 0, 5.52, 3.76, .12, shop, .045)
    for x, w, sill in [(2, 1.12, .89), (0, 2.24, .55), (-1.88, .92, .09)]:
        front(x, sill, w, 2.55-sill, .16, glass("324852"), .12)
        if m.detail:
            front(x, 2.53, w+.06, .07, .21, iron, .16)
            if x:
                front(x-.33, 1, .045, .53, .245, sash, .16)
    front(0, .49, 2.43, .075, .25, sash, .12)
    front(0, 2.76, 5.32, .87, .15, glass("89827a"), .12)
    for x in [-1.19, 1.19]:
        front(x, 2.71, .07, .96, .22, shop, .15)
    if m.detail:
        for j in range(-15, 16):
            front(j*.17, 2.76, .021, .87, .178, iron, .15)
        for j in range(1, 5):
            front(0, 2.76+j*.17, 5.32, .022, .19, iron, .15)
        for x in [-2.58, -1.35, -1.14, 1.25, 2.67]:
            front(x, .02, .09, 2.65, .2, shop, .12)
    for x in (-3.055, 3.055):
        front(x, 0, .69, 2.7, .19, ashlar("b5a595"), .045)
        front(x, 2.61, .7, .14, .3, light, .19)
        front(x, 2.75, .69, 4.4, .23, stone, .045)
        if m.detail:
            for u in (-.245, .245):
                front(x+u, 2.8, .073, 4.15, .31, light, .23)
            for j in range(26):
                front(x, 2.92+j*.15, .26, .058, .28, shade, .23)
    for z in (3.64, 4.23):
        front(0, z, 5.48, .12, .25, sash, .05)
    for x, w in [(0, 2.15), (-1.94, 1.36), (1.94, 1.36)]:
        front(x, 3.84, w, .3, .115, iron, .045)
        if m.detail:
            front(x, 3.88, w-.09, .22, .14, sash, .115)

    # One shallow arched opening spans all three second-storey lights.
    def arch(x):
        return 7.36-.097*x*x

    def sheet(x, y, a, b, c, d, depth, color):
        assert y > x and c > a and d > b
        m.quad((y, F+depth, b), (x, F+depth, a),
               (x, F+depth, c), (y, F+depth, d), color)

    for a, b in [(-2.64, -1.22), (-1.11, 1.11), (1.22, 2.64)]:
        paint = room_window("41596a", (a+b)/2, F, 4.35)
        for j in range(4):
            x = a+(b-a)*j/4
            y = x+(b-a)/4
            sheet(x, y, 4.35, 4.35, arch(x), arch(y), .095, paint)
        front((a+b)/2, 5.91, b-a, .08, .18, sash, .095)
    for x in (-1.165, 1.165):
        front(x, 4.35, .11, arch(x)-4.35, .2, sash, .045)
    n = 24 if m.detail else 12
    for j in range(n):
        x, y = -2.72+5.44*j/n, -2.72+5.44*(j+1)/n
        for low, high, out, tint in [(0, .11, .24, light), (.11, .31, .21, shade),
                                     (.31, .45, .32, light)]:
            sheet(x, y, arch(x)+low, arch(y)+low, arch(x)+high, arch(y)+high, out, tint)
            for h, inset in ([(0, .045), (.11, .21)] if low == 0 else
                             [(.31, .21), (.45, .045)] if high == .45 else []):
                m.quad((x,F+inset,arch(x)+h), (x,F+out,arch(x)+h),
                       (y,F+out,arch(y)+h), (y,F+inset,arch(y)+h), tint)
    front(0, 7.72, .33, .22, .37, stone, .045)
    front(0, 7.93, 6.8, .17, .42, light, .045)

    # Continuous metal bay, with recessed fields between the sash rows.
    front(0, 8.1, 4.69, 12.53, .09, iron, .045)
    bays = [(-1.65, 1.1), (0, 1.87), (1.65, 1.1)]
    for j in range(4):
        z = 8.19+3.12*j
        for x, w in bays:
            front(x, z, w, 2.36, .126, room_window("405668", x, F, z+1.18), .09)
            front(x, z+1.16, w, .065, .19, sash, .126)
            front(x, z+2.51, w, .39, .138, shade, .09)
            if m.detail:
                front(x, z+2.56, w-.13, .28, .166, iron, .138)
                for s in (-1, 1):
                    front(x+s*(w/2+.025), z, .05, 2.36, .17, sash, .09)
        for h in (-.08, 2.36):
            front(0, z+h, 4.73, .09, .21, sash, .09)
    for x in (-2.29, -1.018, 1.018, 2.29):
        front(x, 8.1, .095, 12.47, .204, sash, .09)
    for s in (-1, 1):
        x = 2.87*s
        front(x, 8.1, 1.055, 12.45, .17, brick("e8d8bc"), .045)
        for z, w, h, out in [(19.65,.38,.27,.26), (19.92,.62,.52,.35),
                             (20.44,.81,.21,.42)]:
            front(x, z, w, h, out, stone, .17)
        if m.detail:
            front(x, 20.01, .32, .32, .42, light, .35)
            for u in (-.35,.35):
                front(x+u, 20.18, .12, .21, .37, shade, .17)
    for z, h, out, color in [(20.65,.13,.32,shade), (20.78,.33,.26,stone),
                             (21.11,.13,.49,sash), (21.24,.13,.59,light)]:
        front(0, z, 6.8, h, out, color, .045)
    for j in range(-3,4):
        front(j*.97, 20.78, .19, .33, .46, light, .26)
        if m.detail:
            for dx in (-.33,.33):
                front(j*.97+dx, 20.96, .09, .15, .39, sash, .26)

    # Yard elevation inferred from residential floor count.
    for j in range(5):
        z = 4.55+3.14*j
        for x in (-2,0,2):
            m.box(x, -F-.038, z, 1.14, .076, 1.94, room_window("475763",x,-F,z))
            m.box(x, -F-.085, z-.1, 1.36, .17, .1, shade)
            if m.detail:
                m.box(x, -F-.08, z+.92, 1.16, .08, .075, iron)
                m.box(x, -F-.055, z+1.94, 1.33, .11, .14, stone)

    for x in (-3.31,3.31):
        m.box(x, 0, 21.37, .18, 27.64, .34, party, top=light)
    for y in (-13.72,13.72):
        m.box(0, y, 21.37, 6.44, .18, .34, stone)
    for x, y, w, d, h in [(-1.46,5.1,3.12,3.4,1.53), (-.84,-6.45,4.18,3.86,1.84)]:
        m.box(x, y, 21.37, w, d, h, ashlar("b7afa0"))
        m.box(x, y, 21.37+h, w+.16, d+.16, .12, "ede9dc")
        if m.detail:
            m.box(x, y-d/2-.03, 21.42, 1, .06, h-.12, iron)
    m.box(1.97, 5.3, 21.37, 1.71, 2.46, 1.18, metal("756e64"), top="aaa69a")
    m.box(0, 1.65, 21.37, 6.38, .45, .28, sash)
    if m.detail:
        for y in (4.8,5.82):
            m.column(1.97,y,22.55,.44,.11,shop,10)
        m.box(2.66,-3,21.37,.18,8.9,.21,iron)
        for y in (-11, 9, 10):
            m.column(2.58,y,21.37,.145,.71,iron,8)
