"""Montague Street, facing the north sidewalk across the carriageway."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="150 Montague Street", group="building",
             at=[-73.99332038, 40.69430747], angle=-19.970605,
             replace=[[0, 0, 1.6, 1.6]], frame=390,
             view=[-.33, 10.7, 8.4, 20.65, 62, -178])


def build(m):
    # Street runs along local X. Looking in, the west entrance is on the right.
    east, west = (3.4886, 11.4056), (-4.1805, 11.4056)
    back, corner = (-4.1732, -5.3762), (3.496, -5.7032)
    joint, neck = (.4824, -5.3762), (.4825, -5.7032)
    tail = [(-1.4726, -13.8516), (3.4996, -13.8516), corner, neck,
            (.4831, -6.8047), (-1.4757, -6.8046)]
    brown, sand, shadow = "996e5c", "cca58b", "714e43"
    steel, black = metal("c7c6b9"), metal("302f31")
    side = brick("966552")
    m.cap(tail, 4.4, "bfbdb4")
    for a, b in zip(tail, tail[1:] + tail[:1]):
        if a != corner:
            m.quad((*a, 0), (*b, 0), (*b, 4.4), (*a, 4.4), side)
    main = [back, joint, neck, corner, east, west]
    m.cap(main, 15.92, "d2cec3")
    for a, b in zip(main, main[1:] + main[:1]):
        base = 4.4 if a == neck else 0
        m.quad((*a, base), (*b, base), (*b, 15.92), (*a, 15.92),
               brown if a == east else side)

    f = m.wall(east, west)
    mid = f.length / 2

    def band(s, z, width, height, depth, paint):
        f.box(s, z, width, depth + .03, height, paint, (depth - .03)/2)

    def glazing(s, z, w, h, paint, frame, kick=0):
        assert w > .16 and h > kick + .16
        band(s, z, w, h, .053, frame)
        f.panel(s, z + .075 + kick, w - .15, h - .15 - kick, paint, .077)

    # Narrow central shop door, display lights and independent vestibule.
    for s, w, color in [(1.57, 1.68, glass("537075")),
                        (2.945, 1.07, glass("465963")),
                        (4.32, 1.68, window("60767a"))]:
        glazing(s, .025, w, 3.22, color, black, .41)
    glazing(6.48, .03, 1.72, 3.02, glass("384853"), black, .1)
    band(6.48, 2.48, 1.69, .09, .105, black)
    band(6.12, .08, .065, 2.39, .11, black)
    if m.detail:
        for s in (2.52, 6.23):
            band(s, .89, .04, .52, .14, metal("c8a66b"))
        for i in range(1, 8):
            for s, w in ((.35, .69), (5.39, .42), (7.52, .25)):
                f.panel(s, .46*i, w, .018, shadow, .016)
        band(6.47, .02, 1.83, .08, .23, "a56f57")

    band(mid, 3.96, 7.63, .22, .58, metal("877e73"))
    for z in (3.96, 4.12):
        band(mid, z, 7.59, .052, .62, steel)
    if m.detail:
        for i in range(18):
            m.column(*f.xy(.43 + i*.40, .45), 3.928, .07, .032, "eee2ca", 8)

    # Picture glass and narrower companion above the two ground openings.
    for s, w in ((2.945, 4.48), (6.48, 1.66)):
        glazing(s, 4.18, w, 3.16, glass("64808d"), steel)
        if m.detail:
            band(s, 6.71, w-.1, .054, .098, steel)
            for dx in (-w*.24, w*.24):
                band(s+dx, 4.23, .032, 3, .087, metal("87989a"))
    band(mid, 7.66, 7.6, .15, .14, shadow)
    band(mid, 7.81, 7.64, .11, .21, sand)

    # Upper brownstone sash, stepped hoods and sill ears.
    for z, h in ((8.45, 2.52), (12.23, 2.07)):
        for s in (1.39, mid, 6.28):
            glazing(s, z, 1.35, h, room_window("435967", *f.pt(s, z)), black)
            band(s, z+h*.49, 1.3, .065, .105, "a4806c")
            band(s, z-.15, 1.62, .15, .22, sand)
            band(s, z+h, 1.66, .21, .18, "ba9079")
            if m.detail:
                band(s, z+h+.21, 1.83, .087, .257, sand)
                for sign in (-1, 1):
                    band(s+sign*.732, z, .107, h, .11, "b58c76")
                    band(s+sign*.728, z+h-.35, .144, .35, .15, sand)
                    band(s+sign*.647, z-.32, .15, .17, .155, "bc9076")
    for z, h, d, tint in ((14.94, .13, .15, shadow), (15.07, .45, .12, "896150"),
                          (15.52, .17, .39, "bb9279"), (15.69, .15, .47, shadow),
                          (15.84, .14, .54, "d3b099")):
        band(mid, z, 7.65, h, d, tint)
    for i in range(10):
        s = .325+i*.78
        band(s, 15.08, .19, .44, .31, "c09981")
        if m.detail:
            band(s, 15.31, .24, .2, .37, sand)
            if i < 9:
                for dx in (.205, .39, .575):
                    band(s+dx, 15.39, .09, .13, .2, sand)

    for wall, bays, tiers in [(m.wall(back, joint), (1.09, 3.25), (5, 8.6, 12.3)),
                              (m.wall(neck, corner), (1.6,), (5, 8.6, 12.3)),
                              (m.wall(*tail[:2]), (1.25, 3.62), (1.2,))]:
        for z in tiers:
            for s in bays:
                wall.box(s, z, 1.18, .075, 2, black, .02)
                wall.panel(s, z+.08, 1.02, 1.84, room_window("566873", *wall.pt(s, z)), .08)
                if m.detail:
                    wall.box(s, z-.12, 1.39, .18, .12, sand)
                    wall.box(s, z+.96, 1.12, .14, .064, steel, .04)

    # Low membrane wing, front roof recess and pale back roof with service group.
    for x in (-1.34, 3.36):
        m.box(x, -10.27, 4.4, .19, 6.99, .26, "926d5a")
    m.box(1, -13.71, 4.4, 4.43, .19, .26, "926d5a")
    for x in (-4.04, 3.35):
        m.box(x, 3, 15.92, .2, 16.7, .38, shadow)
    m.box(-.345, 11.24, 15.92, 7.17, .25, .38, "b39782")
    m.box(-.345, 9.13, 15.92, 7.15, 3.89, .04, "564745")
    m.box(-.345, 6.53, 15.92, 7.13, 1.25, .34, "949291")
    m.box(-.345, 1.13, 15.92, 7.13, 9.5, .28, "d6d3cd")
    for x, y, size in ((-2.76, 3.18, 1.19), (-1.35, 3.24, .94), (1.96, 1.65, .86)):
        m.box(x, y, 16.2, size, size, .58, metal("9a9992"))
        m.column(x, y, 16.78, .36*size, .1, black, 12)
        m.column(x, y, 16.88, .11, .025, steel, 8)
        if m.detail:
            for i in range(4):
                m.box(x, y+size*.5, 16.28+.11*i, size*.83, .07, .04, steel)
    if m.detail:
        for i in range(13):
            m.box(-3.58+i*.54, 9.13, 15.96, .03, 3.82, .025, "7e6860")
        for x in (-2.76, -1.35):
            m.box(x, .1, 16.2, .15, 5.45, .14, steel)
