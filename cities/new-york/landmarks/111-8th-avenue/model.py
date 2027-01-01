from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="111 Eighth Avenue", at=[-74.003210835, 40.741366447],
             group="building", angle=-28.874868, replace=[[0, 0, 6, 6]],
             view=[0, 0, 36, 17.26, 55, 70])

W, D = 121.57, 31.19
stone = ashlar("ded3bf")
coping = "eadcc4"
clay = brick("ae7155")
roof = "928b81"
sash = metal("363940")
bronze = metal("ac8653")


def paired(edge):
    # South profile followed by its return along 16th Street.
    return edge + [(x, -y) for x, y in reversed(edge)]


def build(m):
    base = paired([(-W, -D), (W, -D)])
    m.prism(base, 0, 10, stone, cap=False)
    for wall in m.walls(base):
        avenue = wall.length < 70
        count = 9 if avenue else 35
        span = wall.length / count
        for j in range(count):
            s = (j+.5)*span
            entry = avenue and j == 4
            dock = not avenue and j in (5, 6, 16, 17, 18, 28, 29)
            width = span*(.92 if dock else .74)
            wall.panel(s, .35, width, 8 if entry else 7.6,
                       glass("38444a" if not dock else "292d32"), .08)
            if not m.detail:
                continue
            trim = bronze if avenue else sash
            if entry:
                for sign in (-1, 1):
                    wall.box(s+sign*3, 0, .62, .6, 9.3, coping, .18)
                wall.box(s, 8.35, 5.45, .42, .88, bronze, .15)
                wall.box(s, 9.28, 7.2, .85, .36, coping, .29)
                wall.panel(s, 3.4, width, 4.8, metal("b79a64"), .15)
            elif dock:
                wall.panel(s, 5.2, width, 2.75, metal("625c54"), .14)
                wall.box(s, 5, span, 1.1, .24, sash, .44)
                continue
            else:
                wall.panel(s, 4, width, 1.12, trim, .14)
            for dx in (-1, 1):
                wall.panel(s+dx*width/6, .35, .14, 7.6, trim, .21)
        if m.detail:
            wall.panel(wall.length/2, 9.72, wall.length, .28, coping, .09)

    def stage(edge, z, top, floors):
        ring = paired(edge)
        m.prism(ring, z, top, clay, cap=roof)
        for wall in m.walls(ring):
            length = wall.length
            if m.detail and length > 1:
                wall.panel(length/2, top-.22, length, .22, coping, .1)
            if length < 4:
                continue
            bays = round(length/6.95)
            width = length/bays
            for i in range(bays):
                s = width*(i+.5)
                x, y = wall.xy(s)
                # Keep the same pier rhythm through changes in the street wall.
                index = round(x/6.95) if abs(wall.cs) > .9 else round(y/6.95)
                split = index % 2 == 0
                if m.detail and not split:
                    wall.panel(s, z, width*.93, top-z-.24, brick("985f48"), .065)
                for floor in range(floors):
                    pitch = (top-z)/floors
                    sill = z + floor*pitch + .84
                    height = pitch*.61
                    paint = room_window("485561" if split else "526371", x, y, sill)
                    size = width*(.63 if split else .75)
                    wall.panel(s, sill, size, height, paint, .14)
                    if m.detail:
                        if split:
                            wall.panel(s, sill, width*.19, height, clay, .22)
                        else:
                            for sign in (-1, 1):
                                wall.panel(s+sign*size/6, sill, .115, height, sash, .23)
                        for fraction in (.33, .67):
                            wall.panel(s, sill+fraction*height, size, .095, sash, .18)

    # Four recessed sections on each long elevation, then a deeper second terrace.
    stage(base[:2], 10, 29.7, 5)

    def middle(depth, recess):
        row = []
        for a, b in [(-72, -52.4), (-30.1, -10.8), (11.5, 31), (53, 72)]:
            row.extend([(a, -depth), (a, -depth+recess),
                        (b, -depth+recess), (b, -depth)])
        return row

    shoulder = [(-W, -D), (-72, -D)]
    east = [(72, -D), (W, -D)]
    stage([(-W, -D)] + middle(D, 1.5) + [(W, -D)], 29.7, 34, 1)
    stage(shoulder + [(-72, -22.5), (72, -22.5)] + east, 34, 48, 3)
    west = [(-W, -24.6), (-120, -24.6), (-120, -28), (-118, -30),
            (-114.7, -30), (-114.7, -D), (-78.7, -D), (-78.7, -24.6),
            (-72, -24.6)]
    corner = [(72, -23), (77, -23), (77, -25), (79.6, -27), (86.4, -27)]
    stage(west + [(-72, -22.5)] + corner + [(86.4, -D), (108.5, -D),
          (108.5, -27), (115, -27), (117.6, -24.5), (117.6, -10.8),
          (W, -10.8)], 48, 52.5, 1)
    upper = corner + [(86.4, -28.4), (108.5, -28.4), (108.5, -27),
                      (115, -27), (117.6, -24.5)]
    stage(west + [(-72, -22.5)] + upper, 52.5, 57, 1)
    stage(west + middle(22.5, 1.5) + upper[1:], 57, 61.1, 1)
    stage([(-120.7, -18), (-114.6, -18), (-114.6, -24.6), (-108, -24.6),
           (-108, -30.6), (-85.5, -30.6), (-85.5, -24.6), (-79, -24.6),
           (-79, -22.5), (-72, -22.5), (-72, -20), (-65.7, -15.4),
           (66.2, -15.4), (72, -20), (72, -22.4), (86.5, -22.4),
           (86.5, -25.4), (108.4, -25.4), (108.4, -21.4),
           (115.6, -21.4)], 61.1, 70.7, 2)

    crown = paired([(-114.5, -14), (-107.4, -21.3), (-86, -21.3),
                    (-79.2, -14), (-72, -14), (-72, -7), (-65.4, -7)])
    m.prism(crown, 70.7, 76.8, clay, cap=roof)

    def plant(x, y, w, d, z, top, color):
        m.box(x, y, z, w, d, top-z, color, top="c5bfb2", bottom=False)
        if m.detail:
            for sign in (-1, 1):
                wall = m.wall((x-sign*w/2, y-sign*d/2), (x+sign*w/2, y-sign*d/2))
                for j in range(round(w/4)):
                    wall.panel((j+.5)*w/round(w/4), z+.65, 2.6, top-z-1.4, sash, .09)

    plant(-100, 0, 14.5, 15.5, 76.8, 89.6 if m.detail else 90.1, clay)
    for x, y, w, d, h in [(-35, -9, 22.7, 12.8, 81.8), (0, 0, 22, 15, 81.4),
                           (-50.7, 9.8, 11, 10.2, 75.7), (27.8, 10.7, 20.5, 8.4, 75.7),
                           (94, 0, 42, 24, 80)]:
        plant(x, y, w, d, 70.7, h, "998f80")
    for sign in (-1, 1):
        plant(97.5, sign*16.5, 29, 9, 70.7, 75.7, "887f76")
    plant(89.5, -18, 9.4, 5.2, 75.7, 80.6, "887f76")
    if m.detail:
        # Ribbed screens over the east plant and a recessed-looking west tank roof.
        m.box(89, 0, 80, 25, 22, .24, metal("555759"), bottom=False)
        for i in range(12):
            m.box(77.5+i*2, 0, 80.24, .25, 22, .19, "aca99c", bottom=False)
        m.column(90, 0, 80.24, 3.2, 81.9-80.24, "bcb8a9", 12)
        m.column(90, 0, 81.9, 2, .4, sash, 12)
        for sign in (-1, 1):
            m.box(-100, 7.1*sign, 89.6, 14.5, 1.3, .5, coping, bottom=False)
            m.box(-100+sign*6.7, 0, 89.6, 1.1, 12.9, .5, coping, bottom=False)
            for i in range(8):
                m.box(-47+i*13, sign*26.5, 34, 8, 2.2, 1.45,
                      "aea99f", top="706f69", bottom=False)
        for i in range(4):
            m.box(-43.5+5.6*i, -9, 81.8, 3, 8, .7, "a9a69e",
                  top="656668", bottom=False)
        for x, y, z, count in [(-110, -10, 76.8, 4), (-86, -11, 76.8, 5),
                                (-19, -12, 70.7, 6), (45, -12, 70.7, 6),
                                (59, -12, 70.7, 6), (110, -8, 80, 4)]:
            for i in range(count):
                cy = y+i*4.4
                m.box(x, cy, z, 4, 4, 2, metal("b3b5ad"), bottom=False)
                m.column(x, cy, z+2, 1.55, .25, sash, 8)
        for sign in (-1, 1):
            for j in range(14):
                m.box(-51+j*7.7, sign*18.2, 61.1, 6.9, 3.4, 2.3,
                      metal("a8a69d"), top="555c5c", bottom=False)
