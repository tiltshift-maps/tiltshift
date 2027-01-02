"""101–105 Greene. Local X runs up Greene, Y runs into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Lofts of Greene Street", group="building",
             at=[-74.00000391, 40.72456257], angle=57.738489,
             replace=[[0, 0, 4, 4]],
             view=[0, -8, 14.7, 20.03, 42, 2], frame=320)

ivory = "efdfc3"
light = "fff1d8"
sand = "c9b493"
sash = "70332c"
zinc = metal("657474")
copper = metal("779387")
F = -12.486
edges = [0, 5.6, 10.32, 14.68, 18.7, 22.42]


def build(m):
    # North CityGML wall, command 443. Follow each change of direction,
    # then return to the survey edge behind its last 32.4 m tier.
    def outline(left, y, right, rear, rear_left):
        start = 10.7195 + (y+12.8269)*.041/8.5995
        return [(left, y), (start, y), (10.7605, -4.2274),
                (10.7279, -1.3655), (10.7283, 11.8647),
                (right, 11.8647+(right-10.7283)*.00808),
                (right, rear), (rear_left, rear)]

    m.prism(outline(-11.439, F, 11.439, 12.485, -11.434),
            0, edges[-1], brick("a37c67"), cap="92887c")
    m.box(-.357, F-.035, 0, 22.146, .07, edges[-1], ivory)
    front = m.wall((-11.43, F), (11.43, F))
    back = m.wall((11.438, 12.485), (-11.434, 12.485))

    # Only the end light and its outside pier meet the projecting neighbor.
    # Map their bounds together, retaining the original room samples.
    def trim(x, w):
        def edge(u):
            return u if u <= 9.26 else 9.26 + (u-9.26)*.668
        a, b = edge(x-w/2), edge(x+w/2)
        assert b > a
        return (a+b)/2, b-a

    def panel(x, z, w, h, color, out):
        x, w = trim(x, w)
        front.panel(x+11.43, z, w, h, color, out)

    def block(x, z, w, h, depth, color):
        if depth <= .26 and (not m.detail or depth < .18):
            panel(x, z, w, h, color, depth)
            return
        # The wall closes the backs of the projecting ironwork.
        x, w = trim(x, w)
        left, right = x-w/2, x+w/2
        b, f = F-.06, F-depth
        a = [(left, b, z), (left, f, z), (right, f, z), (right, b, z)]
        t = [(u, v, z+h) for u, v, _ in a]
        for j in range(3):
            m.quad(a[j], a[j+1], t[j+1], t[j], color)
        m.quad(*t, color)
        m.quad(*a[::-1], color)

    # A pair of five-light fronts, each with a colonnaded central triplet.
    for half in (-1, 1):
        mid = half*5.715
        for bay in range(-2, 3):
            x = mid+bay*2.21
            door = abs(bay) == 2
            frame = sash if half < 0 or bay == -2 else "73685e"
            block(x, .18, 1.93, 4.63, .14, frame)
            panel(x, 3.64, 1.7, 1.01, glass("394344"), .16)
            panel(x, .85 if door else 1.12, 1.68, 2.64 if door else 2.37,
                  room_window("50605f", x, F, 1), .16)
            block(x, 0, 1.94, .18, .54, "413c38")
            if door:
                block(x, .2, .096, 3.38, .19, frame)
                if m.detail:
                    for dx in (-.12, .12):
                        block(x+dx, 1.15, .04, .56, .23, "cbad77")
            else:
                block(x, .97, 1.87, .12, .23, frame)
                if m.detail:
                    panel(x, .33, 1.55, .52, "57463e", .17)
            for level in range(1, 5):
                z = edges[level]+.39
                h = edges[level+1]-z-.72
                block(x, z-.09, 1.82, h+.18, .12, sash)
                panel(x, z, 1.64, h, room_window("465963", x, F, z), .14)
                block(x, z+h*.49, 1.69, .09, .17, sash)
                if m.detail:
                    block(x, z-.21, 1.92, .12, .31, light)
                    panel(x, z+h+.09, 1.91, .12, sand, .22)
                    block(x, z+h+.21, 1.99, .09, .37, light)
                    for dx in (-.94, .94):
                        panel(x+dx, z-.09, .06, h+.18, sand, .22)
        for divisor in (-2.5, -1.5, -.5, .5, 1.5, 2.5):
            x = mid+divisor*2.21
            if abs(divisor) == 2.5:
                x = mid+divisor*2.19
            for i, (z, top) in enumerate(zip(edges, edges[1:])):
                h = top-z-.62
                if abs(divisor) == .5:
                    block(x, z, .41, .51, .48, ivory)
                    m.column(x, F-.23, z+.51, .165, h-.91, light,
                             8 if m.detail else 5, upper=.142, cap=False)
                    if m.detail:
                        for dz in (h*.36, h*.36+.151):
                            m.column(x, F-.23, z+dz, .186, .065, sand, 8, cap=False)
                        m.column(x, F-.23, z+h-.4, .16, .27, ivory, 8, upper=.237, cap=False)
                    else:
                        block(x, z+h-.4, .42, .27, .45, ivory)
                else:
                    block(x, z, .39, h-.13, .40, ivory)
                    if m.detail:
                        for dx in (-.098, 0, .098):
                            panel(x+dx, z+.45, .037, h-.99, sand, .415)
                        block(x, z+.25, .42, .11, .435, light)
                        block(x, z+h-.42, .43, .09, .455, sand)
                block(x, z+h-.13, .46, .13, .52, light)
                if m.detail and abs(divisor) > 1:
                    block(x, z+h+.08, .18, .18, .23, sand)
                    block(x, z+h+.12, .1, .1, .26, light)

    for z in edges[1:]:
        block(0, z-.31, 22.866, .19, .48, ivory)
        block(0, z-.12, 22.866, .12, .57, light)
        if m.detail:
            block(0, z-.395, 22.86, .085, .37, sand)
    if m.detail:
        for i in range(49):
            block((i-24)*.461, 5.05, .095, .095, .195, sand)
    for i in range(22):
        block((i-10.5)*1.048, 21.8, .185, .31, .63, ivory)
    block(0, 22.42, 22.866, .16, .83, copper)
    block(0, 22.58, 22.866, .12, .88, light)

    # Rear loft windows open into the block interior.
    for z, top in zip(edges, edges[1:]):
        for j in range(10):
            s = 1.4+j*2.23
            back.panel(s, z+.89, 1.38, top-z-1.54,
                       room_window("48565b", 11.438-s, 12.485, z+.89))
            if m.detail:
                back.box(s, z+.76, 1.62, .22, .13, sand, .065)
                back.panel(s, (top+z)/2, 1.42, .085, "473e39", .065)

    # Two deepening setbacks, patinated cladding and ribbon-like rows of
    # separate rooms. Keep each storey's room seed in the overview.
    for z, y, h in ((22.42, -10.85, 3.99), (26.41, -8.95, 3.88)):
        m.prism(outline(-11.415, y, 11.415, 12.45, -11.415),
                z, z+h, zinc, cap="a19281")
        for sign, end in ((1, y), (-1, 12.45)):
            wall = m.wall((-11.415*sign, end), (11.415*sign, end))
            for i in range(18):
                s = 1.045+1.22*i
                last = sign == 1 and i == 17
                center = s-.17 if last else s
                wall.panel(center, z+.65, .785 if last else 1.125, 2.34,
                           room_window("617780", sign*(s-11.415), end, z+.65))
                if m.detail:
                    wall.panel(center, z+2.36, .81 if last else 1.15, .06, zinc, .06)
            span = 22.13 if sign == 1 else 22.83
            wall.box(span/2, z+h-.23, span, .26, .23, copper, .055)
        if m.detail:
            for i in range(19):
                m.box(min((i-9)*1.22, 10.68), y-.062, z, .069, .125, h-.23, zinc)

    # Split deck with central stair and equipment spine, raised rooflights.
    m.box(-11.29, 1.75, 30.29, .22, 21.4, .48, zinc)
    side = outline(-11.415, -8.95, 11.415, 12.45, -11.415)[1:5]
    rim = [(x-.015, y) for x, y in side]
    rim += [(10.713, 12.21), (10.493, 12.21)]
    rim += [(x-.235, y) for x, y in reversed(side)]
    m.prism(rim, 30.29, 30.77, zinc)
    m.box(11.29, 12.16, 30.29, .22, .58, .48, zinc)
    for y in (-8.82, 12.32):
        end = 10.49 if y < 0 else 11.175
        m.box((end-11.175)/2, y, 30.29, end+11.175, .22, .48, zinc)
    m.box(0, 3.3, 30.29, 3.28, 17.7, 2.55, "958879", top="b7aea0")
    m.box(-2.33, -.62, 30.29, 1.38, 5.68, 2.46, "958879")
    for x, y, w, d in ((-6.35, 7.25, 1.68, 7.4), (5.45, 3.56, 3.35, 2.9)):
        m.box(x, y, 30.29, w, d, .36, zinc)
        m.box(x, y, 30.65, w-.18, d-.18, .16, glass("758890"))
        if m.detail:
            for k in range(-2, 3):
                m.box(x, y+k*d/6, 30.81, w-.15, .064, .05, light)
    for x, y in ((-.78, 6), (.78, 6), (0, 10.4)):
        m.box(x, y, 32.84, 1.25, 1.56, .81, "877e72")
        if m.detail:
            m.column(x, y, 33.65, .48, .09, "414b4d", 10)
        else:
            m.box(x, y, 33.65, .86, .86, .09, "414b4d")
    for x, y in ((-9.8, -5), (8.8, -4.5), (9.6, 6.7), (6.3, 9.93)):
        m.box(x, y, 30.29, 1.42, 2.18, .51, "855f49")
        m.box(x, y, 30.8, 1.27, 2.03, .67, "65744b")
