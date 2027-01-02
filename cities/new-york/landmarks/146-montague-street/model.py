"""Montague Street, looking south into the bronze shop vestibule."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="146 Montague Street", at=[-73.9934941, 40.69435432],
             angle=-19.946, group="building", replace=[[0, 0, 1, 1]],
             view=[0, 10.2, 8.5, 20.65, 59, -149])

W, F, R, B = 7.322, 11.528, -4.03, -11.528
stone = ashlar("cec5b4")
cream, shade, cap = "e2d8c5", "a79b88", "918574"
sash, bronze, gold = metal("363438"), metal("675345"), metal("ad9166")
roof = "b9b8ae"


def build(m):
    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def front(x, z, w, h, paint, depth=.08, y=0):
        block(x, F+y+depth/2, z, w, depth, h, paint)

    # Ground floor, with a deep central recess between display cases.
    a = W/2
    m.prism([(-a, B), (a, B), (a, F), (2.05, F), (2.05, F-1.55),
             (.05, F-1.55), (.05, F), (-a, F)], 0, 3.04, stone, cap=False)
    block(1.05, F-.775, 0, 2, 1.55, .07, "926d59")
    block(0, (B+F)/2, 3.04, W, F-B, 1.96, stone)
    block(0, (F+R)/2, 5, W, F-R, 11.94, brick("966955"))
    front(0, 4.16, W, 12.22, stone, .055)

    def light(x, z, w, h, y, sign, paint, trim=sash, split=True):
        assert w > .24 and h > .3
        def layer(dx, dz, width, height, depth, start, color):
            block(x+dx, y+sign*(start+depth/2), z+dz, width, depth, height, color)
        layer(0, 0, w, h, .072, 0, trim)
        layer(0, .075, w-.15, h-.15, .04, .072, paint)
        if m.detail:
            if split:
                layer(0, h*.51, w-.12, .055, .045, .112, trim)
            for dx in (-w/2+.035, w/2-.035):
                layer(dx, .01, .06, h-.02, .065, .072, trim)

    # Bronze panels over twin cases, glazed returns and inset retail door.
    for x in (-.52, 2.62):
        front(x, .04, 1.14, .49, shade, .18)
        front(x, .53, 1.14, .38, bronze, .13)
        light(x, .91, 1.14, 2.13, F, 1, glass("728689"), bronze, False)
        side = .05 if x < 0 else 2.05
        s = 1 if x < 0 else -1
        block(side+s*.026, F-.71, .08, .052, 1.42, 2.96, bronze)
        block(side+s*.065, F-.71, .92, .026, 1.29, 2.02, glass("55656a"))
    for x, w in ((-.52, 1.14), (1.05, 2), (2.62, 1.14)):
        front(x, 3.04, w, .85, bronze, .11)
        front(x, 3.13, w-.16, .67, metal("89725b"), .04, .11)
    for x, w in ((.37, .48), (1.05, .88), (1.73, .48)):
        light(x, .07, w, 2.95, F-1.55, 1, glass("4e6267"), bronze, False)
    if m.detail:
        for x in (-1.09, .05, 2.05, 3.19):
            front(x, .53, .055, 3.38, gold, .055, .13)
        front(1.39, .95, .05, .52, gold, .085, -1.44)

    # Paired hall doors and a shallow pointed fanlight with a hood mould.
    for x in (-2.8, -2.04):
        light(x, .04, .76, 2.67, F, 1, glass("39484d"), sash, False)
        if m.detail:
            front(x, .17, .59, .32, sash, .04, .112)
            front(x+.29, 1, .05, .41, gold, .075, .112)
    front(-2.42, 2.71, 1.52, .16, sash, .085)
    for s in (-1, 1):
        x = -2.42+s*.82
        front(x, .06, .12, 2.81, cream, .16)
        front(x, 2.75, .24, .14, shade, .21)
        path = [(x, F+.105, 2.87), (-2.42+s*.61, F+.105, 3.09),
                (-2.42+s*.32, F+.105, 3.25), (-2.42, F+.105, 3.37)]
        for p, q in zip(path, path[1:]):
            m.tri((-2.42, F+.085, 2.87), p, q, sash)
            m.beam(p, q, .09, cream, 6)
        front(x, 2.89, .095, .61, shade, .085)
    front(-2.42, 3.49, 1.97, .135, cream, .21)

    # Broad studio window with transom, separate paired lights over hall.
    front(1.05, 3.89, 4.32, .27, cap, .205)
    for x, w in ((-.55, 1.05), (1.05, 2.15), (2.65, 1.05)):
        light(x, 4.16, w, 2.07, F+.055, 1, glass("526873"), bronze, False)
        light(x, 6.23, w, .56, F+.055, 1, glass("607782"), bronze, False)
        if m.detail:
            front(x, 5.89, w-.14, .055, bronze, .06, .167)
    for x in (-2.79, -2.05):
        light(x, 5.12, .74, 1.65, F+.055, 1, glass("50636a"))
    front(-2.42, 4.98, 1.64, .14, cream, .19)
    front(0, 6.83, W, .16, shade, .19)
    front(0, 6.99, W, .105, cream, .28)

    for row, (z, h) in enumerate(((7.65, 2.11), (10.96, 2.02), (14.32, 1.55))):
        for i, x in enumerate((-2.25, 0, 2.25)):
            w = 1.26 if row < 2 or i != 1 else 1.76
            pane = room_window(("465864", "50626c", "566b72")[(row+i)%3], x, F, z)
            light(x, z, w, h, F+.055, 1, pane)
            front(x, z-.1, w+.2, .105, cream, .205)
            if m.detail:
                front(x, z+h, w+.12, .095, shade, .125)
                if i == 1 and row == 2:
                    front(x, z, .085, h, sash, .06, .167)
    for z, h, d, col in ((10.24,.08,.125,shade), (13.55,.14,.22,shade),
                         (13.69,.12,.3,cream), (16.38,.11,.18,shade),
                         (16.49,.45,.145,cream), (16.94,.54,.29,stone),
                         (17.48,.22,.39,cream)):
        front(0, z, W, h, col, d)
    for x in (-2.81, -1.69, -.58, .58, 1.69, 2.81):
        front(x, 13.29, .23, .26, shade, .185)
        if m.detail:
            front(x, 13.42, .31, .13, cream, .24)

    # Rear court and lower roof.
    for y, levels in ((R, (5.62, 8.19, 11.26, 14.28)), (B, (1.04,))):
        for z in levels:
            for x in (-2.25, 0, 2.25):
                light(x, z, 1.12, 1.66, y, -1, room_window("526674", x, y, z))
                block(x, y-.095, z-.11, 1.33, .19, .11, shade)
    block(0, (R+F)/2, 16.94, W, F-R, .075, roof)
    block(0, F-.105, 17.015, W, .21, .685, stone)
    block(0, R+.085, 17.015, W, .17, .31, cap)
    block(0, (B+R)/2, 5, W, R-B, .065, "546051")
    for x in (-a+.08, a-.08):
        block(x, (R+F)/2-.02, 17.015, .16, F-R-.38, .31, shade)
        block(x, (B+R)/2, 5.065, .16, R-B, .32, cap)
    block(0, B+.08, 5.065, W-.32, .16, .32, cap)
    for x, y, z, w, d in ((1.1, 4.4, 17.015, 2.38, 2.1),
                           (-2.55, 3.7, 17.015, .93, 1.4),
                           (.68, -6.42, 5.065, 2.15, 1.37),
                           (-.28, -9.22, 5.065, 2.7, 1.18)):
        block(x, y, z, w, d, .37, "968e80")
        block(x, y, z+.37, w+.09, d+.09, .11, "ded9c9")
        block(x, y, z+.48, w-.22, d-.22, .06, glass("526068"))
        if m.detail:
            for k in (-.25, 0, .25):
                block(x+w*k, y, z+.54, .05, d-.22, .045, "d4cebe")
    for y in (-2.62, 6.83, 9.32):
        block(3.11, y, 17.015, .74, .83, .85, brick("976652"))
        block(3.11, y, 17.865, .87, .96, .13, shade)
        if m.detail:
            m.column(3.11, y, 17.995, .18, .19, bronze, 8)
    if not m.detail:
        m.column(3.11, -2.62, 17.995, .18, .19, bronze, 6)
