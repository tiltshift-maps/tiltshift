"""Brooklyn City Railroad offices. Local north faces Old Fulton."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Brooklyn City Railroad Company Building",
             at=[-73.99472083, 40.7026965], angle=-25, group="building",
             replace=[[0, 0, 3, 3]], view=[0, 1, 11.6, 19.98, 54, 161])

# City projection rotated into the facade frame, collinear vertices omitted.
PLAN = [(-6.027, -14.102), (6.022, -14.109), (6.027, 14.101), (-6.021, 14.109)]
stone, light, shade = "cfb79c", "ebddc6", "947865"
iron, bronze = metal("313538"), metal("665b42")
levels = [(6.15, 3.39), (10.67, 2.73), (14.62, 2.53), (18.31, 2.32)]


def build(m):
    back, east, front, side = [m.wall(a, b) for a, b in zip(PLAN, PLAN[1:]+PLAN[:1])]
    m.prism(PLAN, 0, 22.93, brick("a25844"), cap="dedcd2")
    east.panel(14.1, 0, 28.2, 22.92, "c4b8aa", .025)
    back.panel(6, 0, 12, 22.91, brick("905345"), .025)
    near = m.detail

    def pane(w, s, z, width, h, divided=False):
        w.panel(s, z, width, h, iron, .045)
        tint = room_window("547080", *w.pt(s, z))
        w.panel(s, z+.09, width-.14, h-.18, tint, .074)
        if near:
            w.panel(s, z+h*.56, width-.08, .079, iron, .103)
            if divided:
                w.panel(s, z+.1, .038, h-.2, iron, .125)
                w.panel(s, z+h*.31, width-.1, .041, iron, .103)

    def pediment(w, s, z, width):
        a, b, c = [w.pt(s+x, z+y, .36) for x, y in
                   [(-width/2, 0), (width/2, 0), (0, .42)]]
        m.tri(a, b, c, bronze)
        for end in (a, b):
            m.wire(end, c, .072, light)
            if near:
                m.wire((end[0], end[1], z-.1), (c[0], c[1], z+.32), .036, shade)

    # Fluted arcade, recessed dark spandrels and low basement grilles.
    front.box(6.024, 0, 12.04, .14, 5.32, stone)
    for i in range(6):
        s = 1.324+i*1.88
        front.panel(s, .12, 1.37, .97, iron, .11)
        front.panel(s, 1.53, 1.49, .51, "454948", .11)
        # Glazing sits behind the pilasters but ahead of the stone backing.
        front.panel(s, 2.05, 1.52, 3.16, room_window("435e6a", *front.pt(s, 2.05)), .12)
        front.panel(s, 3.77, 1.52, .085, iron, .145)
        if near:
            for j in range(9):
                x = s+(j-4)*.16
                m.wire(front.pt(x, 2, .18), front.pt(x, 3.45, .18), .019, iron)
                front.panel(x, .13, .041, .94, shade, .143)
            m.wire(front.pt(s-.8, 3.31, .18), front.pt(s+.8, 3.31, .18), .035, iron)
    for j in range(7):
        s = .384+1.88*j
        front.box(s, 1.42, .42, .33, 3.85, light, .12)
        if near:
            for dx in (-.12, 0, .12):
                front.panel(s+dx, 1.68, .035, 3.22, stone, .304)
            front.box(s, 4.94, .55, .42, .27, stone, .14)
    for z, d, h in [(1.15, .25, .3), (5.23, .34, .5), (5.78, .55, .23),
                    (21.46, .19, .53), (22.21, .5, .36), (22.61, .68, .32)]:
        front.box(6.024, z, 12.13, d+.06, h, light, d/2-.03)
    if near:
        for j in range(19):
            for z in (5.61, 21.91):
                front.box(.36+j*.629, z, .26, .43, .39, stone, .19)
    for s in (.22, 11.83):
        for j in range(41 if near else 1):
            width = .4 if j%2 else .59
            front.box(width/2 if s < 1 else 12.048-width/2, 6.03+j*.376,
                      width, .18, .337 if near else 15.41, stone, .058)

    # Single lights flank two paired aedicules. Only the piano nobile has gables.
    for k, (z, h) in enumerate(levels):
        front.box(6.024, z-.185, 12.07, .24, .15, bronze, .09)
        for s, count in [(1.49, 1), (4.18, 2), (7.87, 2), (10.56, 1)]:
            width = count*1.095
            for j in range(count):
                pane(front, s+(j-(count-1)/2)*1.095, z, .91, h, k in (1, 2))
            for j in range(count+1):
                x = s-width/2+j*1.095
                front.box(x, z, .199, .23, h+.18, stone, .085)
                if near:
                    front.panel(x, z+.17, .094, h-.46, light, .218)
                    front.box(x, z+h-.23, .25, .329, .37, light, .135)
                    front.box(x, z-.32, .189, .305, .3, shade, .101)
            front.box(s, z+h, width+.31, .345, .24, shade, .14)
            front.box(s, z+h+.24, width+.48, .466, .111, bronze, .192)
            if near:
                front.box(s, z-.098, width+.41, .41, .131, light, .17)
                front.box(s, z+h+.36, width+.52, .48, .058, stone, .206)
            if k == 0 and count == 2:
                pediment(front, s, z+h+.407, width+.5)

    # Furman, with a raised central stoop and two iron escape stacks.
    side.box(14.105, 21.57, 28.19, .124, .41, stone, .047)
    side.box(14.105, 22.73, 28.19, .166, .2, iron, .052)
    for i in range(11):
        s = 14.105+(i-5)*2.48
        for k, (z, h) in enumerate([(1.89, 3.04)]+levels):
            if k == 0 and i == 5:
                continue
            pane(side, s, z, 1.31, h)
            if near:
                side.box(s, z+h, 1.58, .158, .24, stone, .054)
                side.box(s, z-.12, 1.47, .199, .12, shade, .072)
            else:
                side.panel(s, z+h, 1.58, .24, stone, .052)
        if i != 5:
            side.panel(s, .23, 1.09, .84, iron, .05)
    s = 14.105
    side.box(s, 1.4, 2.19, .29, 3.85, stone, .112)
    side.panel(s, 1.41, 1.71, 3.48, "55382e", .29)
    for dx in (-.4, .4):
        side.panel(s+dx, 2.24, .64, 1.78, glass("304653"), .32)
    side.panel(s, 4.19, 1.48, .52, glass("70848a"), .32)
    side.box(s, 5.1, 2.5, .55, .24, light, .23)
    pediment(side, s, 5.34, 2.55)
    side.box(s, 0, 2.22, 1.4, 1.43, shade, .68)
    for sign in (-1, 1):
        for j in range(7):
            side.box(s+sign*(1.25+j*.267), 0, .267, 1.24, 1.25-j*.178, stone, .7)
        for dx, height in [(0, 1.43), (1.1, 1.43), (2.94, .15)]:
            m.wire(side.pt(s+sign*dx, height-.12, 1.29),
                   side.pt(s+sign*dx, height+.9, 1.29), .044, iron)
        m.wire(side.pt(s, 2.33, 1.29), side.pt(s+sign*1.1, 2.33, 1.29), .052, iron)
        m.wire(side.pt(s+sign*1.1, 2.33, 1.29), side.pt(s+sign*2.94, 1.05, 1.29), .052, iron)
        escape(m, side, s+sign*8.65, sign)

    # Roof decks either side of the access house.
    m.box(-1.65, -3, 22.93, 5.53, 3.85, 1.98, "c0bcb3", top="e3dfd4")
    for y, length in [(4.13, 9), (-8.24, 6.1)]:
        m.box(-2.5, y, 22.93, 4.61, length, .27, "79675a")
        for x in (-4.77, -.23):
            for j in range(6):
                yy = y+length*(j/5-.5)
                m.wire((x, yy, 23.12), (x, yy, 24.25), .049, iron)
            for z in (23.59, 24.24):
                m.wire((x, y-length/2, z), (x, y+length/2, z), .045, iron)
        for yy in (y-length/2, y+length/2):
            m.wire((-4.77, yy, 24.24), (-.23, yy, 24.24), .05, iron)
    for x, y in [(-5.55, 9), (-5.55, 4.5), (5.52, 7), (5.52, -12.8)]:
        m.box(x, y, 22.93, .57, .8, 1.32, brick("955447"))
        m.box(x, y, 24.25, .68, .93, .13, stone)
    for x, y in [(2.3, 2), (2.65, -3), (2.65, -5), (2.65, -7), (-2, 6)]:
        m.box(x, y, 22.93, 1.33, 1.12, 1.07, "aaa69a", top="eee9dc")
        if near:
            m.column(x, y, 24, .4, .078, iron, 10)


def escape(m, wall, s, sign):
    def link(x, z, d, xx, zz, dd, radius=.034):
        m.wire(wall.pt(s+x, z, d), wall.pt(s+xx, zz, dd), radius, iron)
    for k, (z, _) in enumerate(levels):
        wall.box(s, z-.24, 5.39, 1.14, .142, iron, .54)
        n = 18 if m.detail else 6
        for j in range(n+1):
            x = 5.32*(j/n-.5)
            link(x, z-.14, 1.07, x, z+.87, 1.07, .024)
        for x in (-2.66, 2.66):
            link(x, z+.87, 0, x, z+.87, 1.07)
            link(x, z-.85, 0, x, z-.19, 1.07, .055)
        link(-2.66, z+.87, 1.07, 2.66, z+.87, 1.07, .048)
        low = levels[k-1][0] if k else 2.74
        for d in (.28, .97):
            link(-sign*1.3, low-.1, d, sign*1.3, z-.11, d, .077)
        for j in range(1, 14 if m.detail else 8):
            f = j/(14 if m.detail else 8)
            x, h = sign*(f-.5)*2.6, low+(z-low)*f-.1
            link(x, h, .28, x, h, .97, .052)
    for x in (-.32, .32):
        link(x, 18.15, .5, x, 23.8, .5, .05)
        link(x, 23.8, .5, x, 22.93, -.18, .05)
    for j in range(14):
        link(-.32, 18.4+.36*j, .5, .32, 18.4+.36*j, .5)
