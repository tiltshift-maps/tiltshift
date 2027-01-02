"""175 Varick at Charlton. Axes along Charlton and Varick respectively."""
from art import brick, glass, metal, room_window

W, E, S, N = -20.932, 24.162, -13.359, 16.587
STEP, COURT = 1.523, 9.088
PLAN = [(W,S), (E,S), (E,COURT), (STEP,COURT), (STEP,N), (W,N)]
# Registered hotel south face, rounded outwards to the 5 mm mesh grid.
HW, HE, HY = 7.970, 20.820, 8.180
SHELL = PLAN[:3] + [(HE,COURT), (HE,HY), (HW,HY), (HW,COURT)] + PLAN[3:]
PLACE = dict(name="175 Varick Street", at=[-74.00597922, 40.7274166],
             group="building", angle=-6.97814, view=[2,-3,23,19.08,49,-38], frame=420,
             replace=[[0,0,4,4]],
             buildingCut=[[-13.616,16.093,14.63,.988]])

IRON = metal("30343b")
BUFF = brick("c39a73")
LIME = "ecd6ae"
BASE = "454954"
SLATE = metal("697581")


def factory_light(wall, s, z, width, height, divisions, seed, shift=0):
    color = ("527083", "658394", "506574", "76909c")[seed % 4]
    pane = room_window(color, *wall.pt(s,z))
    s += shift  # retain the nominal bay centre for occupancy
    wall.panel(s,z-.095,width+.20,height+.19,IRON,.045)
    wall.panel(s,z,width,height,pane,.085)
    if divisions > 1:
        for k in range(1,divisions):
            wall.panel(s+width*(k/divisions-.5),z,.105,height,IRON,.13)
    if wall.model.detail:
        for part in (.32,.70):
            wall.panel(s,z+height*part,width,.078,IRON,.165)
        wall.box(s,z-.15,width+.25,.28,.105,"946e53",.065)


def street(wall, count, start):
    east = count == 4
    pitch = (wall.length-start-1.08)/count
    mid = wall.length/2
    wall.box(mid,5.85,wall.length,.54,.25,BASE,.14)
    wall.box(mid,39.8,wall.length,.38,.31,LIME,.045)
    for j in range(count+1):
        s = start+.54+j*pitch
        wall.box(s,6.1,1.06,.27,34.12,brick("caa37c"),.05)
        wall.box(s,40.22,1.08,.32,.25,LIME,.055)
        wall.box(s,0,1.06,.4,5.85,BASE,.09)
    for j in range(count):
        s = start+.54+(j+.5)*pitch
        width = pitch-1.28
        entry = east and j >= 2
        height = 3.25 if entry else 4.47
        wall.panel(s,.04,width+.13,height+.18,IRON,.055)
        wall.panel(s,.13,width-.09,height,glass("405967"),.10)
        for dx in (-1,1):
            wall.panel(s+dx*width*.167,.13,.105,height,IRON,.16)
        wall.panel(s,height-.91,width,.105,IRON,.2)
        if entry:
            wall.panel(s,.13,.095,height-.98,IRON,.21)
            wall.panel(s,3.48,width,1.16,IRON,.12)
            if wall.model.detail:
                for k in range(6):
                    wall.panel(s,3.55+.18*k,width,.07,SLATE,.18)
                for dx in (-.16,.16):
                    wall.box(s+dx,1,.05,.17,.62,LIME,.18)
        decorated = j in ((0,3) if east else (2,5))
        for floor in range(9):
            z = 6.34+3.72*floor
            factory_light(wall,s,z,width,2.22,3 if east else 4,7*j+floor*floor+floor//2)
            if floor == 8:
                if wall.model.detail:
                    for k in range(6):
                        wall.panel(s+(k-2.5)*width/6,38.85,.33,.55,"a57c59",.06)
            elif decorated:
                wall.panel(s,z+2.6,.68,.68,LIME,.065)
                if wall.model.detail:
                    wall.panel(s,z+2.68,.52,.52,"c09972",.11)
                    for dx in (-1,1):
                        wall.panel(s+dx*(width/2-.25),z+2.47,.16,.94,LIME,.08)
            elif floor in (0,7) and wall.model.detail:
                for row in range(3):
                    for k in range(9):
                        wall.panel(s+(k-4+.45*(row%2))*width/10,z+2.52+.31*row,
                                   .22,.16,"996c4e",.06)


def roof(m):
    # Plant to the west, stepped east stair and a paved terrace to the south.
    m.prism([(W,S),(-18.25,S),(-18.25,-8.3),(-15.55,-8.3),(-15.55,-.15),
             (-19,-.15),(-19,1.4),(W,1.4)],39.8,43.9,BUFF,"b6b4aa")
    m.prism([(6,6),(11,6),(11,4),(17.1,4),(17.1,HY),(HW,HY),(HW,COURT),(6,COURT)],
            39.8,44,"b7aba0","dedbd2")
    m.box(-.3,13.7,39.8,3.64,5.76,3.4,SLATE)
    m.box(-4.6,3.85,39.8,6.56,12.3,6.3,"928477",top="777578")
    m.box(-4.6,1.2,46.1,5.4,5.4,.52,IRON)
    m.column(-4.6,1.2,46.62,2.34,4.42,"93694d",16,cap=False)
    m.column(-4.6,1.2,51.04,2.34,.95,"bc916b",16,upper=.13)
    if m.detail:
        for z in (46.76,47.47,48.63,49.92,50.83):
            m.column(-4.6,1.2,z,2.38,.105,IRON,16,cap=False)
    for x in (-17.6,-13.7,-9.8):
        m.box(x,9,39.8,3.4,12.6,.44,IRON)
        for j in range(4):
            y = 4.55+3*j
            m.box(x,y,40.24,2.65,2.48,1.6,SLATE,top="a9b2b4")
            if m.detail:
                m.column(x,y,41.84,.92,.16,IRON,10)
                m.column(x,y,42,.27,.09,"adb5b2",8)
    m.box(6,-6,39.8,34,13,.13,"dbc9b3")
    for x in (2,8.25,14.5):
        m.box(x,-1.25,39.93,4.2,4.3,.72,"967364")
        m.box(x,-1.25,40.65,3.68,3.78,.2,glass("495566"))
        if m.detail:
            for dx in (-.9,0,.9):
                m.box(x+dx,-1.25,40.85,.095,3.72,.1,SLATE)
    m.box(8,-8.55,39.93,19,1.15,.7,"766451")
    for j in range(12):
        m.box(-.6+1.55*j,-8.55,40.63,1.51,1,.65+.17*(j%3),"546548")
    if m.detail:
        for x in (2,8,14):
            m.column(x,-5.8,39.93,.19,.74,IRON,8)
            m.column(x,-5.8,40.67,.72,.12,LIME,10)
        for x in (8,12,16):
            m.box(x,6.95,44,1.62,1.85,.75,SLATE)
    # Return the coping around the east end of the hotel.
    m.prism([(HE,HY),(HE+.24,HY),(HE+.24,COURT-.24),(E,COURT-.24),
             (E,COURT),(HE,COURT)],39.8,40.8,"ac917d")
    for a,b in [((HE,HY),(17.1,HY)),((6,COURT),(STEP,COURT)),
                (PLAN[3],PLAN[4]),(PLAN[4],PLAN[5]),(PLAN[5],(W,1.4))]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,39.8,wall.length,.24,1,"ac917d",-.12)


def build(m):
    m.prism(SHELL,0,6.1,BASE,False)
    m.prism(SHELL,6.1,39.8,BUFF,"a9a399")
    south, east, court, side, north, west = m.walls(PLAN)
    street(south,6,6.6)
    street(east,4,0)
    south.panel(3.3,.02,4.9,4.7,IRON,.07)
    if m.detail:
        for k in range(13):
            south.panel(3.3,.22+.32*k,4.6,.14,SLATE,.12)
    for j in range(3):
        s = 1.17+2.1*j
        for floor in range(9):
            factory_light(south,s,6.34+3.72*floor,1.0,2.22,1,j+floor)
        if j < 2:
            south.panel(s+1.05,7,.45,32,"ac805e",.06)
    for wall, bays in ((north,5),(side,2),(court,5)):
        for j in range(bays):
            s = wall.length*(j+.5)/bays
            if wall is court and 1 <= j <= 3:
                continue
            for f in range(1 if wall is north else 0,9):
                factory_light(wall,s,6.5+3.72*f,2.34,2,2,f+j,
                              shift=-.26 if wall is court and j == 0 else 0)
    roof(m)
