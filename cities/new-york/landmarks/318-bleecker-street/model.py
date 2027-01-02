from art import brick, glass, metal, room_window

PLACE = dict(name="318–322 Bleecker Street", at=[-74.00421764, 40.73308353],
             group="building", angle=113.78, replace=[[0, 0, 1.4, 1.4]],
             frame=410, view=[0, -2.45, 8.2, 20.33, 35, -137])

# Bleecker to the front, Grove on the left. Keep the back light court open.
plan = [(-9.61, -4.11), (9.50, -4.11), (9.48, 4.55), (4.55, 4.55),
        (4.55, 2.11), (1.57, 2.11), (1.57, 4.55), (-8.01, 4.55),
        (-8.01, 2.25), (-9.61, 2.25)]
iron = metal("29282a")
buff = brick("c8b9a4")
sill = "a79987"
red = brick("934e3b")


def build(m):
    b = m.box
    # Three display fronts and the narrow walk-up door between 318 and 320.
    stores = [(-9.24, -3.96, -6.34), (-2.10, 3.04, .79), (3.65, 9.12, 6.38)]
    ground = [plan[0]]
    for l, r, x in stores:
        ground.extend([(x-.88, -4.11), (x-.62, -3.30),
                       (x+.62, -3.30), (x+.88, -4.11)])
    m.prism(ground+plan[1:], 0, 3.12, red, cap=False)
    m.prism(plan, 3.12, 4.04, red, bottom=True, cap=False)
    m.prism(plan, 4.04, 14.11, buff, cap="bab9b2")
    for k, (l, r, x) in enumerate(stores):
        frame = [metal("37342f"), metal("4a322c"), metal("1e322e")][k]
        b(x, -3.706, 0, 1.72, .82, .12, "9a7562")
        b(x, -3.31, .12, 1.24, .09, 2.99, frame)
        b(x, -3.36, .53, .98, .04, 1.92, glass("38464a"))
        b(x, -3.36, 2.63, .98, .04, .31, glass("536065"))
        if m.detail:
            b(x-.39, -3.405, .93, .05, .06, .43, metal("c09959"))
        for j, (a, c) in enumerate([((l,-4.11),(x-.88,-4.11)),
                                    ((x-.88,-4.11),(x-.62,-3.30)),
                                    ((x+.62,-3.30),(x+.88,-4.11)),
                                    ((x+.88,-4.11),(r,-4.11))]):
            w = m.wall(a,c)
            s = w.length/2
            assert s > .15
            w.box(s, 0, 2*s, .10, 3.11, frame)
            w.box(s, .58, 2*s-.10, .044, 2.38,
                  room_window("43565b", x+(-1 if j<2 else 1), -4, .58), .056)
            if m.detail:
                for z in (.22,.39,.55):
                    w.box(s,z,2*s,.035,.017,"91877b",.054)
                for i in range(1,round(2*s/.205)):
                    w.box(i*2*s/round(2*s/.205),.06,.014,.032,.49,"91877b",.052)
                w.box(s,.56,2*s,.14,.06,iron,.036)
        b((l+r)/2,-4.20,3.11,r-l+.12,.28,.13,frame)
        b((l+r)/2,-4.15,3.44,[3.6,4.4,2.15][k],.12,.41,
          [iron,frame,"ede3d4"][k])
        if m.detail:
            for i in range(40):
                b(l+(i+.5)*(r-l)/40,-4.116,3.255,.023,.032,.145,"b67a60")
    b(-3.03,-4.13,0,1.23,.11,3.17,iron)
    for z,h in [(.21,.61),(.96,1.37),(2.53,.46)]:
        b(-3.03,-4.195,z,.94,.045,h,glass("384145"))
    b(-2.65,-4.24,1,.055,.07,.24,"ac8955")

    front = m.wall((0,-4.11),(1,-4.11))
    rear = m.wall((0,4.55),(-1,4.55))
    court = m.wall((0,2.11),(-1,2.11))
    for row,z in enumerate([4.62,7.76,10.9]):
        for wall, bays in [(front,[-8.46,-6.45,-4.39,-2.11,.12,2.13,4.48,6.48,8.45]),
                           (rear,[-8.23,-5.87]),(court,[-3.06])]:
            for j,x in enumerate(bays):
                tint = room_window(["52616a","3f4e58","63717a"][(row+j)%3],*wall.pt(x,z))
                wall.box(x,z,1.09,.10,1.96,iron,.012)
                wall.box(x,z+.075,.94,.046,1.80,tint,.068)
                wall.box(x,z-.095,1.24,.23,.105,sill,.058)
                if m.detail:
                    wall.box(x,z+.065,.047,.048,1.82,iron,.095)
                    wall.box(x,z+1.54,1,.05,.055,iron,.099)
                    for dx in [-.25,.25]:
                        wall.box(x+dx,z+1.555,.031,.035,.32,iron,.098)
                    if wall is front and (row,j) in [(0,0),(1,1),(0,3),(2,6)]:
                        wall.box(x,z,.65,.39,.36,"afa99f",.25)
                        for dz in [.08,.15,.22,.29]:
                            wall.box(x,z+dz,.54,.03,.027,iron,.45)

    # Open iron balconies with alternating stair flights.
    for i,z in enumerate([4.29,7.43,10.57]):
        b(1.12,-4.69,z,3.54,1.22,.12,iron)
        b(1.12,-5.26,z+1.03,3.55,.08,.07,iron)
        count = 24 if m.detail else 8
        for j in range(count+1):
            b(-.61+j*3.46/count,-5.26,z+.12,.041,.042,.91,iron)
        for x in [-.61,2.85]:
            b(x,-4.67,z+1.03,.07,1.16,.07,iron)
            for j in range(1,6 if m.detail else 2):
                b(x,-5.26+j*(.19 if m.detail else .57),z+.12,.043,.043,.91,iron)
            m.beam((x,-4.08,z-.68),(x,-5.15,z+.04),.046,iron,4)
        if i:
            d = (-1)**i
            for y in [-4.49,-5.09]:
                m.beam((1.12-d*.97,y,z-3.05),(1.12+d*.97,y,z+.08),.07,iron,4)
            if m.detail:
                for j in range(1,14):
                    b(1.12+d*(j/7-1)*.97,-4.79,z-3.05+j*3.13/14,.21,.62,.052,iron)

    for a,c in zip(plan,plan[1:]+plan[:1]):
        w = m.wall(a,c)
        w.box(w.length/2,14.11,w.length,.21,.72,buff,-.105)
        w.box(w.length/2,14.83,w.length,.24,.07,"897d73",-.10)
    b(-.05,-4.145,13.44,19.05,.10,.115,"b6a690")
    if m.detail:
        for j in range(72):
            b(-9.38+j*.262,-4.125,13.59,.18,.056,.15,"beae9a")
    b(-.74,3.08,14.11,4.61,2.86,3.54,brick("aa8f7b"))
    b(-.74,3.08,17.65,4.68,2.91,.15,"dad6cc")
    b(-1.87,1.635,14.12,1.01,.10,2.14,metal("635e57"))
    for x,y in [(-6.5,1.28),(6.48,.59)]:
        b(x,y,14.11,1.39,1.17,.27,"88827b")
        b(x,y,14.38,1.22,1,.18,glass("79888e"))
        if m.detail:
            for dx in [-.57,0,.57]:
                b(x+dx,y,14.55,.06,1.04,.05,"d2cec1")
    for x,y in [(-4.2,3.81),(5.16,3.86),(8.85,-.58)]:
        m.column(x,y,14.11,.19,.83,metal("86817c"),8)
        m.column(x,y,14.94,.27,.13,"bbb7b0",8)
