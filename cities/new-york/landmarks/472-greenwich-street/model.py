from art import brick, glass, metal, room_window, lit

PLACE = dict(name="472 Greenwich Street", group="building",
             at=[-74.0096374, 40.72437339], angle=-7.65012,
             replace=[[0, 0, 1.5, 1.5]], frame=320, view=[11.15, -.3, 9.4, 20.27, 45, -113])

D, W = 11.378, 2.770
iron = metal("293139")
green = metal("38605d")
ridge = metal("547773")
stone = "896756"
coping = "b4a398"
red = brick("ad5744")


def entrance(w, fine):
    w.box(W, 0, 5.52, .14, 3.56, green, .07)
    w.box(W, 0, 5.48, .42, .12, "b4afa5", .21)
    for s in (.16, 2.19, 3.35, 5.38):
        w.box(s, 0, .27, .29, 3.54, green, .145)
        for z in (.12, 1.04, 3.31):
            w.box(s, z, .30, .33, .085, ridge, .165)
        if fine:
            for dx in (-.07, .07):
                for z in (1.26, 2.39):
                    w.panel(s+dx, z, .035, .78, "244542", .314)
            w.model.quad(*(w.pt(s+x, 2.22+z, .32) for x,z in
                           ((-.1, 0), (0, -.13), (.1, 0), (0, .13))), ridge)
    for s in (.74, 1.61, W, 3.93, 4.80):
        w.panel(s, 2.63, .79, .75, glass("788a88"), .17)
        for z,h in ((.22,.78), (1.14,1.32)):
            pane = s == W and z > 1
            w.panel(s, z, .74, h, glass("35474b") if pane else "254844", .17)
            if not pane:
                w.panel(s, z+.045, .66, h-.09, green, .195)
        if fine:
            w.box(s, 2.52, .85, .08, .06, ridge, .18)
    for s in (1.17, W, 4.37):
        w.box(s, 3.35, .32, .27, .12, iron, .26)
        w.box(s, 3.30, .23, .18, .05, lit("ffd392"), .28)
    w.box(W, 3.54, 5.54, .39, .38, metal("495e60"), .195)
    if fine:
        w.box(2.46, 1.05, .04, .10, .36, coping, .19)


def escape(w, fine):
    # Narrow first landing under the left sash, full grates above.
    def bar(a, b, r=.023):
        w.model.wire(w.pt(*a), w.pt(*b), r, iron)
    for i in range(6):
        z = 4.32 + i*3
        left, right = .35, 3.45 if i else 1.59
        span = right-left
        for d in (.14, 1.08):
            w.box(left+span/2, z-.10, span, .085, .10, iron, d)
        for x in (left, right):
            w.box(x, z-.095, .07, 1.08, .09, iron, .54)
            bar((x,z,1.08), (x,z+.96,1.08), .036)
            bar((x,z+.96,0), (x,z+.96,1.08), .032)
            bar((x,z-.58,0), (x,z-.07,1.05), .033)
            if fine:
                for j in range(1,6):
                    bar((x,z,j*.18), (x,z+.96,j*.18), .014)
        bar((left,z+.96,1.08), (right,z+.96,1.08), .038)
        steps = int(span / (.15 if fine else .55))
        for j in range(1, steps):
            x = left + span*j/steps
            bar((x,z,1.08), (x,z+.96,1.08), .016)
            if fine and (i == 0 or x < 1.82 or x > 2.46):
                bar((x,z-.04,.08), (x,z-.04,1.1), .031)
        if i == 5:
            continue
        for d in (.29,.89):
            bar((1.15,z,d), (2.2,z+3,d), .052)
        for j in range(1, 10 if fine else 5):
            t = j/(10 if fine else 5)
            bar((1.15+1.05*t,z+3*t,.29), (1.15+1.05*t,z+3*t,.89), .03)


def build(m):
    m.box(0,0,0,2*D,2*W,22.5,red,top="706d6b",bottom=False)
    front = m.wall((D,-W),(D,W))
    rear = m.wall((-D,W),(-D,-W))
    entrance(front,m.detail)
    for wall in (front,rear):
        facade = wall is front
        for i in range(6):
            z = 4.44 + 3*i
            for j,s in enumerate((1.08, 2.77, 4.46)):
                blind = facade and j == 2
                wall.panel(s,z,1.02,2.04,"753f36" if blind else iron,.024)
                tint = brick("c07763") if blind else room_window("59717b",*wall.pt(s,z))
                wall.panel(s,z+.075,.89,1.89,tint,.052)
                if m.detail and not blind:
                    wall.box(s,z+1, .96,.055,.065,"c3bfb1",.077)
                    for dx in (-.46,.46):
                        wall.box(s+dx,z,.055,.07,2.02,"b6afa1",.07)
                if facade or m.detail:
                    wall.box(s,z+2.04,1.17,.20,.225,stone,.1)
                    wall.box(s,z-.12,1.19,.25,.12,"674f46",.125)
        if not facade:
            for s in (1.08,2.77,4.46):
                rear.panel(s,.74,1.06,2.36,glass("465661"))
    escape(front,m.detail)

    # Stepped corbel table with two courses of recessed brickwork.
    for y in (-W+.09,W-.09):
        m.box(0,y,22.5,2*D,.18,.63,red,top=coping)
    for x in (-D+.09,D-.09):
        m.box(x,0,22.5,.18,2*W-.36,.63,red,top=coping)
    for z,depth,h in ((21.91,.10,.10),(22.3,.17,.13),(22.84,.23,.12),(23,.31,.13)):
        front.box(W,z,5.54,depth,h,red if z<23 else stone,depth/2)
    for j in range(8):
        front.box(.25+.72*j,22.43,.19,.14,.41,red,.07)
        if j<7:
            front.panel(.61+.72*j,22.54,.47,.17,"814337",.025)
    if m.detail:
        for j in range(24):
            front.box(.125+.23*j,22.01,.105,.11,.29,red,.055)

    # Raised roof room registered to the north wall inside the coping.
    m.box(5.25,1.45,22.5,4.60,2.27,2.91,brick("87554a"))
    m.box(5.25,1.45,25.41,4.72,2.36,.09,metal("aaa6a0"),top="625e5b")
    m.wall((2.95,2.585),(2.95,.315)).panel(1.2,22.52,.94,2.13,metal("515051"))
    for x,y in ((-8.9,1.34),(-7.16,1.34),(-8.9,-.3),(-3.1,1.5)):
        m.box(x,y,22.5,1.32,1.17,.16,iron)
        m.box(x,y,22.66,1.12,.96,.61,metal("aba9a2"))
        if m.detail:
            m.column(x,y,23.27,.38,.045,iron,12)
            for j in range(-2,3):
                m.box(x+.13*j,y,23.315,.032,.55,.032,coping)
