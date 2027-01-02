"""73 Washington Place. Local +Y runs from the stoop into the block."""
from art import brick, glass, metal, window

PLACE = dict(name="73 Washington Place", group="building",
             at=[-73.99957412, 40.73204906], angle=-32.847724,
             replace=[[0, 0, 1.6, 1.6]], frame=342, view=[0, -7.8, 7.65, 20.91, 42, 49])

F = -8.283
R = 8.283
STEP = 6.04
IRON = metal("292a30")
CREAM = "eee3cd"
SHADE = "ab9381"
STONE = "927365"
SLATE = "54545a"


def build(m):
    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > .018
        m.box(x, y, z, w, d, h, paint)

    def face(x, z, w, h, paint, out, y=F):
        assert w > 0 and h > 0
        a = w / 2 if y == F else -w / 2
        v = y - out if y == F else y + out
        m.quad((x-a,v,z), (x+a,v,z), (x+a,v,z+h), (x-a,v,z+h), paint)

    def front(x, z, w, h, d, paint):
        block(x, F-d/2+.01, z, w, d, h, paint)

    # The long sides taper by about a millimetre in the survey projection.
    main = [(-3.430, F), (3.4313, F), (3.4305, -.2856),
            (3.43, STEP), (-3.4313, STEP), (-3.4301, -6.6843)]
    rear = [main[4], main[3], (3.4298, R), (-3.4315, R)]
    m.prism(main, 0, 15.12, brick("a44f3d"), SLATE)
    m.prism(rear, 0, 10.3, "c5bfb0", "797577")
    front(0, 0, 6.85, 1.9, .075, STONE)
    front(0, 1.9, 6.85, .105, .14, "af9480")
    if m.detail:
        for j in range(1, 22):
            face(0, .25+j*.44, 6.78, .026, "a19a8c", .015, R)

    # Individual sash lights, with one occupancy decision per opening.
    def sash(x, y, z, w, h, occupied=False, attic=False):
        street = y == F
        assert w > .4 and h > .35
        def panel(dx, dz, width, height, color, offset):
            face(x+dx, z+dz, width, height, color, offset, y)
        panel(0, 0, w, h, "493735", .082)
        panel(0, .035, w-.07, h-.07, CREAM, .10)
        pane = window("648090") if occupied else glass("465967")
        panel(0, .105, w-.20, h-.21, pane, .12)
        if not attic:
            panel(0, h*.5-.032, w-.18, .064, CREAM, .145)
        if m.detail:
            for side in (-1, 1):
                panel(side*(w-.2)/6, .1, .033, h-.20, "ded6c3", .165)
            if not attic:
                for f in (.26, .74):
                    panel(0, f*h, w-.19, .032, "dfd7c7", .18)
        if street:
            front(x, z-.115, w+.17, .115, .23, SHADE if attic else "d5c2ac")
            if not attic:
                front(x, z+h, w+.15, .21, .205, "cbb79e")
                front(x, z+h+.21, w+.28, .095, .31, CREAM)
                if m.detail:
                    front(x, z+h+.132, w+.22, .055, .25, "e4d6be")
        else:
            block(x, y+.1, z-.09, w+.16, .24, .09, "e2dac8")

    for i, x in enumerate((-2.12, 0, 2.12)):
        if i:
            sash(x, F, .36, 1.07, 1.17)
            sash(x, F, 2.35, 1.23, 3.00, i == 1)
            for base, ht in ((.36, 1.15), (2.35, .69)):
                front(x, base+ht, 1.1, .05, .245, IRON)
                if m.detail:
                    for j in range(-4, 5):
                        block(x+j*.119, F-.209, base, .032, .04, ht, IRON)
                    for j in range(-2, 3):
                        for s in (-1, 1):
                            m.wire((x+j*.22, F-.24, base+.1),
                                   (x+j*.22+s*.11, F-.24, base+ht-.04), .013, "272429")
        sash(x, F, 6.68, 1.16, 2.26, i == 0)
        sash(x, F, 10.42, 1.12, 1.96, i == 2)
        sash(x, F, 13.37, 1.09, .58, attic=True)
        sash(x, R, 3.2, 1.02, 1.81, i == 2)
        sash(x, R, 7.26, .99, 1.75, i == 0)
        if i:
            sash(x, STEP, 11.52, 1.05, 1.43, i == 1)
    face(-2.12, 11.52, 1.05, 1.43, "89493f", .04, STEP)
    face(0, .06, 1.34, 2.41, "473933", .09, R)
    for x in (-2.12, 2.12):
        sash(x, R, .52, 1.06, 1.42)

    # The left entrance has a tall transom and a projecting stone entablature.
    door = -2.12
    front(door, 1.81, 1.62, 3.38, .105, "302b28")
    face(door, 4.68, 1.39, .38, glass("887963"), .125)
    for side in (-1, 1):
        x = door+side*.36
        face(x, 1.88, .692, 2.72, "21282a", .13)
        face(x, 3.29, .49, 1.10, glass("354550"), .16)
        if m.detail:
            for z, h in ((2.03, .65), (2.82, .28)):
                face(x, z, .51, h, "514641", .165)
                face(x, z+.045, .42, h-.09, "25262a", .19)
            block(door+side*.085, F-.19, 3.08, .045, .09, .32, "c59753")
        x = door+side*.91
        front(x, 1.81, .32, 3.32, .30, CREAM)
        front(x, 5.13, .37, .12, .35, "d9c9b2")
    for z, w, h, d, color in ((5.25,2.22,.14,.41,CREAM),
                               (5.39,2.10,.34,.32,"e1d3bd"),
                               (5.73,2.32,.09,.45,SHADE),
                               (5.82,2.38,.14,.51,CREAM)):
        front(door, z, w, h, d, color)

    # Nine risers, paired wrought-iron rails and the areaway fence.
    block(door, F-.58, 0, 1.96, 1.16, 1.81, STONE)
    for i in range(8):
        y = F-1.31-i*.30
        h = 1.81-(i+1)*1.81/9
        block(door, y, 0, 1.96, .30, h, STONE)
        if m.detail:
            block(door, y-.025, h, 1.99, .33, .035, "bc9f84")
    for side in (-1, 1):
        x = door+side*.92
        m.beam((x,F-.24,2.7), (x,F-1.16,2.7), .052, IRON, 6)
        m.beam((x,F-1.16,2.7), (x,F-3.49,1.10), .052, IRON, 6)
        for i in range(17):
            if not m.detail and i%4:
                continue
            y = F-1.16-i*2.33/16
            z = 2.7-i*.10
            block(x, y, z-1.05, .057, .057, 1.05, IRON)
        block(x,F-.46,1.8,.075,.075,.91,IRON)
        block(x,F-3.49,0,.11,.11,1.2,IRON)
        m.column(x,F-3.49,1.2,.094,.10,IRON,8,upper=.04)
    for z in (.19,.94):
        block(1.15,F-3.31,z,4.4,.055,.055,IRON)
    for k in range(33):
        if m.detail or k%4 == 0:
            x = -1.05+4.40*k/32
            block(x,F-3.31,0,.037,.04,1.1,IRON)
            if m.detail:
                m.column(x,F-3.31,1.10,.042,.095,IRON,5,upper=0)

    # Dentilled eaves, low roof curbs, a rooflight and small flues.
    for z,h,d,c in ((14.26,.09,.17,SHADE),(14.35,.32,.20,"ded0b8"),
                    (14.67,.18,.23,"9e8776"),(14.85,.12,.44,CREAM),
                    (14.97,.15,.49,"dfd0b7")):
        front(0,z,6.85,h,d,c)
    if m.detail:
        for j in range(34):
            front(-3.30+j*.20,14.68,.105,.17,.365,CREAM)
        m.column(3.29,F-.09,0,.067,14.25,"a59583",8)
    for x in (-3.32,3.32):
        block(x,-1.12,15.12,.19,14.31,.28,"907771")
        block(x,-1.12,15.40,.21,14.31,.065,"c7b8aa")
    block(0,5.93,15.12,6.44,.19,.24,"a09189")
    block(0,8.23,10.30,6.85,.20,.11,"e4dacc")
    block(-.22,-4.15,15.12,1.68,1.57,.26,"aaa59a")
    block(-.22,-4.15,15.38,1.48,1.38,.09,glass("7995a1"))
    if m.detail:
        for x in (-.50,.06):
            block(x,-4.15,15.47,.045,1.39,.05,"ccc6b7")
    block(-2.32,.24,15.12,.82,.95,.78,brick("915244"))
    block(-2.32,.24,15.90,.94,1.07,.20,"c7b4a0")
    for y in (3.6,4.32):
        m.column(1.94,y,15.12,.16,.47,SLATE,8)
        m.column(1.94,y,15.59,.205,.09,"9c978d",8)
