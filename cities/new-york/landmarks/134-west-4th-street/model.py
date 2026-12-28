from art import brick, metal, glass, room_window

# Local right is toward 136. Depth increases toward the garden.
PLACE = dict(name="134 West 4th Street", group="building",
             at=[-74.00016592, 40.73111682], angle=146.9203,
             view=[0, -10, 8.4, 20.72, 49, -153],
             replace=[[0, 0, 2, 2]])

F = -10.32
R = 3.364
iron = metal("302f31")
trim = "efe6d4"
stone = "836458"
edge = "ae9080"


def build(m):
    box = m.box
    # Stack continuous courses across the two garden setbacks.
    for z, top, depth, paint, roof in [
        (0, 3.8, 10.32, brick("984e3d"), "92877a"),
        (3.8, 7.9, 6.67, brick("a35742"), "827568"),
        (7.9, 16.44, 3.654, brick("ad5642"), "595759")]:
        box(0, (F+depth)/2, z, 2*R, depth-F, top-z, paint, top=roof, bottom=False)

    def sash(wall, s, z, w, h, studio=False, rear=False):
        frame = trim if not rear else "574941"
        pane = room_window("455869" if studio else "43515a", *wall.pt(s, z))
        wall.panel(s, z-.06, w+.15, h+.14, "483935", .025)
        wall.panel(s, z, w, h, frame, .048)
        wall.panel(s, z+.065, w-.13, h-.13, pane, .069)
        wall.panel(s, z+h*.5-.026, w-.08, .052, frame, .093)
        if m.detail:
            cols, rows = (4,6) if studio else (3,4)
            for i in range(1, cols):
                wall.panel(s+(i/cols-.5)*(w-.13), z+.05, .043 if studio and i==2 else .022,
                           h-.1, frame, .1)
            for j in range(1, rows, 1):
                if j*2 != rows:
                    wall.panel(s, z+.05+(h-.13)*j/rows, w-.1, .023, frame, .086)
        if studio:
            return
        wall.box(s, z-.15, w+.21, .23, .14, stone, .07)
        if not rear:
            wall.box(s, z+h+.04, w+.23, .17, .21, stone, .06)
            wall.box(s, z+h+.25, w+.39, .29, .08, "77574e", .1)
            if m.detail:
                wall.box(s, z+h+.21, w+.32, .24, .04, edge, .09)
                wall.box(s, z+h+.02, w+.18, .2, .055, "65483f", .08)

    front = m.wall((-R,F),(R,F))
    front.box(R, 0, 2*R, .13, 2.18, stone, .045)
    front.box(R, 2.18, 2*R, .22, .135, edge, .08)
    for i, (z,h) in enumerate([(2.81,2.38),(6.81,2.12),(10.44,1.98)]):
        for j, x in enumerate([-2.14,0,2.14]):
            if i or j:
                sash(front, R+x, z, 1.08, h)
    for x in (0,2.14):
        front.box(R+x, .19, 1.13, .09, 1.5, "423939", .132)
        front.panel(R+x, .29, .98, 1.29, glass("354350"), .19)
        if m.detail:
            for j in range(-3,4):
                front.box(R+x+j*.145, .25, .029, .04, 1.38, iron, .23)

    # Four paired casements separated by broad painted pilasters.
    front.box(R, 13.34, 5.96, .32, .11, edge, .12)
    front.box(R, 13.45, 6.08, .4, .14, trim, .12)
    for i in range(4):
        sash(front, R+(i-1.5)*1.438, 13.62, 1.24, 1.94, True)
    for i in range(-2,3):
        s = R+i*1.438
        front.box(s, 13.59, .207, .19, 2.02, trim, .073)
        if m.detail:
            for z in (13.59,15.43):
                front.box(s, z, .264, .25, .13, "fff4dc", .106)
    for z,w,d,h,c in [(15.56,5.97,.2,.13,trim),(15.69,6.54,.24,.42,stone),
                      (16.11,6.66,.44,.17,"674a40"),(16.28,6.72,.65,.16,edge)]:
        front.box(R,z,w,d,h,c,d/2-.015)
    if m.detail:
        front.box(R, 16, 6.58, .36, .064, edge, .165)
        front.box(6.57, .2, .087, .105, 15.75, metal("925442"), .15)

    # Raised entrance and a short return of the area fence.
    s = R-2.12
    front.box(s, 2.02, 1.77, .28, 3.23, stone, .123)
    front.panel(s, 2.07, 1.39, 2.97, "352d2b", .28)
    front.panel(s, 2.12, 1.04, 2.38, "293737", .31)
    front.panel(s, 4.61, 1.27, .34, glass("536169"), .32)
    for sign in (-1,1):
        front.box(s+sign*.737, 2.02, .228, .39, 3.12, edge, .19)
        if m.detail:
            for z,h in ((2.29,.57),(3.06,1.24)):
                front.box(s+sign*.237,z,.38,.07,h,"40504b",.33)
    front.box(s,5.14,1.88,.46,.26,stone,.22)
    front.box(s,5.4,2.02,.59,.11,edge,.28)
    for j in range(12):
        box(-2.12,F-.71-j*.237,0,1.74,.24,2.04-j*.17,stone,top=edge)
    box(-2.12,F-.3,0,1.74,.6,2.04,stone,top=edge)
    for x in (-2.9,-1.34):
        for j in range(12):
            if m.detail or j in (0,5,11):
                box(x,F-.71-j*.237,2.02-j*.17,.048,.048,.94,iron)
        box(x,F-.16,2.04,.065,.065,.9,iron)
        m.beam((x,F-.16,2.94),(x,F-.71,2.94),.05,iron)
        m.beam((x,F-.71,2.94),(x,F-3.32,1.07),.051,iron)
    for z in (.17,.97):
        box(1.06,F-1.14,z,4.5,.06,.058,iron)
    for i in range(31):
        if m.detail or i%3==0:
            w=.072 if i%10==0 else .031
            box(-1.19+i*.15,F-1.14,0,w,w,1.12,iron)

    for y,z,h in [(10.32,.54,2.57),(6.67,4.47,2.58),(3.654,8.57,2.33),(3.654,12.6,2.46)]:
        back=m.wall((R,y),(-R,y))
        for s in (1.22, R, 5.51):
            sash(back,s,z,1.24,h,rear=True)

    # Terrace edges, roof light, service curb and flues.
    for y, end, z in [(10.32,6.67,3.8),(6.67,3.654,7.9),(3.654,F,16.44)]:
        for x in (-3.276,3.276):
            box(x,(y+end)/2,z,.169,y-end,.3,stone,top=edge)
        box(0,y-.088,z,6.38,.17,.3,stone,top=edge)
    box(0,-8.31,16.44,3.65,1.47,.35,iron)
    box(0,-8.31,16.79,3.47,1.32,.065,glass("74858b"))
    for x in (-1.16,-.58,0,.58,1.16):
        box(x,-8.31,16.85,.042,1.33,.053,iron)
    box(-1.97,-.16,16.44,2.21,5.28,1.52,metal("797675"),top="ada79c")
    box(-1.97,-.16,17.96,2.29,5.36,.12,metal("bbb5aa"))
    for y in (-1.67,.17,1.5):
        box(1.78,y,16.44,1.42,1.06,.79,metal("b6ada0"))
        m.column(1.78,y,17.23,.406,.06,iron,12)
        if m.detail:
            m.column(1.78,y,17.29,.115,.06,metal("928c84"),8)
            for j in range(4):
                box(1.78,y-.54,16.57+j*.13,1.21,.038,.053,iron)
    for y in (-5.46,-4.96):
        m.column(-2.92,y,16.44,.139,1.72,iron,8)
        m.column(-2.92,y,18.16,.188,.14,metal("827b74"),8)
