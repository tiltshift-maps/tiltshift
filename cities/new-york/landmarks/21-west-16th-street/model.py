"""Greek Revival rowhouse. Local south faces West 16th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="21 West 16th Street", at=[-73.99414995, 40.73818818],
             angle=-29.08, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -10.4, 10, 20.35, 36, 20])


def build(m):
    box = m.box
    iron = metal("313438")
    bronze = metal("455552")
    trim, stone, sill = "eee6d7", "ac8b75", "c09f86"
    red = brick("b86146")
    roof = "ddd9ce"
    f = -10.59
    box(0, 0, 0, 7.6, 21.18, 2.49, "997c69", top=False)
    box(0, 0, 2.49, 7.6, 21.18, 8.91, red, bottom=False, top=roof)
    box(0, -2.67, 11.4, 7.6, 15.84, 5.55, red, bottom=False, top=roof)
    front = m.wall((-3.8, f), (3.8, f))
    rear = m.wall((3.8, 10.59), (-3.8, 10.59))
    attic = m.wall((3.8, 5.25), (-3.8, 5.25))

    def sash(wall, x, z, width, h, french=False):
        s = x+3.8
        assert width > .2 and h > .35
        paint = room_window("486172" if x else "536675", *wall.pt(s, z))
        wall.box(s, z, width, .105, h, trim if m.detail else paint, .035)
        if m.detail:
            wall.panel(s, z+.07, width-.14, h-.14, paint, .112)
            for t in ([0] if french else [-1/6, 1/6]):
                wall.panel(s+t*width, z+.05, .052, h-.1, trim, .14)
            for i in (1, 2, 3):
                wall.panel(s, z+h*i/4-.025, width-.08,
                           .077 if i == (3 if french else 2) else .04, trim, .165)
        if m.detail or wall is front:
            wall.box(s, z+h, width+.22, .22, .22, stone, .08)
            wall.box(s, z-.12, width+.2, .26, .12, sill, .085)
            if m.detail and wall is front:
                wall.box(s, z+h+.22, width+.31, .29, .065, sill, .095)

    for x in (-2.36, 0, 2.36):
        sash(front, x, 8.34, 1.24, 2.58)
        sash(front, x, 13, 1.22, 1.99)
        if x < 1:
            sash(front, x, 2.78, 1.39, 3.2, True)
            sash(front, x, .34, 1.35, 1.68)
            if m.detail:
                for j in range(-4, 5):
                    front.box(x+3.8+j*.14, .32, .042, .08, 1.72, iron, .19)
        for z, h in ((.53, 1.46), (3.46, 2.38), (8.11, 2.13)):
            sash(rear, x, z, 1.12, h)
        sash(attic, x, 12.64, 1.05, 2.18)

    # Battered jambs, projecting ears and a three-light transom.
    door = 2.24
    box(door, f-.05, 2.58, 1.94, .16, 3.68, "3c2a23")
    box(door, f-.15, 5.65, 1.63, .08, .46, glass("3e4b4b"))
    for side in (-1, 1):
        x = door+side*1.01
        m.beam((x, f-.13, 2.56), (x-side*.095, f-.13, 6.29), .245, stone, 4)
        if m.detail:
            box(door+side*.79, f-.176, 2.64, .12, .14, 3, "71523e")
            box(door+side*.28, f-.21, 5.64, .055, .08, .49, "684835")
            for z, h in [(2.9, .58), (3.68, 1.02), (4.89, .51)]:
                box(door+side*.36, f-.144, z, .55, .08, h, "79503a")
                box(door+side*.36, f-.19, z+.07, .42, .05, h-.14, "593728")
            box(x, f-.28, 5.28, .16, .21, .32, iron)
            box(x, f-.396, 5.33, .12, .045, .21, "ffe1ab")
    box(door, f-.16, 6.18, 2.44, .41, .53, stone)
    box(door, f-.2, 6.71, 2.65, .6, .16, sill)
    box(door, f-.13, 6.87, 2.36, .4, .12, stone)

    # Stoop and parlor balcony
    box(door, f-.55, 0, 2.23, 1.12, 2.65, stone)
    for i in range(13):
        h = (13-i)*2.65/14
        y = f-1.25-i*.28
        box(door, y, 0, 2.2, .28, h, stone)
        if m.detail:
            box(door, y-.03, h, 2.25, .32, .045, sill)
    for x in (door-1.07, door+1.07):
        box(x, f-.63, 3.5, .085, 1.29, .085, iron)
        m.beam((x, f-1.25, 3.54), (x, f-4.66, 1.04), .059, iron, 6)
        for i in range(0, 13, 1 if m.detail else 4):
            box(x, f-1.25-i*.28, (13-i)*2.65/14-.04, .065, .065, 1.14, iron)
        box(x, f-4.64, 0, .14, .14, 1.19, iron)
        if m.detail:
            m.column(x, f-4.64, 1.19, .13, .16, bronze, 8, .05)
    box(-1.2, f-.45, 2.49, 4.49, .94, .17, iron)
    for z in (2.78, 3.61):
        box(-1.2, f-.89, z, 4.5, .095, .085, iron)
        for x in (-3.4, 1):
            box(x, f-.44, z, .08, .88, .08, iron)
    for i in range(17):
        x = -3.4+i*.275
        box(x, f-.89, 2.66, .046, .05, .99, iron)
        if m.detail and i < 16:
            for dx in (-.1, .1):
                m.beam((x+.1375-dx, f-.9, 2.84), (x+.1375+dx, f-.9, 3.62), .023, iron, 4)
        if i % 4 == 0:
            m.beam((x, f, 1.99), (x, f-.79, 2.54), .072, iron, 5)
    for z in (.24, 1.19):
        box(-1.24, f-4.63, z, 4.84, .075, .08, iron)
    for i in range(0, 31, 1 if m.detail else 3):
        box(-3.64+i*.16, f-4.63, 0, .047, .05, 1.33, iron)
    if m.detail:
        for i in range(7):
            front.panel(3.8, .28+i*.32, 7.57, .027, "715949", .025)

    # Modillions below a weathered folded metal lip.
    box(0, f-.08, 15.84, 7.52, .24, .83, iron)
    box(0, f-.31, 16.67, 7.56, .8, .25, bronze)
    box(0, f-.33, 16.92, 7.59, .91, .18, iron)
    for i in range(11):
        box((i-5)*.69, f-.37, 16.25, .24, .56, .42, bronze)
    for side in (-1, 1):
        box(side*3.7, -2.67, 16.95, .18, 15.78, .24, "c5bcb1")
        box(side*3.7, 7.92, 11.4, .18, 5.3, .23, "bbafa2")
        for y in (-4.55, 2.72):
            x = side*3.36
            box(x, y, 16.95, .62, 1.34, 1.02, brick("915748"))
            box(x, y, 17.97, .72, 1.44, .15, stone)
            if m.detail:
                for off in (-.33, .33):
                    m.column(x, y+off, 18.12, .17, .19, iron, 8)
    if not m.detail:
        m.column(3.36, 2.72, 18.12, .17, .19, iron, 8)
    for x, y, w, d in ((.15, -7.74, 1.43, 2.63), (2.04, -2, 1.32, 1.51),
                       (-1.83, -2.48, .88, 1.1)):
        box(x, y, 16.95, w, d, .26, "9d9388")
        box(x, y, 17.21, w-.14, d-.14, .13, glass("859496"))
        if m.detail:
            for t in (-.22, 0, .22):
                box(x, y+t*d, 17.34, w-.1, .057, .052, trim)
    box(-1.15, 3.51, 16.95, 3, 2.48, .71, stone)
    box(-1.15, 3.51, 17.66, 3.16, 2.61, .14, roof)
    box(-1.15, 2.23, 17.11, 2.48, .13, .4, iron)
    box(-.9, 8.8, 11.4, 1.32, 1.25, .25, bronze)
