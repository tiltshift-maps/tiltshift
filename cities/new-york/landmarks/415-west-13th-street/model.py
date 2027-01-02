"""Through-block warehouse. Local origin is the west jamb line at W 13th."""
from art import brick, glass, metal, room_window

W, D, J, N = 30.294, 23.973, 14.886, 62.54
PLACE = dict(name="415 West 13th Street", group="building",
             at=[-74.006836439062, 40.740777033968], angle=-29.07835,
             view=[15, 9, 19, 19.49, 54, 12], anchor=[15, 13, 36],
             replace=[[18.47, 26.08, 2, 2]],
             buildingCut=[[.30, D/2, .6, D]])

iron = metal("303136")
zinc = metal("50555d")
sill = "bcad98"
panel = metal("35363d")
dark = brick("494346")
sand = brick("b69b80")


def build(m):
    def block(x, y, u, v, z, h, paint):
        m.box((x+u)/2, (y+v)/2, z, u-x, v-y, h, paint, bottom=False)

    # Retained buff brick transitions through the third floor openings.
    block(0, 0, W, D, 0, 13.35, sand)
    block(0, 0, W, D, 13.35, 10.75, dark)
    block(J, D, W, N, 0, 16, brick("51494a"))
    front = m.wall((0, 0), (W, 0))
    east = m.wall((W, 0), (W, D))
    back = m.wall((W, D), (0, D))
    north = m.wall((W, N), (J, N))

    def light(wall, s, z, width, height, tone, divisions=1, transom=0):
        paint = room_window(tone, *wall.pt(s, z + (1 if width > 4 else 0)))
        wall.panel(s, z-.09, width+.18, height+.18, iron, .055)
        wall.panel(s, z, width, height, paint, .103)
        if transom:
            wall.panel(s, z+height-transom, width, .12, iron, .15)
        if m.detail:
            for i in range(1, divisions):
                wall.panel(s+width*(i/divisions-.5), z, .085, height, iron, .16)

    for wall in (front, back, east):
        wall.box(wall.length/2, 23.9, wall.length, .26, .20, sill, .05)
        if wall != east:
            wall.panel(W/2, 13.24, W, .23, "d0af88", .029)
        for f, z in enumerate((7.05, 11.53, 16.13, 20.43)):
            if wall != front and f < 2:
                continue
            for bay in range(6 if wall != east else 1):
                mid = W/12*(1+2*bay) if wall != east else 3
                pair = bay in (1, 2, 3, 4)
                if f:
                    wall.box(mid, z+2.59, 3.68 if pair else 1.62, .19, .14, iron, .06)
                for delta in ((-.94, .94) if pair else (0,)):
                    s = mid+delta
                    light(wall, s, z, 1.12, 2.53, ("65737b","7a8b93","53636f")[(bay+f)%3])
                    wall.box(s, z-.14, 1.39, .25, .13, sill, .085)
                    if not f:
                        # Shallow segmental brick heads over the surviving openings.
                        for i in range(-2, 3):
                            wall.panel(s+i*.28, z+2.52-.026*i*i, .28, .23, "816956", .14)

    # Raised loading gallery with open stair wells between the balustrades.
    block(.15, -1.26, W-.15, 0, 0, 1, "796f65")
    for i in range(7):
        s = 2.43+i*4.24
        light(front, s, 1.06, 3.08, 3.9, "44545b", 4, .85)
        if i in (0, 3, 6):
            for j in range(5):
                block(s-1.53, -2.76+j*.30, s+1.53, -2.46+j*.30, 0, .20*(j+1), "938982")
            for x in (s-1.57, s+1.57):
                m.box(x, -2.71, 0, .085, .085, 1.17, zinc)
                m.box(x, -1.23, 1, .085, .085, 1.02, zinc)
                m.beam((x,-2.71,1.15), (x,-1.23,2), .052, zinc, 4)
        if m.detail:
            front.box(s, 5.04, 3.42, .23, .14, iron, .08)
            m.column(s, -1.54, 5.16, .04, .63, iron, 6)
            m.column(s, -1.54, 5.05, .23, .14, zinc, 8, upper=.07)
    for a in (4, 16.72):
        for j in range(7):
            m.box(a+1.596*j, -1.21, 1, .07, .08, 1.02, iron)
        for z in ([1.22,1.45,1.68,1.96] if m.detail else [1.96]):
            m.box(a+4.79, -1.21, z, 9.58, .075, .065, zinc)
    block(.08, -2.95, W-.08, 0, 5.76, .23, zinc)
    front.box(W/2, 5.7, W-.1, .15, .34, iron, 2.94)
    for i in range(8):
        x = .31+i*4.24
        m.beam((x,-2.90,5.97), (x,0,7.94), .045, iron, 4)
        if m.detail:
            front.box(x, 7.71, .36, .12, .45, zinc, .04)
            m.box(x, -1.43, 5.59, .13, 2.86, .18, iron)
            m.beam((x,0,4.98), (x,-1.26,5.64), .08, iron, 4)

    # Setback office lofts and higher service cores framing four lights.
    block(0, 5.95, W, D, 24.1, 11.6, panel)
    block(0, 5.95, 3.4, 8.62, 35.7, 3.7, panel)
    for a,b,h in ((5.95,11.53,39.6),(11.53,18.18,42.8),(18.18,D,39.9)):
        block(24.64, a, W, b, 35.7, h-35.7, panel)
    for wall, start in ((m.wall((0,5.95),(W,5.95)), 5.35), (back, 5.35)):
        for f in range(3):
            for i in range(4):
                s = start+2.45+i*4.9
                z = 24.35+f*3.48
                light(wall, s, z, 4.04, 2.71, ("70909e","597484","829ba5")[(f+i)%3], 2, .77)
                if m.detail:
                    for dx in (-.68,.68):
                        wall.panel(s+dx,z+2,.07,.71,iron,.16)
        if m.detail:
            for x in (2.66,W-2.66):
                for i in range(12):
                    z = 25.1+1.27*i
                    if z < 35.7 or (x < W/2) == (wall == back):
                        wall.panel(x,z,5.3,.055,iron,.04)
                    elif wall != back:
                        wall.panel(1.7,z,3.38,.055,iron,.04)
    if m.detail:
        for j in range(12):
            east.panel(14.96,25.1+1.27*j,18,.055,iron,.04)
        for x in (8.5, 21.2):
            for z in (17,19,21,23):
                east.panel(x,z,1.5,.21,zinc,.06)

    # Terrace paving, parapet and roof plant.
    block(.24,.29,W-.24,5.94,24.1,.05,"998b7b")
    m.box(W/2,.19,24.1,W-.32,.19,.51,zinc)
    for i in range(11):
        m.box(.33+i*2.96,.19,24.6,.08,.08,.62,iron)
    m.box(W/2,.19,25.18,W-.58,.09,.09,iron)
    for x in (2, 27.9):
        m.box(x,3,24.15,2.45,1.24,.52,"746252")
        m.box(x,3,24.67,2.3,1.1,.6,"556549")
    block(.25,8.68,24.55,D-.19,35.7,.06,"625e60")
    block(3.63,6.18,23.9,8.67,35.7,.08,"897f75")
    for y in (16.4,20.4):
        m.box(2.38,y,35.76,3.72,3.84,2.36,zinc)
        m.column(2.38,y,38.12,1.57,.22,iron,12)
        m.column(2.38,y,38.34,1.26,.05,"767b79",12)
        if m.detail:
            for angle in (0, .785, 1.571, 2.356):
                m.box(2.38,y,38.39,2.6,.09,.07,iron,angle)
    # Continuous bearing drum beneath the silver tank.
    m.column(3.32,11.58,35.76,1.98,.59,iron,16)
    m.column(3.32,11.58,36.35,1.94,4.19,metal("868889"),16)
    if m.detail:
        for i in range(6):
            m.column(3.32,11.58,36.51+i*.74,2,.095,iron,16)
    m.column(3.32,11.58,40.54,2.04,.86,zinc,16,upper=.06)

    # West 14th retail wing, three square screens over individual portals.
    for i in range(3):
        s = 2.84+4.86*i
        light(north,s,.18,2.65,3.86,"514e49",3,.77)
        for z in (5.14, 9.96):
            light(north,s,z,3.42,3.47,"887967",4,1.6)
            north.box(s,z-.17,3.73,.29,.15,"97887b",.09)
            if m.detail:
                for j in range(-4,5):
                    north.panel(s+j*.36,z,.048,3.47,"534940",.21)
                    north.panel(s,z+1.73+j*.36,3.42,.048,"655246",.25)
    north.box(7.70,4.47,15.39,.37,.18,zinc,.12)
    north.box(7.70,15.84,15.39,.38,.18,iron,.09)
    block(J+.14,D+.12,W-.14,N-.16,16,.07,"ada69a")
    block(J,47,18.1,54,16.07,2.93,"85807a")
    block(18.1,47,19.9,49.22,16.07,2.93,"85807a")
    block(27.08,43.67,W,52.37,16.07,2.63,"89837b")
    for i in range(4):
        y = 42.52+3.55*i
        m.box(23.26,y,16.07,5.18,3.33,.5,iron)
        m.box(23.26,y,16.57,4.77,3,1.21,"c8bcaa")
        if m.detail:
            for x in (22.21,24.31):
                m.column(x,y,17.78,.72,.13,zinc,10)
    for y in (33,36,39):
        m.box(16.63,y,16.07,2.65,2.75,.48,glass("626d74"))
        if m.detail:
            m.box(16.63,y,16.55,.095,2.75,.08,iron)
