"""Chelsea Waterside Residences, looking up the block from Eleventh Avenue."""
from art import glass, metal, room_window

PLACE = dict(name="Chelsea Waterside Residences", at=[-74.00632639, 40.74891661],
             angle=-28.91, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -13, 23, 19.28, 32, 64], detail=49, frame=355)

W = 3.878
F, STEP, BACK = -14.871, -10.6, 6.9
STONE, EDGE = "939ca3", "b4bdc3"
STEEL = metal("263944")
DECK = "83746a"


def build(m):
    def mass(x, a, b, z, width, top, color, cap=None):
        assert width > 0 and b > a and top > z
        m.box(x, (a+b)/2, z, width, b-a, top-z, color, top=cap, bottom=False)

    # Full-depth gallery, shallow portico, then eight floors and a recessed crown.
    mass(0, F+1.45, -F, 0, 2*W, 4.25, "747d84", "aaa9a1")
    for sign in (-1, 1):
        mass(sign*(W-.31), F, F+1.45, 0, .62, 4.25, STONE)
    m.box(0, F+.725, 3.99, 2*W-1.24, 1.45, .26, "8d7460")
    mass(0, F, BACK, 4.25, 2*W, 30.65, STONE, DECK)
    mass(0, STEP, BACK, 30.65, 2*W, 44.2, STONE, "737e84")

    def front(y):
        return m.wall((-W, y), (W, y))

    # Glazed units are set inside a continuous dark frame. One light per bay.
    def unit(wall, s, z, width, height, color, vent=False):
        assert width > .24 and height > .6
        pane = room_window(color, *wall.pt(s, z))
        wall.panel(s, z, width, height, pane, .062)
        if m.detail and vent:
            wall.box(s, z+height*.34, width, .08, .075, STEEL, .088)

    def screen(wall, z, h, divisions, colors, vent):
        wall.panel(W, z, 6.4, h, STEEL, .026)
        pos = W-3.2
        for j, width in enumerate(divisions):
            unit(wall, pos+width/2, z+.095, width-.105, h-.19,
                 colors[j], j == vent)
            if m.detail and j:
                wall.box(pos, z+.02, .085, .13, h-.04, STEEL, .065)
            pos += width
        assert abs(pos-W-3.2) < .001

    entry = front(F+1.45)
    screen(entry, .06, 3.87, (1.12, 1.12, 2.82, 1.34),
           ("344957", "415669", "527080", "364d58"), -1)
    entry.box(W, 2.86, 6.36, .18, .11, STEEL, .09)
    entry.box(2.99, .07, .21, .24, 2.78, EDGE, .12)
    if m.detail:
        for x in (1.68, 1.92, 6.08):
            entry.box(x, .85, .055, .16, 1.05, metal("c2ad8d"), .15)
        for x in (-2.15, 0, 2.15):
            m.box(x, F+.63, 3.94, .24, .24, .05, "fff0cc")

    west = m.wall((-W, BACK), (-W, F))
    rear = m.wall((W, BACK), (-W, BACK))
    for i in range(12):
        y = F if i < 8 else STEP
        wall = front(y)
        z = 4.25 + 3.2*i + (.8 if i >= 8 else 0)
        split = (i//2)%2
        widths = (1.95, 1.73, 1.82, .9) if split else (.9, 1.82, 1.73, 1.95)
        shades = ("527b8b", "417084", "5b8998", "365e72")
        screen(wall, z, 3.2, widths, shades if i%2 else shades[::-1], 3 if split else 0)
        if i%2 == 0:
            wall.box(W, z-.04, 6.42, .18, .23, STEEL, .09)
        if m.detail:
            for s in (.34, 2*W-.34):
                wall.panel(s, z+1.55, .67, .033, "65717b", .018)
                wall.panel(s, z, .67, .03, "65717b", .018)
        # The west returns open out to three bays above the ninth floor.
        if i >= 3:
            for j in range(1 if i < 8 else 3):
                s = BACK-y-2.0-3.08*j
                h = 2.55 if i%2 else 2.83
                west.panel(s, z+.12, 2.43, h, STEEL, .025)
                unit(west, s, z+.22, 2.23, h-.2, "527387")
        screen(rear, z+.27, 2.75, (1.65, 1.36, 1.36, 2.03),
               ("53717b", "587888", "3a5564", "65828a"), 0)
        if m.detail and i < 8:
            west.panel(10.8, z, 21.55, .035, "848e96", .016)

    # Solid fascia around each terrace, glass balustrades on projecting slabs.
    def balcony(x, y, z, width, direction):
        d = 1.35
        mid = y+direction*d/2
        tip = y+direction*(d-.075)
        m.box(x, mid, z-.2, width, d, .2, EDGE, bottom=True)
        m.box(x, tip, z, width-.09, .075, .96, glass("547d89"))
        m.box(x, tip, z+.96, width, .105, .065, STEEL)
        for sign in (-1, 1):
            u = x+sign*(width/2-.085)
            m.box(u, mid, z, .075, d-.25, .96, glass("486974"))
            m.box(u, mid, z+.96, .09, d-.25, .065, STEEL)
            for v in (tip, y+direction*.14):
                m.box(u, v, z, .11, .12, .96, STEEL)
        if m.detail:
            for s in (-.16, .16):
                m.box(x+s*width, tip, z, .06, .11, .96, STEEL)
            m.box(x, mid, z-.23, width-.16, d-.16, .03, "855637")

    balcony(-.86, STEP, 37.05, 4.42, -1)
    for i in range(1, 12):
        balcony(-.88, BACK, 4.25+3.2*i+(.8 if i >= 8 else 0), 4.6, 1)

    for a, b, z, height in ((F, STEP, 30.65, .83), (STEP, BACK, 44.2, .45),
                             (BACK, -F, 4.25, .62)):
        for sign in (-1, 1):
            mass(sign*(W-.1), a, b, z, .2, z+height, STONE, EDGE)
        v = a if a < 0 else b-.2
        mass(0, v, v+.2, z, 2*W-.4, z+height, STONE, EDGE)

    # Roof access and plant field at the back. Skylights face the terrace.
    mass(.64, -4.8, 1.25, 44.2, 3.65, 47.55, "78848c", "c3c5be")
    mass(.64, -4.93, 1.38, 47.55, 3.91, 47.74, EDGE)
    front(-4.8).panel(W+.34, 44.22, 1.12, 2.22, STEEL)
    for i in range(4):
        for j in range(2):
            x, y = -2.73+i*1.8, 2.23+j*2
            mass(x, y-.65, y+.65, 44.2, 1.22, 45.23, "adb4b4", EDGE)
            if m.detail:
                m.column(x, y, 45.23, .44, .08, STEEL, 12)
                m.column(x, y, 45.31, .17, .05, "90999a", 8)
    for x in (-1.68, 1.68):
        mass(x, -9.6, -8.3, 44.2, 2.3, 44.53, EDGE, glass("547181"))
    mass(.65, 10.2, 12.9, 4.25, 3.55, 4.65, EDGE, glass("688592"))
