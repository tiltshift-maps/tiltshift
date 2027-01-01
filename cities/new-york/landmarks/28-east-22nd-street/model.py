"""East 22nd Street is at positive local Y. East along the block is +X."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="28 East 22nd Street", at=[-73.98815017, 40.73985179],
             angle=-29.43, group="building", view=[0, 12, 21, 20.46, 34, -168],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.791,-13.27),(-3.19,-13.27),(-3.19,12.52),(-3.787,12.52)]])

F = 13.277
stone = ashlar("d6c9b2")
cream = "e9ddc6"
shadow = "807469"
iron = metal("493937")
edge = metal("765953")
dark = "302a2b"


def build(m):
    # Joint with No. 30 follows its existing wall for the shared run only.
    ring = [(-3.792,-F),(3.787,-F),(3.784,-9.232),(3.818,12.648),
            (3.791,12.648),(3.791,F),(-3.787,F)]
    m.prism(ring, 0, 35.7, brick("977262"), cap="ac998a")
    facade(m)
    rear = m.wall(ring[0],ring[1])
    for i in range(9):
        z = 1.1 if not i else 6.45+(i-1)*3.72
        for s in (1.03,2.79,4.79,6.55):
            rear.panel(s,z,1.33,2.48,dark)
            rear.panel(s,z+.1,1.13,2.26,room_window("52616a",*rear.pt(s,z)),.07)
            if m.detail:
                rear.box(s,z-.09,1.48,.21,.13,shadow,.07)
                rear.panel(s,z+1.21,1.18,.09,iron,.105)
    # Parapet and returns, with a break for the service core.
    for x in (-3.68,3.68):
        m.box(x,-.05,35.7,.2,26.43,.5,brick("977262"),top=stone)
    m.box(0,-13.16,35.7,7.14,.21,.5,shadow,top=stone)
    roof(m)


def facade(m):
    wall = m.wall((3.79,F),(-3.79,F))

    def band(s,z,w,h,depth,color):
        wall.box(s,z,w,depth,h,color,depth/2)

    # Recessed iron and glass centre, bounded by two channelled stone piers.
    wall.panel(3.79,0,7.57,35.69,iron,.02)
    for s in (.48,7.10):
        band(s,0,.95,35.7,.22,stone)
        band(s,0,1.02,.61,.31,shadow)
        band(s,.61,1.02,.14,.34,cream)
        if m.detail:
            for i in range(38):
                wall.panel(s,10.48+i*.51,.95,.032,shadow,.235)
            # Pendant and stepped capital below the first string course.
            for z,w,h,d in [(8.24,.19,.3,.36),(8.54,.36,.51,.4),
                            (9.05,.62,.23,.46),(9.28,.83,.22,.4)]:
                band(s,z,w,h,d,stone)
            for dx in (-.24,0,.24):
                band(s+dx,9.58,.15,.24,.29,cream)

    for z,h,d,c in [(5.1,.37,.23,edge),(5.47,.13,.31,iron),
                    (9.88,.24,.31,stone),(10.12,.14,.39,cream),
                    (24.85,.38,.33,stone),(25.23,.13,.42,cream),
                    (28.53,.28,.34,edge),(28.81,.19,.62,iron),
                    (35.36,.32,.34,edge),(35.68,.32,.55,iron),
                    (36,.20,.65,edge)]:
        band(3.79,z,7.58,h,d,c)

    # Two timber entrance leaves at the east jamb and the shop to their west.
    wood = "a87243"
    for s in (1.42,2.19):
        band(s,.09,.75,2.88,.14,wood)
        wall.panel(s,.7,.57,2.04,glass("423a33"),.18)
        if m.detail:
            wall.panel(s,.22,.52,.34,"775033",.18)
            band(s,1.26,.05,.4,.21,"c99754")
    for s in (3.32,4.64,5.96):
        wall.panel(s,.16,1.22,2.82,room_window("394e4c",*wall.pt(s,.16)),.08)
    for s in (1.76,3.32,4.64,5.96):
        wall.panel(s,3.25,1.38 if s<2 else 1.21,1.68,glass("354047"),.07)
    band(3.79,3.01,5.74,.21,.2,edge)
    m.box(-.85,F+.56,2.81,4.02,.93,.25,"245446")
    m.quad((-2.86,F+.13,3.51),(1.16,F+.13,3.51),(1.16,F+1.03,3.06),
           (-2.86,F+1.03,3.06),"386d5a")

    for i,z in enumerate((5.91,10.59,14.28,17.97,21.66,25.61,29.34,32.54)):
        h = 3.58 if i==0 else 2.45 if i>=6 else 2.87
        for j,s in enumerate((1.95,3.79,5.63)):
            w = 1.65 if j==1 else 1.52
            paint = room_window(("63767d","526774","758388")[(i+j*2)%3],*wall.pt(s,z))
            wall.panel(s,z,w,h,paint,.086)
            wall.panel(s,z+h*.49,w,.095,iron,.13)
            if m.detail:
                for dx in (-w/2,w/2):
                    band(s+dx,z,.075,h,.15,edge)
                band(s,z-.1,w+.17,.1,.19,edge)
                band(s,z+h,w+.18,.08,.15,edge)
                if i<6:
                    band(s,z+h+.14,w,.09,.14,edge)
                    for k in range(8):
                        band(s+(k-3.5)*.18,z+h+.23,.073,.103,.136,"97766a")
        for s in (2.83,4.75):
            band(s,z-.15,.18,h+.3,.193,iron)
            if m.detail:
                band(s,z,.055,h,.22,edge)
                band(s,z+h-.14,.27,.2,.25,edge)
    if m.detail:
        for i in range(16):
            s=.34+.46*i
            band(s,35.14,.16,.53,.47,iron)
            band(s,35.47,.21,.2,.57,edge)
            band(s,28.32,.15,.48,.47,iron)
        for z in (29.06,29.61):
            band(3.79,z,7.4,.07,.63,iron)
        for i in range(35):
            wall.box(.22+.21*i,29.1,.044,.045,.53,iron,.59)


def roof(m):
    # CityGML's L-shaped headhouse registered to the footprint.
    core = [(.49,-1.34),(3.56,-1.34),(3.56,7.22),(1.68,7.22),
            (1.68,5.13),(.49,5.13)]
    m.prism(core,35.7,39,brick("87665a"),cap="625d59")
    m.box(2.58,6.09,39,1.33,1.62,.21,"847e75")
    m.box(2.58,6.09,39.21,1.09,1.36,.08,glass("61747c"))
    m.box(1.98,1.64,39,1.45,3.96,.16,"73675e")
    if m.detail:
        m.box(.45,3.87,35.73,.11,1.14,2.29,iron)
        for y in (-.36,1.06):
            m.box(.44,y,37,.12,.89,1.12,dark)
            for k in range(6):
                m.box(.36,y,37.06+k*.18,.08,.92,.055,shadow)
    # Rear tank on braced steel trestle.
    x,y = 1.84,-6.85
    for dx in (-1,1):
        for dy in (-1,1):
            m.box(x+dx,y+dy,35.7,.17,.17,2.1,iron)
            if m.detail:
                m.beam((x+dx,y+dy,35.8),(x-dx,y+dy,37.79),.059,iron,4)
    m.box(x,y,37.78,2.96,2.96,.19,iron)
    n = 20 if m.detail else 10
    m.column(x,y,37.97,1.46,3.23,"ab8060",n)
    for z in (38.23,39.22,40.19,41.05):
        m.column(x,y,z,1.49,.075,iron,n,cap=False)
    m.column(x,y,41.2,1.59,.79,"c59e78",n,upper=.09)
    m.box(0,-9.35,35.7,7.11,.29,.39,shadow)
    for y in (-4.1,-5.72):
        m.box(-1.45,y,35.7,1.83,1.31,.48,"766b60")
        m.box(-1.45,y,36.18,1.69,1.17,.09,metal("ada99e"))
        m.column(-1.45,y,36.27,.44,.06,dark,10)
