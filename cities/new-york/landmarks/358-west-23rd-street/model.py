from art import brick, glass, metal, room_window

F = 11.484
B = -7.02
PLACE = dict(name="358 West 23rd Street", group="building",
             at=[-74.00089001, 40.7460411], angle=-28.305,
             view=[0, 9, 8.3, 20.65, 61, -143],
             replace=[[0, 0, 2, 2]])


def build(m):
    box = m.box
    iron = metal("302c35")
    slate = metal("494652")
    edge = metal("746c71")
    sash = "f5ebd6"
    roof = "d6cfbf"
    side = brick("945e51")
    # Thin painted front leaf over the common brick party walls.
    box(0, (B+F-.10)/2, 0, 7.24, F-.10-B, 15.15, side, top=roof, bottom=False)
    box(0, F-.05, 0, 7.24, .10, 3.55, "e5b755", bottom=False)
    box(0, F-.05, 3.55, 7.24, .10, 11.60, brick("a04c67"))
    box(0, (B-11.485)/2, 0, 7.24, B+11.485, 5.22, side, top=roof, bottom=False)

    def front(x, z, w, h, d, color, start=0):
        box(x, F+start+d/2, z, w, d, h, color)

    # Tall parlor windows have guards at the outer bays.
    for row, (z, h) in enumerate(((3.9, 2.97), (8.2, 2.15), (11.7, 1.93))):
        for j, x in enumerate((-2.38, 0, 2.38)):
            pane = room_window(("647780", "536673", "76858b")[(j+row)%3], x, F, z)
            front(x, z, 1.21, h, .055, iron)
            front(x, z+.035, 1.10, h-.07, .04, sash, .055)
            front(x, z+.11, .96, h-.22, .03, pane, .095)
            front(x, z+h*.50, 1.03, .068, .035, sash, .125)
            front(x, z-.12, 1.32, .12, .22, slate)
            front(x, z+h, 1.39, .235, .14, slate)
            if m.detail:
                front(x, z+h, 1.31, .05, .03, iron, .14)
                front(x, z-.045, 1.34, .045, .04, edge, .22)
                if row == 1:
                    front(x, z+.11, .025, h-.22, .022, sash, .125)
            if not row and j != 1:
                for dz in (0, .92):
                    front(x, z+dz, 1.23, .055, .15, iron, .07)
                n = 10 if m.detail else 4
                for k in range(n+1):
                    front(x+.575*(2*k/n-1), z+.055, .032, .865, .035, iron, .18)
                if m.detail:
                    front(x, z+.47, 1.2, .035, .03, iron, .215)
                    for k in range(6):
                        m.column(x-.55+.22*k, F+.19, z+.975, .04, .08, iron, 6, upper=0)
            elif (row, j) in ((0, 1), (1, 2), (2, 1)):
                front(x, z-.025, .76, .42, .37, "c9baa5", .13)
                front(x, z+.03, .63, .30, .02, iron, .50)
                if m.detail:
                    for k in range(5):
                        front(x, z+.05+.06*k, .63, .023, .027, edge, .52)

    # Bracketed cornice with a stepped fascia.
    for z, h, d, c in ((14.16,.10,.16,slate), (14.26,.60,.08,iron),
                       (14.86,.13,.49,slate), (14.99,.085,.55,edge),
                       (15.075,.19,.47,iron), (15.265,.10,.59,slate)):
        front(0, z, 7.23, h, d, c)
    for k in range(6):
        x = -3.39+1.356*k
        front(x, 14.26, .21, .60, .21, slate, .08)
        front(x, 14.64, .255, .22, .16, slate, .29)
        if m.detail:
            front(x, 14.31, .13, .31, .06, edge, .29)
            front(x, 14.76, .29, .08, .04, edge, .45)

    # West residential portal and east restaurant with tiled hood.
    front(-2.37, 0, 2.05, 3.36, .12, "312932")
    front(-2.37, .08, 1.43, 2.88, .05, "624137", .12)
    front(-2.37, .72, 1.13, 1.86, .04, glass("403f45"), .17)
    for x in (-3.26,-1.48):
        front(x, 0, .18, 3.19, .13, slate, .12)
    front(-2.37, 3.19, 2.19, .17, .17, iron, .12)
    front(-2.37, 3.36, 2.30, .12, .35, slate)
    for x, w, base in ((-.17,1.13,.04), (2.02,1.72,.46)):
        front(x, base, w, 2.73-base, .09, "62382c")
        front(x, base+.38, w-.20, 2.23-base, .05, glass("35414b"), .09)
        if m.detail:
            for k in (-1,1):
                front(x+k*w*.14, base+.38, .046, 2.23-base, .04, iron, .14)
            for z in (1.34,1.94,2.39):
                front(x, z, w-.20, .05, .03, iron, .18)
    if m.detail:
        for x in (-2.95, .30):
            front(x, 1.0, .055, .39, .10, metal("c99f5c"), .17)
        front(2.02,.35,1.88,.11,.25,"8b4638")
    front(1.15, 2.8, 4.86, .48, .54, "90432f")
    front(1.15, 2.86, 4.68, .34, .04, "f4dca7", .54)
    front(1.15, 3.28, 4.89, .16, .62, "b3563c")
    if m.detail:
        for k in range(27):
            x = -1.19+.18*k
            m.beam((x,F,3.52),(x,F+.65,3.4),.086,"cf7450",8)
    front(1.49, 6.66, .075, .08, 1.42, iron)
    front(1.49, 5.48, .105, 1.18, 1.12, slate, .21)
    front(1.49, 5.55, .13, 1.04, .97, "293735", .29)

    # Rear openings above the shallow low wing.
    for z in (5.95, 8.65, 12):
        for x in (-2.21, 0, 2.21):
            box(x,B-.04,z,1.17,.08,1.85,"dac6ad")
            box(x,B-.10,z+.10,1,.04,1.65,room_window("536374",x,B,z))
            box(x,B-.11,z-.12,1.3,.22,.12,"a29080")
            if m.detail:
                box(x,B-.14,z+.96,1,.04,.06,"dac6ad")
                box(x,B-.065,z+1.85,1.33,.13,.17,"76473e")
    for y, z, length, rise in ((B,15.15,F-B,.43),(-11.485,5.22,4.465,.28)):
        box(0,y+.10,z,6.84,.20,rise,"bcae9e")
        for x in (-3.52,3.52):
            box(x,y+length/2,z,.20,length,rise,"bcae9e",top=roof)
    box(0,F-.12,15.15,6.84,.24,.36,slate)
    box(-2.22,4.13,15.15,1.46,2.51,.26,edge)
    box(-2.22,4.13,15.41,1.26,2.31,.10,glass("637480"))
    if m.detail:
        for y in (3.55,4.13,4.71):
            box(-2.22,y,15.51,1.31,.05,.04,slate)
    for x,y,z in ((-2.95,7.31,15.15),(2.86,-2.05,15.15),(-2.3,-8.63,5.22)):
        box(x,y,z,.70,.86,.36,"a39a88")
        box(x,y,z+.36,.80,.96,.19,edge)
        m.column(x,y,z+.55,.26,.06,iron,10 if m.detail else 6)
