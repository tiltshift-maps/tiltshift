from art import brick, glass, metal, room_window

PLACE = dict(name="144 Wythe Avenue", at=[-73.9598477, 40.72032153],
             angle=50.746, group="building", replace=[[0, 0, 3, 5]],
             view=[0, -5.7, 7.7, 20.24, 51, -67])

iron = metal("303439")
copper = metal("43514e")
stone = "a66c56"
edge = "c18c72"
shade = "503b36"
paper = "e0dbce"
W, D = 3.8215, 8.3125


def build(m):
    m.box(0, 0, 0, 2*W, 2*D, 15.58, brick("a44f3d"), top=paper)
    front = m.wall((0, -D), (W, -D))
    back = m.wall((0, D), (-W, D))
    for wall in (front, back):
        street = wall is front
        wall.box(0, 0, 7.63, .12, .69, iron if street else shade)
        for floor, z in enumerate((1.28, 4.97, 8.48, 11.99)):
            h = (2.31, 2.24, 2.15, 2.02)[floor]
            for i, x in enumerate((-2.96, -1.33 if not floor else -.99,
                                   1.33 if not floor else .99, 2.96)):
                pane = room_window(("52707a", "415963", "617984")[(floor+i)%3],
                                   *wall.pt(x, z))
                wall.box(x, z, .97, .105, h, shade)
                wall.panel(x, z+.075, .835, h-.15, pane, .082)
                wall.box(x, z-.12, 1.13, .29, .12, stone)
                if street:
                    wall.box(x, z+h, 1.14, .23, .23, stone)
                    # Slightly raised centre to each carved brownstone head.
                    wall.model.tri(wall.pt(x-.57, z+h+.23, .115),
                                   wall.pt(x+.57, z+h+.23, .115),
                                   wall.pt(x, z+h+.31, .115), stone)
                if m.detail:
                    wall.box(x, z+h*.51, .92, .108, .065, iron, .061)
                    for side in (-1, 1):
                        wall.box(x+side*.436, z+.04, .059, .105, h-.08, iron, .05)
                        if street:
                            wall.box(x+side*.446, z-.23, .112, .23, .11, stone)
                    if street:
                        wall.box(x, z+h+.015, 1.17, .28, .045, edge)
                        r = z+h+.155
                        for k in (-.29, 0, .29):
                            wall.model.quad(*(wall.pt(x+k+a, r+b, .143)
                                              for a, b in ((0,-.073),(.09,0),(0,.073),(-.09,0))), shade)
                        if floor == 0:
                            for k in range(-3, 4):
                                wall.box(x+k*.117, z, .028, .055, h, iron, .14)
                            for a in (.14, 1.17, 2.19):
                                wall.box(x, z+a, .95, .16, .04, iron, .114)
                    if (street and (floor,i) in [(1,0),(2,2)]) or (not street and (floor,i)==(3,1)):
                        wall.box(x, z+.025, .65, .49, .35, "bcb8ad", .19)
                        for j in range(4):
                            wall.panel(x, z+.076+j*.068, .52, .036, iron, .46)

    # Central vestibule and paired basement guards.
    front.box(0, .36, 1.32, .16, 3.23, shade)
    front.box(0, 3.59, 1.43, .24, .27, stone)
    front.box(0, .44, 1.11, .16, 3.10, iron, .055)
    front.panel(0, 2.85, .94, .55, glass("516163"), .17)
    for x in (-.245,.245):
        front.panel(x, 1.19, .398, 1.46, glass("39505a"), .17)
        if m.detail:
            front.panel(x, .58, .38, .47, copper, .17)
            front.box(x*.35, 1.27, .047, .16, .38, metal("ceac73"), .18)
    for i in range(3):
        front.box(0, i*.15, 1.48, 1.47-i*.33, .15, "978378", .735-i*.165)
    for sign in (-1, 1):
        front.box(sign*2.24, 0, 2.95, 1.23, .11, "786964", .603)
        for j in range(5 if not m.detail else 19):
            x = sign*(.8+2.88*j/(4 if not m.detail else 18))
            front.box(x, .1, .046, .05, .89, iron, 1.15)
        for z in (.23,.92):
            front.box(sign*2.24, z, 2.95, .082, .063, iron, 1.15)
            for x in (.8,3.68):
                front.box(sign*x, z, .064, 1.14, .058, iron, .57)
        front.panel(sign*2.42, .135, 1.31, .433, glass("263336"), .09)

    # Pressed cornice with five consoles, inset fields and dentils.
    front.box(0, 14.57, 7.63, .37, .96, copper)
    for z, d, h in ((14.52,.52,.10),(15.22,.64,.12),(15.34,.86,.15),(15.49,1.01,.12)):
        front.box(0, z, 7.64, d, h, iron)
    for i in range(5):
        x = (i-2)*1.77
        front.box(x, 14.39, .18, .56, .83, iron)
        front.box(x, 15.01, .26, .76, .21, copper)
        if m.detail and i<4:
            front.panel(x+.885, 14.75, 1.33, .34, iron, .22)
            front.panel(x+.885, 14.81, 1.22, .22, metal("59625a"), .251)
            for j in range(6):
                front.box(x+.26+.25*j, 15.12, .104, .49, .10, copper)

    for sign in (-1,1):
        m.box(sign*(W-.098), 0, 15.58, .196, 2*D, .21, "b1a698")
    m.box(0, D-.112, 15.58, 2*W-.392, .224, .21, "b1a698")
    m.box(0, -.48, 15.58, .98, 1.18, .26, "86796a", top=glass("675c54"))
    for x,y in ((.03,1.04),(-1.04,6.72),(2.71,-5.99)):
        m.column(x,y,15.58,.14,.54,iron,8)
        m.column(x,y,16.12,.205,.099,copper,8)
    if m.detail:
        for x in (-.46,0,.46):
            m.box(x,-.48,15.84,.06,1.18,.065,"c6bcac")
        for i in range(-3,4):
            m.box(i*1.05,0,15.57,.037,15.5,.036,"cfc7ba")
