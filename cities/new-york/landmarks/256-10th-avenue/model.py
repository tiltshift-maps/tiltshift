"""256 Tenth Avenue. Local x runs south along the row, y into the lot."""
from art import brick, glass, metal, room_window

W, D, STEP = 5.895, 9.024, 3.78
PLACE = dict(name="256 Tenth Avenue", at=[-74.00309343, 40.74873338],
             angle=-118.965, group="building", view=[0,-7.4,6.3,21.05,59,101], frame=320,
             detail=52, replace=[[0,0,1,1]],
             buildingCut=[[(-2.947,-8.5),(-2.15,-8.5),(-2.15,9.023),(-2.947,9.023)]])

iron = metal("252832")
cream = "ebd6b4"
sand = "c9ac87"
trim = metal("aba28b")
sash = "302e30"


def build(m):
    m.box(0, (STEP-D)/2, 0, W, D+STEP, 12, brick("bd5a3e"), top="d9d6ca", bottom=False)
    m.box(0, (STEP+D)/2, 0, W, D-STEP, 3.7, brick("986354"), top="aba89d", bottom=False)
    front = m.wall((0,-D),(1,-D))
    back = m.wall((0,STEP),(-1,STEP))

    for wall in (front, back):
        for floor in range(3):
            z = 4.04+2.62*floor
            for i,x in enumerate((-1.95,0,1.95)):
                color = ("547182","435c70","6a838a")[(i+2*floor)%3]
                pane = room_window(color,*wall.pt(x,z))
                wall.box(x,z,1.04,.10,1.66,sash,.03)
                wall.panel(x,z+.09,.84,1.47,pane,.095)
                wall.box(x,z-.10,1.18,.21,.1,cream,.08)
                wall.box(x,z+1.66,1.22,.19,.17,cream,.08)
                if m.detail:
                    wall.box(x,z+.77,.94,.06,.065,iron,.11)
                    wall.box(x,z+1.83,1.3,.26,.06,sand,.11)
                    for dx in (-.48,.48):
                        wall.box(x+dx,z+.03,.05,.06,1.59,iron,.105)
                if (floor,i) in ((0,1),(2,2)):
                    wall.box(x,z+.01,.72,.42,.35,"c0bcb4",.25)
                    if m.detail:
                        for j in range(4):
                            wall.panel(x,z+.06+j*.07,.56,.034,iron,.47)

            if wall is back:
                continue
            # The shared iron landing stops here at the south property line.
            h = z-.46
            front.box(1.99,h,1.88,.93,.09,iron,.45)
            for t in (.08,.93):
                front.box(1.085,h+.09,.06,.06,.94,iron,t)
            front.box(1.085,h+.99,.07,.85,.05,iron,.505)
            front.box(1.99,h+.99,1.88,.06,.055,iron,.95)
            n = 14 if m.detail else 6
            for j in range(1,n+1):
                front.box(1.085+j*1.81/n,h+.09,.035,.04,.9,iron,.95)
            for x in (1.22,2.73):
                m.beam(front.pt(x,h-.37),front.pt(x,h+.02,.8),.04,iron,5)
            if m.detail:
                front.box(1.99,h+.84,1.88,.05,.04,iron,.95)
                for j in range(1,6):
                    front.box(1.085,h+.09,.034,.035,.9,iron,.08+j*.14)

    # Paired consoles, recessed frieze panels and a stepped projecting crown.
    for z,d,h,c in [(11.31,.22,.11,cream),(11.42,.16,.55,sand),
                    (11.97,.44,.14,cream),(12.11,.55,.075,trim),(12.185,.59,.085,cream)]:
        front.box(0,z,5.88,d,h,c,d/2-.025)
    for x in (-2.79,-1.0,-.75,.75,1,2.79):
        front.box(x,11.38,.17,.37,.59,cream,.18)
        if m.detail:
            front.box(x,11.76,.21,.17,.18,trim,.42)
            front.box(x,11.47,.095,.08,.21,sand,.39)
    if m.detail:
        for x in (-1.95,0,1.95):
            front.panel(x,11.54,1.15,.29,trim,.142)
            for j in range(-4,5):
                front.box(x+j*.125,11.57,.055,.07,.23,cream,.16)
        for j in range(-17,18):
            front.box(.163*j,11.88,.09,.16,.09,cream,.20)

    # Transomed residential entrance, step and two unequal shop lights.
    front.box(-2.08,0,1.67,.2,3.45,sand,.06)
    front.panel(-2.08,.19,1.32,2.94,sash,.17)
    front.panel(-2.08,2.66,1.18,.38,glass("778788"),.19)
    front.panel(-2.08,1.81,.65,.52,glass("64747c"),.19)
    front.box(.09,0,5.63,.41,.19,"83463c",.20)
    front.box(.84,.19,4.04,.16,2.57,"cabba8",.06)
    for x,w in ((-.21,1.8),(1.15,.84),(2.23,1.17)):
        front.panel(x,.26,w,2.41,glass("46565c" if x<2 else "594439"),.154)
        if x<2:
            front.panel(x,.3,w,.72,"879394",.171)
        if m.detail:
            front.box(x,2.31,w,.05,.048,"ded7c5",.18)
    if m.detail:
        for x in (-2.32,-1.84):
            front.panel(x,.47,.36,1.06,"484044",.193)
        front.box(-1.57,1.06,.06,.10,.24,metal("ccad73"),.22)
        front.box(1.78,1.04,.05,.12,.46,trim,.2)
    for x in (-1.15,.71,1.62,2.84):
        front.box(x,.2,.06,.10,2.52,"dbd2c1",.17)
    front.box(.20,1.02,2.66,.10,.055,"e6dbce",.19)
    front.box(.85,2.74,4.06,.88,.81,iron,.43)
    front.box(2.16,2.74,1.44,2.65,.81,iron,2.195)
    for x in (1.49,2.83):
        front.box(x,0,.076,.076,2.74,metal("94938a"),3.43)
    if m.detail:
        front.box(2.16,2.705,1.38,3.28,.035,"ddd2bc",1.82)
        front.box(.08,2.705,2.78,.07,.035,trim,.83)

    for x in (-2.88,2.88):
        m.box(x,-2.54,12,.13,12.64,.22,"b49a81")
        m.box(x,6.4,3.7,.13,5.24,.17,"967962")
    m.box(0,3.70,12,5.61,.14,.2,sand)
    m.box(0,8.94,3.7,5.61,.15,.17,"967962")
    # Roof access and vent group.
    m.box(-1.23,1.97,12,2.27,2.43,1.32,"c4bba9")
    m.box(-1.23,1.97,13.32,2.45,2.6,.12,"ede8dc")
    m.box(-1.23,.72,12,.93,.10,1.16,"76726d")
    for x,y,z in ((2.29,2.39,12),(.94,6.57,3.7),(-1.58,7.6,3.7)):
        m.box(x,y,z,.87,.92,.32,"787775")
        m.column(x,y,z+.32,.28,.44,trim,8)
        m.column(x,y,z+.76,.37,.16,iron,8)
        if m.detail:
            m.column(x,y,z+.92,.39,.08,trim,8)
    m.box(.51,-.49,12,.96,1.32,.18,trim)
    m.box(.51,-.49,12.18,.78,1.14,.05,glass("6e8184"))
