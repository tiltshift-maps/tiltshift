"""154 Montague. Local north faces the street, east is the viewer's left."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="154 Montague Street", at=[-73.9931429, 40.69428573],
             angle=-19.95, group="building", replace=[[0, 0, 1, 1]],
             view=[0, 7.5, 8.6, 20.62, 61, -135], frame=342)

X, Y = 3.574, 8.554
stone = ashlar("aa8068")
shadow = "694c40"
ledge = "936952"
lip = "c49b80"
iron = metal("353335")
sash = "422f2b"
pine = "27483e"


def build(m):
    box = m.box
    # One continuous party wall on each side. Face the street in dressed stone.
    box(0, 0, 0, 2*X, 2*Y, 16.72, brick("915f4c"), top="888581", bottom=False)
    front = m.wall((X,Y), (-X,Y))
    front.panel(X, 0, 2*X, 16.65, stone, .024)

    def trim(x, z, w, h, depth, tint):
        assert min(w, h, depth) > 0
        box(x, Y+depth/2-.01, z, w, depth, h, tint)

    def pane(x, z, w, h, tint, out=.112):
        assert min(w, h) > 0
        front.panel(X-x, z, w, h, tint, out)

    # Bracketed slab sills and heavy stepped eyebrows, shorter attic lights.
    for z, h in [(8.27, 2.39), (12.36, 2.07)]:
        for x in (-2.26, 0, 2.26):
            tint = room_window("516369", x, Y, z)
            trim(x, z-.03, 1.18, h+.06, .105, sash)
            pane(x, z+.07, 1.01, h-.14, tint)
            trim(x, z+h*.52, 1.08, .068, .154, sash)
            trim(x, z-.19, 1.34, .16, .25, ledge)
            trim(x, z+h+.03, 1.34, .23, .21, ledge)
            trim(x, z+h+.26, 1.52, .105, .32, lip)
            if m.detail:
                trim(x, z+.04, .045, h-.08, .135, sash)
                trim(x, z-.09, 1.39, .06, .29, lip)
                trim(x, z+h+.16, 1.42, .06, .27, shadow)
                for dx in (-.47, .47):
                    trim(x+dx, z-.34, .15, .15, .17, ledge)
                    trim(x+dx, z-.25, .19, .06, .2, lip)

    for z,h,d,c in [(15.55,.12,.19,shadow),(15.67,.64,.14,ledge),
                    (16.31,.12,.46,shadow),(16.43,.16,.56,ledge),
                    (16.59,.17,.65,lip)]:
        trim(0,z,7.14,h,d,c)
    for x in (-3.28,-2.91,-1.5,0,1.5,2.91,3.28):
        trim(x,15.59,.18,.72,.32,shadow)
        if m.detail:
            trim(x,16.04,.21,.21,.415,ledge)
            trim(x,16.25,.25,.06,.44,lip)
            trim(x,15.72,.11,.22,.36,lip)
    if m.detail:
        for i in range(32):
            trim((i-15.5)*.216,16.47,.115,.085,.59,shadow)

    # Projecting parlor display over the optician. Narrow sidelights and fan rail.
    trim(1.07,3.08,4.08,3.97,.24,iron)
    display = room_window("577179",1.07,Y,3.5)
    for x,w in [(-.48,.6),(1.07,2.29),(2.62,.6)]:
        pane(x,3.36,w,2.78,display,.255)
        pane(x,6.26,w,.49,display,.255)
    for z,h,d,c in [(3.14,.13,.34,sash),(6.14,.12,.32,iron),
                    (6.88,.17,.38,shadow),(7.05,.14,.48,ledge)]:
        trim(1.07,z,4.22,h,d,c)
    if m.detail:
        for x in (-.865,-.125,2.265,3.005):
            trim(x,3.27,.09,3.61,.31,iron)
            trim(x,6.69,.16,.19,.36,ledge)

    trim(1.07,0,4.06,3.08,.2,pine)
    pane(1.62,.49,2.62,1.89,glass("658386"),.216)
    pane(-.33,.13,.93,2.22,glass("485e61"),.216)
    trim(1.62,.39,2.87,.1,.32,"42554a")
    trim(1.07,2.43,4.18,.65,.35,"365e50")
    if m.detail:
        trim(1.07,3.01,4.26,.07,.39,pine)
        trim(1.07,2.43,4.26,.06,.39,pine)
        trim(.21,0,.075,2.43,.275,iron)
        trim(.025,.87,.045,.46,.31,metal("bd9958"))

    # Raised portal, shadowed door and small shop tucked beside the flight.
    trim(-2.22,0,2.28,6.83,.096,shadow)
    trim(-2.22,3.02,1.55,3.49,.127,sash)
    for x in (-2.57,-1.87):
        pane(x,3.69,.55,1.99,glass("39464a"),.147)
        if m.detail:
            trim(x,3.21,.53,.37,.161,ledge)
    pane(-2.22,5.86,1.34,.54,glass("516268"),.147)
    for x in (-3.24,-1.2):
        trim(x,3.01,.29,3.62,.33,ledge)
        trim(x,6.12,.36,.51,.45,shadow)
        if m.detail:
            trim(x,3.23,.16,2.89,.375,lip)
            for z,w,d in [(6.03,.39,.4),(6.24,.26,.51),(6.49,.41,.55)]:
                trim(x,z,w,.11,d,lip)
    trim(-2.22,6.63,2.55,.24,.53,ledge)
    trim(-2.22,6.87,2.64,.13,.62,lip)
    trim(-1.55,0,.99,2.91,1.05,iron)
    pane(-1.55,.27,.81,1.95,glass("647274"),1.065)
    trim(-1.55,2.27,1.06,.46,1.13,"453d37")
    box(-2.21,Y+.62,2.91,2.36,1.26,.11,iron)
    steps = 16 if m.detail else 8
    run = 3.36/steps
    for i in range(steps):
        box(-2.73,Y+1.25+(i+.5)*run,0,1.27,run,3.02*(1-i/steps),ledge)
    for x in (-3.32,-2.14):
        for i in range(9 if m.detail else 5):
            t = i/(8 if m.detail else 4)
            box(x,Y+1.25+t*3.36-.045,3.02*(1-t)-.02,.055,.055,.95,iron)
        m.beam((x,Y+1.205,3.93),(x,Y+4.565,.91),.048,iron,6)
        if x > -3:
            continue
        box(x,Y+.61,3.89,.075,1.22,.075,iron)
        for y in (.17,.7):
            box(x,Y+y,3.02,.05,.05,.89,iron)

    box(-1.59,Y+1.205,3.89,1.1,.075,.075,iron)
    box(-1.06,Y+.61,3.89,.075,1.22,.075,iron)
    for x,y in [(-1.6,1.205),(-1.06,1.205),(-1.06,.7),(-1.06,.17)]:
        box(x,Y+y,3.02,.05,.05,.89,iron)

    rear = m.wall((-X,-Y),(X,-Y))
    for z in (.54,3.68,8.18,12.36):
        for x in (-2.22,0,2.22):
            h = 1.65 if z < 1 else 2.03
            rear.box(x+X,z,1.15,.13,h,sash)
            rear.panel(x+X,z+.08,.97,h-.16,room_window("526269",x,-Y,z),.086)
            if m.detail:
                rear.box(x+X,z+h*.48,1.04,.22,.065,sash)
                rear.box(x+X,z-.12,1.28,.32,.12,lip)

    # Tar roof with low coping, curb lights, vent heads and masonry flues.
    for x in (-X+.095,X-.095):
        box(x,0,16.72,.19,2*Y,.29,ledge,top="c1ada0")
    for y in (-Y+.09,Y-.09):
        box(0,y,16.72,2*X-.38,.18,.22,ledge,top="b5a59a")
    for x,y,w,d in [(-1.92,2.04,1.2,1.78),(1.59,-3.79,.99,1.19)]:
        box(x,y,16.72,w,d,.28,metal("646361"))
        box(x,y,17,w-.16,d-.16,.12,glass("414f55"))
        if m.detail:
            for t in (-.2,.2):
                box(x,y+t*d,17.12,w-.16,.05,.05,metal("bfbab1"))
    for x,y in [(3.05,1.2),(-3.05,-5.67)]:
        box(x,y,16.72,.67,1.05,.76,brick("845845"))
        box(x,y,17.48,.77,1.16,.13,"ac9f91")
        if m.detail:
            for s in (-.23,.23):
                m.column(x,y+s,17.61,.16,.02,"493e38",8)
    for x,y in [(.52,1.55),(-.9,-5.6),(2.6,5.5)]:
        m.column(x,y,16.72,.17,.49,metal("aaa9a2"),8)
        m.column(x,y,17.21,.24,.1,metal("636460"),8)
