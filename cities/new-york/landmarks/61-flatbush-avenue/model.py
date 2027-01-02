"""Through store between Flatbush Avenue and Rockwell Place."""
from art import brick, glass, metal, room_window

NW = (-11.4328, -.053)
SW = (-8.555, -5.2801)
SE = (10.3401, -.3439)
NE = (9.7119, 5.4709)
LOT = [NW, SW, SE, NE]
PLACE = dict(name="61 Flatbush Avenue", at=[-73.97933654, 40.6871332],
             group="building", view=[-7, -1.9, 8.3, 20.3, 53, 38],
             replace=[[0, 0, 2, 2]])

sage = "9cae9e"
iron = metal("354040")
zinc = metal("858d86")
cream = "e0dcd0"


def upper(m, wall, front):
    # Leave real openings in the finish and turn each reveal back to the sash.
    finish = sage if front else brick("a3785e")
    width = wall.length
    span = 1.77 if front else 1.39
    centres = [width*.27, width*.73]
    def skin(a, b, z, high):
        wall.panel((a+b)/2, z, b-a, high-z, finish, 0)

    low = 4.65
    for z in (5.6, 9.65 if front else 9.75):
        h = 2.56 if front else 2.14
        skin(0, width, low, z)
        left = 0
        for s in centres:
            a, b = s-span/2, s+span/2
            skin(left, a, z, z+h)
            left = b
            corners = [(a,z), (b,z), (b,z+h), (a,z+h)]
            for p, q in zip(corners, corners[1:]+corners[:1]):
                m.quad(wall.pt(*p), wall.pt(*q), wall.pt(*q,-.22),
                       wall.pt(*p,-.22), "69786c" if front else "805847")
            wall.panel(s, z, span, h, iron, -.22)
            pane = room_window("55727a", *wall.pt(s,z))
            wall.panel(s, z+.1, span-.2, h-.2, pane, -.185)
            wall.box(s, z+h*.51, span, .14, .105, iron, -.14)
            wall.box(s, z-.09, span+.12, .32, .09, zinc, -.035)
            if m.detail:
                for x in (a+.08,b-.08):
                    wall.box(x, z+.04, .055, .11, h-.08, metal("505956"), -.115)
                wall.panel(s, z+h-.38, span-.24, .26, "87948e", -.14)
                wall.box(s, z+h*.51+.11, span-.16, .075, .035, zinc, -.09)
        skin(left, width, z, z+h)
        low = z+h
    skin(0, width, low, 14.4)


def shop(m, w):
    c = w.length/2
    w.panel(c, 0, w.length, 4.65, iron, 0)
    # Narrow security gate, metal jamb and three smoked display lights.
    w.box(.72, .04, 1.08, .12, 2.86, zinc, .015)
    w.panel(.72, .18, .9, 2.5, "555957", .11)
    for x in (.095, 1.36, w.length-.12):
        w.box(x, 0, .18, .22, 3.12, "bfbeb0", .045)
    for i in range(3):
        s = 2.16+1.4*i
        w.panel(s, .29, 1.31, 1.83, glass("394959"), .046)
        w.panel(s, 2.23, 1.31, .69, room_window("596673", *w.pt(s,2.23)), .046)
        w.panel(s, 1.06, 1.31, .22, "405e8a", .085)
        if m.detail:
            w.box(s, .07, 1.33, .13, .18, metal("4a4841"), .025)
            w.box(s, 2.14, 1.36, .14, .056, zinc, .026)
    w.box(c, 3.02, 5.75, .54, 1.52, cream, .24)
    w.box(c, 4.55, 5.79, .62, .10, zinc, .26)
    w.panel(c, 3.49, 5.7, .085, "903a39", .55)
    if m.detail:
        for i in range(15):
            w.panel(.72, .23+i*.16, .88, .035, "969890", .15)
        for i in range(4):
            w.box(1.46+i*1.4, .26, .06, .16, 2.72, iron, .05)
        for z in (3.07, 4.44):
            w.box(c, z, 5.73, .09, .052, metal("aa4941"), .54)
        w.box(.71, 2.77, 1.12, .45, .22, metal("abaea2"), .19)


def build(m):
    front, south, back, north = m.walls(LOT)
    for side in (south,north):
        side.panel(side.length/2, 0, side.length, 14.4, brick("966b57"), 0)
    upper(m, front, True)
    upper(m, back, False)
    shop(m, front)
    back.panel(back.length/2, 0, back.length, 4.65, brick("936852"), 0)
    back.box(2, .02, 3.24, .15, 3.2, metal("747a76"))
    back.box(4.75, 0, 1.19, .18, 2.55, iron)
    back.panel(4.75, 1.32, .75, .86, glass("45616a"), .13)
    back.box(2, 3.22, 3.43, .36, .33, zinc)
    if m.detail:
        for i in range(17):
            back.panel(2, .16+i*.17, 3.1, .044, "525d5b", .115)
        back.box(4.36, .94, .065, .17, .36, zinc, .14)

    # Registered CityGML step, flush at the north and east edges.
    step = [(4.82,1.04), back.xy(back.length*.52), NE, north.xy(5.83)]
    m.cap([NW, SW, SE, step[1], step[0], step[3]], 14.4, "e1dfd5")
    m.prism(step, 14.4, 18.2, "b5afa0", cap="e9e6da")
    for w, end in ((front,front.length), (south,south.length),
                   (back,back.length*.52), (north,north.length)):
        start = 5.83 if w is north else 0
        w.box((start+end)/2, 14.4, end-start-.09, .14, .19, zinc, -.08)
    head = m.wall(step[3],step[0])
    head.box(1.46,14.41,1.12,.16,2.34,iron)
    head.panel(1.46,14.49,.97,2.16,"798785",.12)
    vent = m.wall(step[0],step[1])
    vent.box(3.46,15.8,1.32,.17,.93,zinc)
    if m.detail:
        for i in range(6):
            vent.panel(3.46,15.88+i*.14,1.22,.06,iron,.13)
        for w in m.walls(step):
            w.box(w.length/2,18.02,w.length-.05,.11,.14,zinc,.015)
        for s in (3.4, 8.8, 13.9):
            south.box(s,14.4,.65,.67,.13,zinc,-.81)
            m.column(*south.xy(s,-.81),14.53,.16,.37,iron,8)
            m.column(*south.xy(s,-.81),14.9,.24,.08,zinc,8)
    south.box(11.55,14.4,1.96,.91,.42,"aaa99e",-1)
    south.box(11.55,14.82,1.83,.8,.12,cream,-1)
