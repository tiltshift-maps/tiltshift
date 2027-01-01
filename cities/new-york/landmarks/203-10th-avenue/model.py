"""Corner walk-up. Local X runs east along West 22nd."""
from art import brick, metal, glass, room_window, warm, ashlar

PLACE = dict(name="203 Tenth Avenue · Highline 22", group="building",
             at=[-74.00485605, 40.747244], angle=-28.42217,
             replace=[[0, 0, 2, 2]], view=[1, -1, 8.6, 20.05, 60, -27])

iron = metal("303237")
cap = metal("694438")
trim = "864f40"
frame = "392f30"
stone = ashlar("c3b6a2")


def upper(m, wall, bays):
    mid = wall.length / 2
    for floor in range(4):
        z = 4.45 + floor * 3.02
        for dz in (0, 1.53):
            wall.panel(mid, z+dz, wall.length, .14, trim, .025)
        for i, s in enumerate(bays):
            w = .94 if wall.length > 10 else 1.02
            pane = room_window(("67808a", "526975", "819398")[(floor+2*i) % 3],
                               *wall.pt(s, z))
            wall.panel(s, z, w+.15, 2.1, frame, .052)
            wall.panel(s, z+.09, w, 1.92, pane, .081)
            if m.detail:
                wall.box(s, z-.025, w+.28, .22, .105, trim, .065)
                wall.box(s, z+2.09, w+.27, .15, .14, trim, .05)
                wall.panel(s, z+1.04, w+.03, .078, iron, .113)
                for dx in (-1, 1):
                    wall.box(s+dx*(w+.055)/2, z+.07, .055, .09, 2, iron, .088)
                if (i, floor) in ((1, 0), (5, 2), (0, 3)):
                    wall.box(s, z+.09, .57, .32, .31, "bbb6aa", .2)
                    for j in range(3):
                        wall.panel(s, z+.155+j*.072, .46, .036, "544e4a", .39)
    # Pressed cornice with recessed frieze and paired end consoles.
    for z, h, d, paint in [(16.13,.14,.22,cap),(16.27,.69,.14,trim),
                            (16.96,.18,.36,cap),(17.14,.12,.48,"95604b"),
                            (17.26,.13,.53,cap)]:
        wall.box(mid, z, wall.length, d+.04, h, paint, d/2-.02)
    for i in range(len(bays)+1):
        s = .18+(wall.length-.36)*i/len(bays)
        wall.box(s, 16.17, .19, .32, .86, cap, .17)
        if m.detail:
            wall.box(s, 16.78, .27, .48, .19, "88533f", .21)
            wall.box(s, 16.1, .24, .29, .17, cap, .13)
            if i:
                k = s-(wall.length-.36)/len(bays)/2
                wall.panel(k, 16.43, (wall.length-.36)/len(bays)-.45,
                           .39, "734234", .16)
    if m.detail:
        for i in range(round(wall.length/.235)):
            wall.box(.12+i*.235, 16.85, .105, .27, .12, cap, .15)


def escape(m, side):
    c = 15.22
    for level in range(4):
        z = 4.23+level*3.02
        side.box(c, z, 4.08, 1.26, .12, iron, .63)
        for h in (.2, 1.09):
            side.box(c, z+h, 4.08, .063, .067, iron, 1.23)
            for sign in (-1, 1):
                side.box(c+sign*2, z+h, .07, 1.22, .07, iron, .62)
        n = 23 if m.detail else 7
        for j in range(n+1):
            side.box(c-2+4*j/n, z+.1, .042, .045, 1, iron, 1.23)
        for dx in (-2, 2):
            m.beam(side.pt(c+dx,z-.72), side.pt(c+dx,z,1.15), .05, iron, 4)
            if m.detail:
                for i in range(1,6):
                    side.box(c+dx,z+.1,.045,.045,1,iron,i*.2)
        if level < 3:
            for d in (.3, .95):
                m.beam(side.pt(c-1.1,z+.1,d), side.pt(c+1.1,z+3.1,d), .075, iron, 4)
            if m.detail:
                for j in range(1,13):
                    side.box(c-1.1+j*.17,z+.1+j*.23,.2,.68,.04,iron,.625)
    for s in (c-.28, c+.28):
        side.box(s, 13.43, .055, .06, 4.54, iron, .25)
    for i in range(14):
        side.box(c, 13.6+i*.31, .57, .055, .045, iron, .25)


def shop(m, front, side):
    for wall in (front, side):
        wall.box(wall.length/2, 0, wall.length, .12, .38, "6d6660", .04)
    side.panel(11.5, .39, 22.97, 3.55, brick("544945"), .03)
    for s in (2.2, 5.45, 9.2, 12.4, 17.75):
        door = s in (5.45, 12.4)
        z = .24 if door else 1.17
        side.box(s,z,1.55,.17,3.48-z,iron,.09)
        side.panel(s,z+.12,1.29,3.21-z,glass("465758"),.2)
        side.panel(s,2.65,1.31,.085,iron,.235)
        if door:
            side.box(s,0,1.69,.44,.25,stone,.22)
            side.box(s,3.39,1.86,.52,.14,iron,.25)
        if m.detail:
            side.box(s+1.05,2.83,.32,.21,.12,"dfd5bb",.15)
    side.box(21.99,.39,1.08,.12,2.76,iron,.08)
    side.panel(21.99,1.41,.92,1.64,glass("839998"),.16)
    side.panel(21.99,.49,.92,.92,"c1b9a9",.16)
    side.box(22.79,.34,.48,.19,3.04,stone,.09)
    front.box(3.16,.34,6.32,.16,2.92,iron,.065)
    front.box(.26,.34,.52,.24,2.98,stone,.11)
    for s,w in ((1.56,1.91),(3.24,1.26),(5.03,2.16)):
        front.panel(s,.49,w,2.62,glass("719098"),.18)
        if s == 3.24:
            front.box(s+.37,.45,.065,.11,2.28,iron,.21)
            front.box(s,2.72,w,.1,.08,iron,.21)
            front.panel(s-.2,.56,.81,2.06,warm("f5ca8f"),.21)
        else:
            front.panel(s,.49,w,1,"b8afa0",.21)
    front.box(3.17,3.19,6.34,.29,.79,iron,.14)
    side.box(22.51,3.19,1.07,.28,.79,iron,.13)
    # Raised entry landing and tapering ramp.
    front.box(2.86,0,2.55,1.29,.32,"968d80",.65)
    front.box(1.36,0,.44,1.29,.16,"a79888",.65)
    m.quad(front.pt(4.13,.32),front.pt(4.13,.32,1.29),
           front.pt(6.3,.02,1.29),front.pt(6.3,.02),"968d80")
    m.tri(front.pt(4.13,0,1.29),front.pt(6.3,.02,1.29),front.pt(4.13,.32,1.29),"71675f")
    for s,h in ((1.3,.16),(2,.32),(4.1,.32),(5.1,.18),(6.23,.03)):
        front.box(s,h,.055,.055,.91,iron,1.24)
    for a,b,h,k in ((1.3,2,.16,.32),(2,4.1,.32,.32),(4.1,6.23,.32,.03)):
        m.beam(front.pt(a,.91+h,1.24),front.pt(b,.91+k,1.24),.04,iron,5)


def build(m):
    # Full party line with 205, exposed above its low rear wing.
    # The west edge meets 505 at the same junction on both levels of detail.
    ring = [(-11.52,-3.542),(11.523,-3.542),(11.524,3.54),(-11.52,3.54)]
    m.prism(ring, 0, 17.02, brick("ae6048"), cap="514d50")
    side, front = m.wall(*ring[:2]), m.wall(*ring[1:3])
    upper(m, front, [1.22,3.19,5.2])
    upper(m, side, [1.54,4.32,6.41,9.37,11.64,14.11,16.33,18.27,21.51])
    shop(m,front,side)
    escape(m,side)
    for a,b in zip(ring[2:],ring[3:]+ring[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,17.02,w.length,.16,.37,"766863",-.08)
    # Low roof hatch, glazed curb, rear duct and vent stack.
    m.box(-3.79,1.44,17.02,4.95,2.22,.67,"655858")
    m.box(-3.79,1.44,17.69,5.07,2.33,.11,"454349")
    m.box(-3.4,1.4,17.8,1.9,1.26,.17,"978e84")
    m.box(-3.4,1.4,17.97,1.69,1.08,.07,glass("82979c"))
    for x in (-3.84,-3.4,-2.96):
        m.box(x,1.4,18.04,.05,1.09,.04,iron)
    m.box(-8,1.4,17.02,3.6,.65,.54,"aaa59c")
    m.box(-9.62,.54,17.02,.69,1.07,.54,"aaa59c")
    m.box(4.35,1.28,17.02,.81,1.75,.53,"857971")
    for y in (.89,1.63):
        m.column(4.35,y,17.55,.25,.75,metal("a79d8d"),8)
        m.column(4.35,y,18.3,.31,.12,iron,8)
