from art import brick, glass, metal, room_window, warm

PLACE = dict(name="218 West 10th Street (340–348 Bleecker Street)",
             at=[-74.00468642, 40.7338123], angle=12.111807, group="building",
             replace=[[0, 0, 3, 3]], view=[1, 1, 10.4, 19.83, 57, -133])

# Rotate onto the two street lines. Keep the diagonal return in the court.
plan = [(-8.653, -12.147), (7.249, -12.147), (7.249, 12.414),
        (-7.825, 12.414), (-7.825, 3.429), (-4.060, 3.429),
        (-4.060, -2.919), (-5.403, -3.974), (-8.653, -3.974)]
buff = brick("ceb28b")
trim = brick("b49671")
cap = "e4d1ac"
iron = metal("343338")
sash = "392f2b"
slate = "68676a"


def build(m):
    m.prism(plan, 0, 19.66, buff, "b7b5ac")
    back, bleecker, tenth, party, *court = m.walls(plan)
    for w in (back, bleecker, tenth, party, *court):
        w.box(w.length/2, 19.65, w.length, .19, .36, trim, -.10)
        w.box(w.length/2, 20.01, w.length, .22, .07, cap, -.105)

    def windows(w, groups, street=False):
        for floor in range(5):
            z = 4.66 + floor*3.03
            for i, (s, count) in enumerate(groups):
                width = count*1.03
                color = ("425461", "384554", "52616a")[(i+floor*2) % 3]
                pane = room_window(color, *w.pt(s, z))
                w.panel(s, z, width, 1.86, sash, .042)
                w.panel(s, z+.09, width-.16, 1.68, pane, .061)
                if count == 2:
                    w.panel(s, z, .11, 1.86, sash, .086)
                if not m.detail:
                    continue
                w.box(s, z-.085, width+.15, .19, .10, cap, .046)
                w.panel(s, z+.90, width, .075, sash, .088)
                if street:
                    w.panel(s, z+1.37, width, .032, sash, .087)
                    for j in range(count):
                        for dx in (-.15, .15):
                            w.panel(s+(j-(count-1)/2)*1.03+dx, z+.95,
                                    .028, .83, sash, .089)
                    if count == 1 and (i == 0 or i == len(groups)-1 or w is tenth and i == 1):
                        w.panel(s, z-1.04, width, .90, trim, .016)
                        for dx in (-.39, .39):
                            w.panel(s+dx, z-1.04, .07, .90, cap, .03)

    windows(bleecker, [(1.43,1),(4.65,2),(7.06,1),(9.52,2),(13.22,2),
                       (15.68,1),(18.55,2),(22.41,1)], True)
    windows(tenth, [(1.52,1),(3.32,1),(6.03,2),(8.28,1),(10.77,2),(13.58,1)], True)
    windows(back, [(1.5,1),(4,2),(6.53,1),(9.7,2),(12.05,1),(14.2,1)])
    for w, bays in zip(court, [[(1.7,1)], [(1.55,1),(4.6,1)], [],
                               [(1.6,1)], [(1.6,1),(4.12,2),(6.83,1)]]):
        windows(w, bays)

    # Soldier courses, shallow arcaded frieze and stepped end crests.
    for w in (bleecker, tenth):
        L = w.length
        for z, h, d, paint in [(0,.44,.08,iron),(3.34,.51,.09,trim),
                                (3.85,.13,.23,cap),(16.51,.11,.18,trim),
                                (19.48,.19,.16,cap)]:
            w.box(L/2, z, L, d, h, paint, .02)
        ends = [1.43,L-2.15] if w is bleecker else [2.42,L-1.49]
        for s in ends:
            width = 4.36 if w is tenth and s < 3 else 2.72
            for sign in (-1,1):
                w.box(s+sign*(width/2-.10), 4, .18, .15, 15.66, trim, .006)
            for dx, span, rise in [(0,width,.28),(-width*.36,.42,.54),
                                    (width*.36,.42,.54),(0,width*.43,.80),(0,.56,1.06)]:
                base = 0 if rise == .28 else (.80 if rise > 1 else .28)
                w.box(s+dx, 19.66+base, span, .32, rise-base, buff, -.045)
                w.box(s+dx, 19.66+rise, span+.045, .39, .085, cap, -.045)
            if m.detail:
                for k in range(5):
                    x = s+(k-2)*width/5.2
                    w.arch(x, 16.03, width/5.5, .50, trim, .041, 6)
                    w.arch(x, 16.02, width/6.6, .43, buff, .06, 6)

    # Storefronts read separately, with a return onto Tenth.
    def shop(w, start, end, n, door, wood, shade):
        pitch = (end-start)/n
        mid = (end+start)/2
        w.box(mid, .04, end-start, .14, 3.24, wood, .06)
        for j in range(n):
            x = start+(j+.5)*pitch
            sill = .18 if j == door else .58
            w.panel(x, sill, pitch-.15, 2.96-sill, glass("37525b"), .145)
            w.panel(x, 2.45, pitch-.12, .08, wood, .17)
            if m.detail:
                w.panel(x, sill, .052, 2.42-sill, wood, .17)
                w.panel(x, .12, pitch-.18, .26 if j != door else .06, trim, .166)
                w.box(x-pitch/2+.03, .05, .095, .15, 3.15, wood, .13)
        if shade:
            m.quad(w.pt(start,2.86,.85), w.pt(end,2.86,.85),
                   w.pt(end,3.40,.12), w.pt(start,3.40,.12), shade)
            w.box(mid, 2.68, end-start, .055, .19, shade, .84)
        else:
            w.box(mid, 3.13, end-start+.14, .35, .16, wood, .14)

    shop(bleecker,.24,10.6,7,5,"eee1c8","4c5847")
    shop(bleecker,10.87,15.58,3,0,"403937",None)
    shop(bleecker,15.9,24.33,5,3,"303234",None)
    shop(tenth,.24,4.10,2,-1,"303234",None)
    for x in (8.21,10.57):
        tenth.panel(x, 1.07, 1.17, 1.6, iron)
        tenth.panel(x, 1.18, .99, 1.36, glass("36404a"), .06)
        if m.detail:
            for i in range(-3,4):
                tenth.panel(x+.125*i, 1.12, .032, 1.49, iron, .08)

    s = 13.50
    tenth.box(s, 0, 2.68, .20, 3.04, iron, .06)
    tenth.box(s, 3.04, 2.73, .22, .76, cap, .07)
    tenth.panel(s, 3.13, 2.36, .55, "c6b594", .19)
    tenth.panel(s, 2.5, 1.99, .28, glass("716854"), .18)
    tenth.box(s, 0, 2.16, .56, .12, slate, .22)
    for side in (-1,1):
        x = s+side*.49
        tenth.panel(x, .36, .89, 1.99, glass("344248"), .19)
        tenth.panel(x, .14, .94, .19, "bd9e63", .19)
        tenth.box(s+side*1.19, 2.31, .13, .15, .32, warm("fce3af"), .21)
        if m.detail:
            for j in range(1,6):
                tenth.panel(x, .36+j*.33, .9, .036, iron, .22)
            for dx in (-.15,.15):
                tenth.panel(x+dx, .36, .034, 2, iron, .22)

    def escape(w, x):
        for i in range(5):
            z = 4.38+i*3.03
            w.box(x, z, 4.28, 1.08, .12, iron, .56)
            w.box(x, z+.98, 4.28, .065, .068, iron, 1.07)
            for dx in (-2.10,0,2.10):
                w.box(x+dx, z+.1, .07, .07, .9, iron, 1.07)
                if dx:
                    w.box(x+dx, z+.98, .07, 1.06, .068, iron, .54)
            if m.detail:
                for j in range(-11,12):
                    if j:
                        w.box(x+j*.174, z+.11, .032, .034, .87, iron, 1.07)
                for side in (-1,1):
                    for j in range(1,6):
                        w.box(x+2.10*side, z+.11, .034, .034, .87, iron, j*.176)
            if i < 4:
                for d in (.37,.96):
                    m.beam(w.pt(x+.78,z+.11,d), w.pt(x-.78,z+3.08,d), .061, iron, 4)
                if m.detail:
                    for j in range(1,12):
                        w.box(x+.78-j*.13, z+.1+j*.247, .17, .63, .046, iron, .66)
    escape(bleecker,14.17)
    escape(tenth,10.64)

    # T-shaped stair/elevator housing follows the relative CityGML tier.
    core = [(-4.06,-1.54),(.26,-1.54),(.26,1.68),(-.32,1.68),
            (-.32,3.69),(-2.22,3.69),(-2.22,1.68),(-4.06,1.68)]
    m.prism(core,19.66,21.94,trim)
    m.prism(core,21.94,22.06,"ded7c7",slate)
    m.box(-1.3,2.58,22.06,1.2,1.38,.12,metal("8e9999"))
    for x,y in [(-3.3,-6.4),(-3.3,-7.8),(-5,6.2),(.98,.1)]:
        m.box(x,y,19.66,.89,1.04,.57,"979996")
        m.box(x,y,20.23,.96,1.10,.08,"dad6c8")
        if m.detail:
            m.column(x,y,20.31,.32,.045,iron,10)
    if m.detail:
        for y in (-10,-5,5,9):
            m.column(4.66,y,19.66,.12,.6,slate,8)
            m.column(4.66,y,20.26,.18,.08,iron,8)
