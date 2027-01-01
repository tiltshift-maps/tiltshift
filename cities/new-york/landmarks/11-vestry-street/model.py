from math import pi, sin, cos
from art import brick, glass, metal, room_window, pavers, leaf

# Street is local north. Nos. 13 and 9 are to west and east respectively.
W, E, N = -4.951, 4.811, 13.439
C = (W + E) / 2
PLACE = dict(name="11 Vestry Street", at=[-74.00721152, 40.72233781],
             group="building", angle=-7.31863, view=[C, 7, 15, 19.82, 39, -163],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(W,-10.2),(-4.6,-10.2),(-4.6,12.6),(W,12.6)]])

red = brick("ac5d49")
side = brick("975b4b")
green = metal("45706b")
iron = metal("293435")
cap = "ccbda7"
white = "eee8d9"


def build(m):
    # Build up from the stepped Laight party line to successively smaller
    # floor plates. Heights are the roof surfaces, not story intervals.
    def plate(back, low, high, roof, paint=side):
        m.prism(back + [(E,N),(W,N)], low, high, paint, cap=roof)

    plate([(W,-12.931),(3.008,-12.931),(3.008,-15.488),(E,-15.488)],
          0,15.9,"afa69a")
    plate([(W,-8.58),(E,-8.58)],15.9,19.2,"b7aea1")
    plate([(W,-5.43),(E,-5.43)],19.2,22.6,pavers("bb8568"))
    plate([(W,-2.91),(-1.08,-2.91),(-1.08,-4.42),(E,-4.42)],22.6,23.8,
          pavers("ac7758"))
    back = [(W,-2.91),(-1.08,-2.91),(-1.08,-4.42),(E,-4.42)]
    front = [(E,8.68),(1.2,8.68),(1.2,7.69),(W,7.69)]
    m.prism(back+front,23.8,26,red,cap="dad4c6")
    m.prism([(W,-1.19),(.12,-1.19),(.12,-3.31),(E,-3.31)]+front,
            26,28.5,white,cap="e4e1d6")
    m.box(-3.81,5.52,28.5,2.27,4.34,2.4,"d6cebd")
    m.box(3.00,4.96,28.5,3.6,7.44,6.1,"e8dfcc")
    m.box(3.00,4.96,34.6,3.61,7.45,.15,white)
    b = m.box
    wall = m.wall((E,N),(W,N))
    wall.panel(4.881,0,9.76,23.8,red,.016)
    # The continuous green headers and the three deep intermediate piers
    # narrow slightly in the uppermost opening.
    for floor,(z,h) in enumerate([(5.4,3.0),(9.55,2.76),(13.49,2.47),
                                  (17.01,2.29),(20.29,2.48)]):
        step = 1.65 if floor==4 else 1.79
        w = step*4
        b(C,N+.10,z-.13,w+.18,.28,.14,green)
        b(C,N+.085,z+h,w+.13,.22,.32,green)
        for i in range(5):
            x = C+(i-2)*step
            b(x,N+.085,z,.15 if i in (0,4) else .36,.25,h,green)
        for i in range(4):
            s = 4.881+(i-1.5)*step
            tint = room_window(("42565b","526771","40545d")[(i+floor)%3],
                               *wall.pt(s,z))
            wall.panel(s,z,step-.16,h,tint,.054)
            wall.panel(s,z+h*.49,step-.17,.087,iron,.119)
            if m.detail:
                for dx in (-1,1):
                    wall.panel(s+dx*(step/2-.20),z,.058,h,iron,.111)
                wall.panel(s,z+h-.09,step-.18,.09,iron,.126)
                wall.panel(s,z+.06,step-.2,.05,"84958a",.122)
        b(C,N+.07,z-.17,9.76,.19,.09,"ca8c6c")
        if m.detail:
            for sign in (-1,1):
                x = C+sign*4.02
                if floor<4:
                    # Five-point tie plates against the brick spandrels
                    zz = z+h+.41
                    for k in range(10):
                        def point(j):
                            a = j*pi/5
                            r = .185 if j%2==0 else .078
                            return (x+r*sin(a),N+.069,zz+r*cos(a))
                        m.tri((x,N+.069,zz),point(k),point(k+1),iron)
                else:
                    for j in range(5):
                        b(C+sign*4.16,N+.067,z+j*.36,1.41,.14,.10,"904e3d")
    for z,d,h,t in [(5.02,.43,.16,"874535"),(5.18,.49,.10,"bf8467"),
                    (19.97,.36,.11,"844936"),(23.75,.34,.095,cap)]:
        b(C,N,z,9.76,d,h,t)

    # Raised loading platform, paired doors, central glass block screen
    b(C,N+.49,0,9.68,.98,1.37,"302f32")
    b(C,N+.5,1.37,9.7,1.02,.10,iron)
    for i in range(7):
        b(C,N+1.11+i*.21,0,2.5,.22,1.47-.19*i,"464248")
    for sign in (-1,1):
        x = C+sign*2.81
        b(x,N+.12,1.47,1.6,.24,2.58,green)
        wall.panel(E-x,1.64,1.26,2.24,glass("374544"),.26)
        b(x,N+.294,1.6,.085,.08,2.32,green)
        b(x,N+.29,3.28,1.33,.08,.09,green)
        b(C+sign*2.02,N+.19,1.47,.38,.39,2.56,green)
        for z in (1.96,2.46):
            b(C+sign*3.03,N+.98,z,3.57,.065,.065,iron)
            m.beam((C+sign*1.26,N+.98,z),(C+sign*1.26,N+2.44,z-1.29),.045,iron)
        for i in range(5):
            b(C+sign*(1.26+i*.88),N+.98,1.47,.07,.07,1,iron)
        b(C+sign*1.26,N+2.44,.13,.07,.07,1.08,iron)
        if m.detail:
            b(x,N+.99,.1,1.43,.07,1.12,"1e2429")
            for j in range(8):
                b(x,N+1.05,.16+j*.135,1.38,.09,.06,"545559")
            for dx in (-.15,.15):
                b(x+dx,N+.35,2.05,.045,.056,.44,metal("c9b791"))
            for dx in (2.12,3.64):
                b(C+sign*dx,N+.17,4.47,.19,.27,.27,iron)
    b(C,N+.12,1.47,3.7,.24,2.57,green)
    wall.panel(4.881,1.52,3.67,1.98,glass("91aaa5"),.26)
    for i in range(3):
        wall.panel(4.881+(i-1)*1.12,3.58,1.05,.35,glass("53605b"),.26)
    if m.detail:
        for i in range(14):
            wall.panel(4.881+(i-6.5)*.26,1.51,.036,2,"d9dacf",.304)
        for i in range(8):
            wall.panel(4.881,1.57+i*.26,3.64,.036,"d9dacf",.31)
    b(C,N+.12,4.01,9.76,.33,.27,"b59d84")
    b(C,N+.22,3.96,7.55,.43,.19,cap)

    # Receding loft glazing and roof terraces
    def lights(a, end, z, count, h):
        face=m.wall(a,end)
        gap=face.length/count
        for i in range(count):
            s=(i+.5)*gap
            face.panel(s,z,gap-.22,h,iron)
            face.panel(s,z+.09,gap-.4,h-.18,room_window("506571",*face.pt(s,z)),.07)
            if m.detail:
                face.panel(s,z+h*.59,gap-.29,.07,iron,.106)

    lights((1.2,7.69),(W,7.69),24.02,4,3.77)
    lights((E,8.68),(1.2,8.68),24.05,2,3.78)
    lights((W,-8.58),(E,-8.58),16.5,5,2.22)
    lights((W,-5.43),(E,-5.43),19.62,5,2.47)
    lights((-1.08,-4.42),(E,-4.42),22.83,3,2.73)
    lights((W,-2.91),(-1.08,-2.91),22.83,2,2.73)
    lights((W,-1.19),(.12,-1.19),26.17,3,2.03)
    lights((.12,-3.31),(E,-3.31),26.17,3,2.03)
    lights((1.2,1.24),(4.8,1.24),28.8,2,2.5)
    lights((3.35,8.68),(2.4,8.68),31.77,1,1.06)
    for x in (W+.1,E-.1):
        b(x,10.57,23.8,.19,5.74,.93,red)
        b(x,10.57,24.73,.2,5.74,.085,cap)
    b(C,N-.1,23.8,9.76,.2,.93,red)
    b(C,N-.1,24.73,9.76,.26,.085,cap)
    for y,z in [(-8.68,15.9),(-5.53,19.2),(-5.33,22.6)]:
        b(C,y,z,9.75,.17,.74,red)
        b(C,y,z+.74,9.75,.21,.09,cap)
    for x in (-3.76,3.51):
        b(x,12.65,23.81,1.76,.68,.56,"614537")
        for i in range(3):
            m.column(x-.53+.53*i,12.65,24.37,.37,.62+.25*(i==1),leaf("6c7942"),7,.23)
    if m.detail:
        b(C,10.98,23.83,1.72,.88,.51,"845d46")
        for x in (-1.5,1.5):
            b(x,11,23.82,.82,1.58,.45,"b77054")
            b(x*1.21,11,24.27,.21,1.58,.41,"955639")
        for x,y,z in [(-3.86,4.54,30.9),(-3.85,6,30.9),(-2,-.34,28.5),
                      (2.7,-2,28.5),(1,-11,15.9)]:
            b(x,y,z,1.06,.97,.42,metal("a6aaa6"))
            m.column(x,y,z+.42,.39,.06,iron,10)
            m.column(x,y,z+.48,.12,.04,"c8c3b1",8)
        b(-.7,4.85,28.5,1.67,2.3,.16,metal("aaa89b"))
        b(-.7,4.85,28.66,1.45,2.11,.13,glass("819696"))
        b(-.7,4.85,28.79,.07,2.12,.05,white)
