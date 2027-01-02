"""115 Remsen, facing the south side of the block from a raised stoop."""
from art import brick, glass, metal, room_window

PLACE = dict(name="115 Remsen Street", at=[-73.99371418, 40.6940988],
             angle=-19.525187, group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[.22, -8.3, 7.6, 20.48, 56, 44], frame=360, detail=54)

F = -10.938
B = 3.19
bays = (-2.05, .32, 2.66)
brown = "ab7963"
edge = "855845"
lip = "c39477"
iron = metal("343538")
wood = "432c26"
slate = metal("484347")
roof = "bebdb6"


def sash(m, wall, s, z, w, h, front=False):
    assert w > .32 and h > .45 and w/2 < s < wall.length-w/2
    tint = room_window("466073" if z < 10 else "597184", *wall.pt(s, z))
    wall.panel(s, z, w, h, "352e2e", .028)
    wall.panel(s, z+.09, w-.18, h-.18, tint, .061)
    wall.panel(s, z+h*.49, w-.14, .075, iron, .092)
    wall.box(s, z-.12, w+.18, .21, .12, lip, .07)
    if m.detail:
        for sign in (-1, 1):
            wall.box(s+sign*(w/2-.04), z, .08, .105, h, iron, .045)
        wall.box(s, z+h, w+.11, .15, .09, edge, .055)
        if front:
            wall.box(s, z-.17, w+.06, .16, .05, edge, .05)
            wall.panel(s, z+h-.23, w-.21, .1, "888581", .095)


def entrance(m):
    x = bays[0]
    def piece(dx, z, w, d, h, color):
        m.box(x+dx, F-d/2, z, w, d, h, color)

    piece(0, 2.16, 1.73, .075, 3.59, "312628")
    for sign in (-1, 1):
        u = sign*.36
        piece(u, 2.18, .68, .115, 2.82, wood)
        if m.detail:
            for z, h in ((2.34, .7), (3.21, 1.59)):
                piece(u, z, .5, .144, h, "764837")
                piece(u, z+.06, .39, .166, h-.12, "54362a")
            piece(sign*.1, 3.2, .055, .21, .3, metal("b8874d"))
        j = sign*.94
        piece(j, 2.16, .37, .46, .43, edge)
        piece(j, 2.59, .27, .33, 2.37, "97664f")
        piece(j, 4.96, .38, .46, .18, lip)
        piece(j, 5.14, .32, .54, .43, edge)
        piece(j, 5.57, .4, .62, .18, lip)
        if m.detail:
            piece(j, 2.71, .14, .37, 2.14, brown)
            m.beam((x+j, F-.32, 4.83), (x+j, F-.56, 5.57), .115, brown, 8)
    piece(0, 5.08, 1.4, .135, .5, glass("354449"))
    piece(0, 5.75, 2.36, .63, .18, edge)
    piece(0, 5.93, 2.55, .73, .11, lip)
    for y in (F-.57, F):
        m.tri((x-1.23, y, 6.04), (x+1.23, y, 6.04), (x, y, 6.68), brown)
    for sign in (-1, 1):
        a = (x+sign*1.27, F-.62, 6.04)
        b = (x, F-.62, 6.7)
        m.quad(a, b, (x, F, 6.7), (a[0], F, 6.04), edge)
        m.beam(a, b, .093, lip, 6)
        if m.detail:
            m.beam((x+sign*.81, F-.58, 6.14), (x, F-.58, 6.55), .043, edge, 5)

    # Twelve risers up to a shallow landing, flanked by ironwork.
    m.box(x, F-.61, 0, 2.18, 1.22, 2.16, edge)
    for i in range(11):
        y = F-1.36-i*.28
        h = (11-i)*.18
        m.box(x, y, 0, 2.18, .28, h, "956a55")
        if m.detail:
            m.box(x, y-.145, h-.053, 2.21, .067, .053, lip)
    for sign in (-1, 1):
        t = x+sign*1.015
        m.box(t, F-4.29, 0, .31, .36, .78, edge)
        m.box(t, F-4.29, .78, .38, .42, .12, lip)
        m.beam((t, F, 3.08), (t, F-1.2, 3.08), .057, iron)
        m.beam((t, F-1.2, 3.08), (t, F-4.29, .9), .057, iron)
        for i in range(0, 11, 1 if m.detail else 5):
            m.column(t, F-1.32-.28*i, 1.96-.18*i, .036, 1.04-.017*i, iron, 5)
        for d in (.36, .83, 1.18):
            m.column(t, F-d, 2.16, .043, .92, iron, 5)


def rooftop(m):
    for x in (-3.46, 3.92):
        m.box(x, -3.87, 15.5, .19, 14.1, .28, edge, top="b4aca0")
    m.box(.23, 3.08, 15.5, 7.16, .2, .22, "948e87")
    m.box(.23, -8.55, 15.5, 6.85, 4.23, .075, "dedbd2")
    # Pale front flashing, darker service zone behind.
    if m.detail:
        for x in (-2.05, .32, 2.66):
            for dx in (-.61, .61):
                m.box(x+dx, -8.58, 15.575, .075, 3.97, .055, "aaa9a4")
    for x, y, w, d in ((-2.12, -2.92, 1.13, 2.18), (1.25, -.84, 1.36, 1.55)):
        m.box(x, y, 15.5, w, d, .18, slate)
        m.box(x, y, 15.68, w-.14, d-.14, .61, metal("a4a49f"))
        m.column(x, y, 16.29, .38, .06, iron, 10)
        if m.detail:
            for i in range(-2, 3):
                m.box(x+i*.12, y, 16.35, .04, .53, .03, metal("797c79"))
    for x in (-.97, .56):
        m.box(x, -2.86, 15.5, .44, 5.71, .39, metal("858583"))
    m.box(-.205, .25, 15.5, 1.97, .52, .39, metal("858583"))
    m.box(3.35, -4.92, 15.5, .76, 1.51, 1.01, brick("916250"))
    m.box(3.35, -4.92, 16.51, .87, 1.64, .15, "b1aaa1")


def build(m):
    rear = [(4.025, 7.419), (3.412, 7.419), (3.338, 7.723),
            (3.201, 8.004), (3.007, 8.249), (2.766, 8.446),
            (2.488, 8.585), (-.776, 8.752), (-.038, 9.858),
            (-.04, 13.365), (-3.576, 13.365)]
    left, right = (-3.572, B), (4.027, B)
    main = [(-3.566, F), (4.033, F), right, left]
    masonry = brick("946351")
    m.prism([left, right]+rear, 0, 7.1, masonry, cap="95918a")
    m.prism(main, 0, 15.5, masonry, cap=roof)
    face = m.wall(*main[:2])
    face.panel(3.799, 0, 7.598, 2.15, edge, .012)
    face.panel(3.799, 2.15, 7.598, 12.85, brown, .012)
    face.box(3.8, 2.07, 7.57, .22, .18, lip, .08)
    for x in bays:
        for z, w, h in ((.55, 1.17, 1.18), (2.8, 1.39, 3.07),
                        (7.4, 1.28, 2.6), (11.4, 1.23, 2.22)):
            if x == bays[0] and z < 7:
                continue
            sash(m, face, x+3.566, z, w, h, True)
            if m.detail and z < 1:
                for i in range(-3, 4):
                    face.box(x+3.566+.14*i, z, .032, .055, h, iron, .146)
    entrance(m)
    face.box(3.8, 14.55, 7.56, .28, .59, slate, .1)
    face.box(3.8, 15.14, 7.57, .79, .24, iron, .36)
    face.box(3.8, 15.38, 7.58, .9, .12, metal("655950"), .43)
    for s in (.34, 2.64, 4.99, 7.24):
        for offset in (-.111, .111):
            face.box(s+offset, 14.33, .158, .55, .81, iron, .265)
            if m.detail:
                face.box(s+offset, 14.83, .174, .22, .31, slate, .61)
    if m.detail:
        for i in range(28):
            face.box(.155+i*.27, 15.005, .115, .12, .135, "76675b", .312)
    rooftop(m)
    back = m.wall(right, left)
    for s in (1.32, 3.72, 6.14):
        for z in (7.8, 11.89):
            sash(m, back, s, z, 1.15, 2.14)
    for a, b in ((rear[6], rear[7]), (rear[9], rear[10])):
        wall = m.wall(a, b)
        for s in (.84, wall.length-.84):
            for z in (.85, 4.22):
                sash(m, wall, s, z, .98, 1.91)
    m.box(-1.82, 11.57, 7.1, 3.46, 3.43, .09, "cbc6ba")
