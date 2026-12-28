"""East 21st Street. Local negative Y faces the shop."""
from art import brick, metal, glass, room_window, brass

PLACE = dict(name="29 East 21st Street", at=[-73.98855518, 40.73967187],
             angle=-29.4615, group="building", replace=[[0, 0, 2, 2]],
             frame=340, view=[.55, -9.4, 7.5, 20.98, 44, 22])

# Finished party lines in the survey frame. The yard beside 31 starts at y=8.02.
F = -13.132
R = 13.132
C = .005
SHIFT = .56 - C  # Retain the original occupancy seeds across registration.


def build(m):
    b = m.box
    buff = brick("bfaa93")
    flank = brick("937462")
    trim, shade = "d0bda4", "947e6a"
    iron, edge = metal("414042"), metal("635f5b")
    sash = metal("322f2e")
    tar = "595558"
    c = C

    def shell(depth, z, top, material, cap=False):
        y = F + depth
        # 27 has a slightly wider ground-floor return at the street.
        left = -3.775 + .005 * (y + 13.43) / 27.30 if z == 0 else -3.76 - .01 * depth / 27.005
        right = 3.77 - .005 * depth / 21.15
        m.prism([(left, y), (right, y), (3.765, 8.02), (3.755, R), (-3.77, R)],
                z, top, material, cap=cap)

    shell(1.12, 0, 4.34, flank)
    shell(.22, 4.34, 18.94, flank, tar)
    # Face dimensions are relative to the facade center and street line.
    def face(x, z, w, h, paint, front=0, back=.25):
        # End the outside piers, fascia and projecting trims at the party lines.
        west = -3.774 if z < 4.03 else -3.76
        lo, hi = c+x-w/2, c+x+w/2
        if lo <= -3.72:
            lo = west
        if hi >= 3.74:
            hi = 3.769
        b((lo+hi)/2, F+(front+back)/2, z, hi-lo, back-front, h, paint)

    def pane(x, y, z, w, h, paint, sign=-1):
        a, d = x+sign*w/2, x-sign*w/2
        m.quad((a,y,z), (d,y,z), (d,y,z+h), (a,y,z+h), paint)

    # Four unequal lights with the central pair grouped between tall piers.
    bays = [(-2.54, 1.24), (-.77, 1.12), (.77, 1.12), (2.54, 1.24)]
    floors = [(4.48, 2.22), (8.03, 2.1), (11.53, 2.22), (15.19, 1.89)]
    for i, (z, h) in enumerate(floors):
        for j, (x, w) in enumerate(bays):
            tint = room_window(("526070","485968","596674","455463")[j],
                               c+x+SHIFT, F+.14, z)
            face(x, z, w+.09, h, sash, .115)
            pane(c+x, F+.10, z+.08, w-.11, h-.16, tint)
            face(x, z+h*.47, w, .075, sash, .05, .13)
            if m.detail:
                for side in [-1, 1]:
                    face(x+side*(w/2-.035), z, .07, h, iron, .072, .12)
                face(x, z+h-.115, w, .115, edge, .065, .13)
                face(x, z-.07, w+.15, .09, trim, -.09)
                face(x, z+h, w+.15, .24, "b69e83", -.024)
        for x, w in [(-3.45,.6), (-1.61,.58), (0,.43), (1.61,.58), (3.45,.6)]:
            face(x, z, w, h, buff, .02 if x == 0 else 0)
            if m.detail and i < 3 and x:
                face(x, z+h-.12, w+.07, .13, trim, -.08)
                face(x, z+h-.2, w+.03, .08, shade, -.044)
                face(x, z, w, .19, trim, -.038)

    # The middle band has one broad blind panel between continuous pilasters.
    for i, (z, height) in enumerate([(6.7,1.33), (10.13,1.4), (13.75,1.44)]):
        face(0, z, 7.5, height, buff, .091)
        face(0, z, 7.5, .27, "b69e86", -.04)
        face(0, z+height-.12, 7.5, .12, shade, -.115)
        panels = [(-2.54,1.25),(0,2.79),(2.54,1.25)] if i == 1 else bays
        for x, w in panels:
            if m.detail:
                face(x, z+height-.32, w, .06, shade, .054, .106)
        for x, w in ([(0,.43)] if i != 1 else []) + [
                (-3.45,.6), (-1.61,.58), (1.61,.58), (3.45,.6)]:
            face(x, z+.27, w, height-.39, buff, -.008, .12)
        if i == 1:
            for x in [-3.45,-1.61,1.61,3.45]:
                face(x, z, .49, height, buff, -.065, .014)
        else:
            face(0, z+.27, 7.5, .17, buff, -.012, .108)
            face(0, z+height-.29, 7.5, .17, buff, -.012, .108)
            face(0, z+height-.055, 7.5, .067, trim, -.165, -.04)

    face(0, 17.08, 7.5, .33, trim)
    face(0, 17.41, 7.48, 1.97, "b9a185", .018, .38)
    face(0, 19.38, 7.49, .14, iron, -.046, .43)
    # Recessed office lobby on the right. The shop has its own paired doors.
    face(0, 4.03, 7.5, .45, iron, -.065, 1.13)
    for x in [-3.55, 2.08, 3.56]:
        face(x, 0, .36, 4.04, edge, 0, 1.14)
        face(x, 0, .4, .43, iron, -.06, .02)
        if m.detail:
            face(x, .55, .22, 3.14, iron, -.055, .01)
            for z in [.45, 3.67, 3.82, 3.96]:
                face(x, z, .39, .08, edge, -.098, .03)
            for dx in [-.08,.08]:
                face(x+dx, .66, .037, 2.92, edge, -.086, -.04)
    face(2.82, 0, 1.17, 4.03, sash, 1, 1.14)
    pane(c+2.82, F+.98, .24, .91, 2.22, glass("384348"))
    face(2.82, 0, 1.14, .12, shade, -.025, 1.04)
    for x in [-2.5, 1.03]:
        face(x, 0, 1.77, 4.03, iron, .095, 1.14)
        pane(c+x, F+.07, .77, 1.6, 2.38, glass("49686a"))
        face(x, .68, 1.78, .09, edge, -.062, .11)
        face(x, 0, 1.78, .17, edge, -.03, .11)
        if m.detail:
            for dx in [-.76, 0, .76]:
                face(x+dx, .17, .055, .5, edge, .036, .12)
    face(-.735, 0, 1.76, 3.17, iron, .39, 1.14)
    for x in [-1.16,-.31]:
        pane(c+x, F+.37, .19, .72, 2.26, glass("37484d"))
        if m.detail:
            face(x+(.33 if x < -.7 else -.33), .83, .043, .54, brass("c19d62"), .28, .39)
    face(-.735, 2.55, 1.76, .65, edge, .09, .43)
    pane(c-.735, F+.07, 2.61, 1.61, .53, glass("4b5859"))
    face(-.735, 3.2, 5.3, .83, edge, .052, 1.14)
    for x in [-2.5,-.735,1.03]:
        pane(c+x, F+.026, 3.33, 1.61, .56, glass("425657"))
    for z, d, h in [(3.97,.13,.1),(4.33,.17,.08),(4.41,.31,.09)]:
        face(0,z,7.51,h,edge,-d,.04)
    if m.detail:
        # Window units and their dark support rails.
        for x, z, w in [(-.77,5.96,.8),(-.77,12.95,.78),(.77,11.52,.64)]:
            face(x,z,w,.52,"bdb8ac",-.51,.13)
            face(x,z+.075,w-.11,.36,iron,-.54,-.5)
            for k in range(4):
                face(x,z+.12+.08*k,w-.14,.031,"9f9b92",-.565,-.53)
            face(x,z-.09,w+.09,.08,sash,-.54,.17)
        face(-.81,3.42,.085,1.04,edge,-.93,-.15)
        face(-.81,4.44,.09,.065,iron,-.98,.06)

    # Yard elevation and shallow utility roof.
    for z, h in floors:
        for x in [-2.465,-.345,2.025]:
            pane(x,R+.035,z,1.21,h,room_window("465969",x+SHIFT,R,z),1)
            if m.detail:
                b(x,R+.06,z-.1,1.42,.23,.11,shade)
                b(x,R+.075,z+h*.46,1.24,.06,.08,iron)
    for x in [-3.625,3.605]:
        b(x,.13,18.94,.21,25.85,.4,flank)
        b(x,-12.68,18.94,.27,.62,.92,flank,top=iron)
    b(c,13,18.94,7.43,.23,.4,flank)
    b(2.475,-8.9,18.94,2.18,3.88,2.21,flank)
    b(2.475,-8.9,21.15,2.33,4.05,.15,iron)
    b(2.475,-8.9,21.30,2.21,3.93,.07,metal("66807a"))
    b(0.595,1.6,18.94,1.56,2.8,.32,edge,top=glass("819999"))
    if m.detail:
        for y in [.28,1.6,2.92]:
            b(0.595,y,19.26,1.59,.09,.07,iron)
        b(1.375,-8.6,19, .1,1.05,1.9,iron)
    for x,y,w,d in [(-2.245,11.2,1.6,1.28),(-0.525,11.2,1.42,1.28),
                    (1.685,11.62,1.13,1.48),(-2.195,-3.52,.88,1.1)]:
        b(x,y,18.94,w+.13,d+.13,.25,iron)
        b(x,y,19.19,w,d,.74,metal("aaa79f"))
        if m.detail:
            m.column(x,y,19.93,min(w,d)*.37,.06,iron,10)
            m.column(x,y,19.99,.108,.05,edge,8)
    for x,y in [(-3.175,-7),(-3.175,-6.1),(-3.135,4.2),(3.025,6.7)]:
        m.column(x,y,18.94,.18,.83,edge,8)
        m.column(x,y,19.77,.24,.12,"aca49a",8)
