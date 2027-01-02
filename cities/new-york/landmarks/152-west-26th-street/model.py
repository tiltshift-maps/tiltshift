"""Former Fashion 26. Local +Y looks out across the entrance court."""
from art import brick, glass, metal, room_window, lit

PLACE = dict(name="Hilton New York Fashion District", group="building",
             at=[-73.99377275, 40.7454908], angle=-28.98,
             replace=[[0, 0, 3, 3]], clear=[[.5, 14.33, 6.76, 4.72]],
             view=[.5, 9, 29, 18.89, 26, -144], frame=350)

buff = brick("ad9079")
ink = brick("474351")
silver = metal("bcc6ce")
steel = metal("616b73")
smoke = glass("466571")
deck = "736f6a"
F, B = 12.015, -2.67
W, E = -14.83, 15.91


def build(m):
    # Low rear podium wraps the shallow southeast notch.
    m.prism([(-14.92,-12.865),(8.975,-12.865),(8.975,-8.46),
             (E,-8.46),(E,B),(-14.915,B)], 0, 12.1, buff, cap="928b82")
    for lo, hi, west, paint in [(0,5.65,-14.915,brick("62585a")),
                                (5.65,17.7,-14.915,buff),(17.7,62.3,W,buff)]:
        m.prism([(west,B),(E,B),(E,F),(west,F)], lo, hi, paint,
                cap=deck if hi == 62.3 else False)
    m.box(.5,F,5.45,30.74,.48,.22,silver)
    # Dark brick jambs enclose the continuous blue-green central infill.
    for x in (-5.5,6.5):
        m.box(x,F,5.67,1.04,.28,59.33,ink)
    front = m.wall((.5,F),(-.5,F))
    rear = m.wall((.5,B),(1.5,B))
    front.panel(0,5.67,10.95,59.33,smoke,.03)
    bays = (-13.1,-8.65,-4.45,0,4.45,8.65,13.1)
    for floor in range(20):
        z = 5.67 + floor*2.95
        front.panel(0,z,10.98,.28,silver,.08)
        for i,x in enumerate(bays):
            central = abs(x)<5
            tint = ("527483","3d5968","668591")[(i+floor//3)%3]
            pane = room_window(tint,*front.pt(x,z+.32))
            front.panel(x,z+.28,2.04,2.65,pane,.07)
            if not central:
                front.panel(x,z,2.08,.28,steel,.08)
            if floor >= 3 and (floor<19 or abs(x)<5):
                rear.panel(x,z+.45,1.94,2.22,room_window(tint,*rear.pt(x,z+.45)),.06)
                if m.detail:
                    rear.panel(x,z+.2,2.06,.25,steel,.09)
                    rear.panel(x+.36,z+.45,.08,2.22,silver,.10)
            if m.detail:
                side = 1 if i in (0,2,3,5) else -1
                for dx in (-1.02,1.02,-.38*side):
                    front.panel(x+dx,z+.28,.085,2.65,silver,.12)
                front.panel(x,z+.87,2.04,.085,silver,.13)
                front.panel(x+.32*side,z+.33,1.27,.49,metal("303b46"),.105)
                for dz in (.44,.6,.76):
                    front.panel(x+.32*side,z+dz,1.22,.032,steel,.14)
        if m.detail:
            for x in (-2.23,2.23):
                front.panel(x,z+.28,.06,2.64,silver,.11)
                front.panel(x,z+.87,2.3,.08,silver,.125)
    lobby(m,front)
    crown(m)
    # Upper east party wall, exposed above the lower neighbor.
    east = m.wall((E,0),(E,1))
    for y in (-1.9,10.95):
        east.panel(y,38,.5,24.3,ink,.035)
    if m.detail:
        for i in range(8):
            east.panel(4.67,38.12+i*2.95,14.55,.06,"826c60",.045)


def lobby(m,wall):
    for i,x in enumerate((-13,-8.8,-4.65,0,4.65,8.8,13)):
        w = 4 if not x else 2.86
        wall.panel(x,.06,w,4.79,room_window("385361",*wall.pt(x,.06)),.08)
        for dx in (-w/2,0,w/2):
            wall.box(x+dx,.03,.12,.24,4.93,silver,.07)
        for z in (3.05,4.85):
            wall.box(x,z,w+.16,.22,.15,silver,.07)
        if m.detail:
            for s in (-1,1):
                wall.panel(x+s*.93,.12,.09,2.87,steel,.15)
            wall.panel(x,1.02,w,.09,silver,.17)
    for x in (-2.05,3.05):
        m.box(x,F,0,1,.56,5.12,metal("554945"))
        m.box(x,F+.29,2.32,.58,.09,.43,metal("baa079"))
    # Cantilevered glazed marquee with four polished bearers.
    m.box(.5,F+2.31,5.07,6.76,4.72,.15,glass("80a3aa"))
    for x in (-2.84,-.62,1.62,3.84):
        m.box(x,F+2.32,4.85,.17,4.76,.21,steel)
        if m.detail:
            m.box(x,F+2.36,4.8,.09,4.62,.05,lit("ffda98"))
    m.box(.5,F+4.72,4.83,6.94,.23,.48,silver)
    m.box(.5,F+4.73,5.31,4.4,.17,.68,steel)
    m.box(-8.3,F+1.22,3.36,3.25,2.5,.52,ink)
    for x in (-9.83,-6.77):
        m.box(x,F+2.36,0,.13,.13,3.36,steel)
    # Forecourt planter with a stone lip, short flank beds and three flagstaffs.
    m.box(.5,19.32,0,7.6,1.38,.79,"62534c",top="473e37")
    for x in (-3.4,4.4):
        m.box(x,18.6,0,.76,2.94,.92,steel)
    for x in (7.65,9.55,11.45):
        m.column(x,15.45,0,.073,9.8,silver,6)
    if m.detail:
        for x in (-5,6,-2.14,3.14):
            y = 17 if abs(x)>4 else 12.84
            m.column(x,y,0,.27,.7,steel,8,upper=.41)
            m.ellipsoid(x,y,.98,.44,.44,.56,"4e6846",8,4)


def crown(m):
    # CityGML faces in the footprint frame. Keep the stepped service wells.
    west = [(W,1.07),(-8.25,1.07),(-8.25,4.44),(-5.82,4.44),(-5.82,F),(W,F)]
    east = [(6.84,.03),(8.84,.03),(8.84,4.26),(10.7,4.26),
            (10.7,1.73),(E,1.73),(E,F),(6.84,F)]
    m.prism([(W,B),(-5.82,B),(-5.82,4.44),(-8.25,4.44),(-8.25,1.07),(W,1.07)],
            62.3,63.1,steel,cap=deck)
    m.prism(west,62.3,65.1,buff,cap="bdc4c4")
    m.prism(east,62.3,65,buff,cap="bdc4c4")
    m.prism([(-5.82,B),(6.84,B),(6.84,2.1),(-2.28,2.1),(-2.28,3.42),
             (-4.3,3.42),(-4.3,4.44),(-5.82,4.44)],62.3,65.2,steel,cap=deck)
    m.prism([(-5.82,4.44),(-4.3,4.44),(-4.3,3.42),(-2.28,3.42),
             (-2.28,4.37),(-2.6,4.37),(-2.6,7.03),(6.84,7.03),(6.84,F),(-5.82,F)],
            62.3,68.2,glass("3b5d6a"),cap="4d5459")
    m.prism([(-2.28,2.1),(6.84,2.1),(6.84,7.03),(-2.6,7.03),
             (-2.6,4.37),(-2.28,4.37)],62.3,71.5,ink,cap=deck)
    m.box(.51,F,64.84,30.78,.34,.32,silver)
    m.box(.51,F,68,12.7,.36,.28,silver)
    for i in range(9):
        m.box(-5.76+i*1.565,F,65.16,.1,.19,2.84,steel)
    for x,z in [(-10.32,65.1),(11.38,65)]:
        m.box(x,9,z,8.57,5.57,.11,glass("84989e"))
        for i in range(8 if m.detail else 4):
            m.box(x-4.05+i*(1.15 if m.detail else 2.68),9,z+.11,.105,5.58,.12,silver)
        for y in (6.32,9,11.68):
            m.box(x,y,z+.23,8.52,.1,.08,silver)
    m.box(2.8,9.52,68.2,3.36,1.35,.82,metal("569f9d"))
    m.column(2.75,4.67,71.5,1.84,.28,steel,16)
    m.column(2.75,4.67,71.78,1.58,.08,"383b40",16)
    for x,y,z,w,n in [(-11.6,-.72,63.1,3.1,2),(13.14,-.49,62.3,4.45,3),
                      (2.4,-.18,65.2,3.64,1)]:
        m.box(x,y,z,w,3.1,1.25,silver)
        for i in range(n):
            cx = x+w*((i+.5)/n-.5)
            m.column(cx,y,z+1.25,.39*w/n,.16,steel,10)
            if m.detail:
                m.column(cx,y,z+1.41,.29*w/n,.045,"323943",10)
        if m.detail:
            for dz in (.3,.56,.82):
                m.box(x,y-1.55,z+dz,w*.88,.11,.105,steel)
