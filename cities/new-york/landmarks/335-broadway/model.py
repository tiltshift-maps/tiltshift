"""93 Worth. Local x follows Worth toward Broadway."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="93 Worth Street", at=[-74.00486293, 40.71663444],
             angle=-31.14, group="building", replace=[[0, 0, 4, 4]],
             frame=420, view=[1, -2, 34, 18.53, 39, 21])

stone = ashlar("e3d6bf")
buff = brick("c3a98e")
trim = "f2e6cf"
relief = "b7a58e"
iron = metal("35393e")
alum = metal("c8ced0")
deck = "beb6a8"
W, E, S, N = -29.418, 31.606, -8.556, 7.657


def build(m):
    def plan(n, end):
        return [(W,S), (E,S), (E,n), (-22.35,n), (-22.35,end), (W,end)]

    # The low shop next door encroaches along the back, including its rear leg.
    m.prism(plan(6.97,12.98), 0, 8.25, stone, cap=False)
    outline = plan(N,13.57)
    m.prism(outline, 8.25, 12.36, stone, cap=False, bottom=True)
    m.prism(outline, 12.36, 39.32, buff, cap=False)
    m.prism(outline, 39.32, 46.7, stone, cap=deck)

    for street, wall in enumerate(m.walls(outline)[:2]):
        length = wall.length
        groups = 3 if street else 12
        step = (length - (1 if street else .6))/groups
        axes = []
        for i in range(groups):
            center = length/2 + (i-(groups-1)/2)*step
            offsets = (-1.59,0,1.59) if street and i == 1 else (-1.06,1.06)
            axes.extend(center+d for d in offsets)
            entry = not street and i == 6
            width = step-.86
            if entry:
                wall.arch(center,.1,3.85,5.02,relief,.08)
                wall.arch(center,.1,3.36,4.78,iron,.12)
                wall.arch(center,.16,3.05,4.54,glass("54707a"),.16)
                for d in (-1.96,1.96):
                    wall.box(center+d,.05,.38,.42,4.98,trim,.14)
                wall.box(center,5,4.66,.62,.25,trim,.18)
                wall.box(center,3.08,4.1,2.24,.12,iron,1.05)
                wall.box(center,3.2,4,2.15,.06,glass("8aa9b0"),1.05)
                if m.detail:
                    for d in (-1.76,1.76):
                        m.beam(wall.pt(center+d,3.16,2),wall.pt(center+d,4.55),.045,iron)
                    for d in (-1.4,-.86,0,.86,1.4):
                        wall.box(center+d,.1,.09,.25,2.92,metal("b08651"),.12)
                continue
            wall.panel(center,.08,width,4.79,iron,.06)
            wall.panel(center,.32,width-.28,4.34,glass("44616b"),.1)
            wall.panel(center,3.22,width,.19,iron,.14)
            if m.detail:
                for d in (-.83,.83):
                    wall.box(center+d,.12,.09,.22,4.65,iron,.1)
                wall.box(center,.05,width,.32,.35,relief,.07)
                wall.panel(center,2.52,1.66,.1,iron,.18)
        for z,h,depth,color in [(5.38,.2,.36,trim),(12.13,.22,.5,trim),
                                (39.14,.24,.52,trim),(46.28,.42,.84,trim)]:
            wall.box(length/2,z,length,depth,h,color)
            if m.detail:
                wall.box(length/2,z-.13,length,depth*.76,.13,relief)
        for base in (5.6,39.32):
            for i in range(groups+1):
                x = length/2 + (i-groups/2)*step
                wall.box(x,base,.53,.32,6.35,stone,.035)
                if m.detail:
                    wall.box(x,base+6.07,.78,.48,.23,trim,.08)
                    wall.panel(x,base+.36,.24,5.45,trim,.22)
            if m.detail:
                for x in axes:
                    wall.panel(x,base+2.94,1.31,.73,relief,.055)
                    wall.panel(x,base+3,1.19,.61,stone,.09)
                    wall.box(x,base+3.12,.34,.21,.34,trim,.06)
        for level in range(12):
            z = 6.16+3.37*level
            for i,x in enumerate(axes):
                width = 1.22 if street and i in (2,3,4) else 1.51
                pane = room_window(("364954","495961","405561")[(i+level*2)%3],*wall.pt(x,z))
                if m.detail:
                    wall.panel(x,z-.07,width+.18,2.38,iron,.045)
                    wall.box(x,z-.14,width+.25,.31,.13,trim,.085)
                wall.panel(x,z,width,2.22,pane,.09)

    # Court and exposed rear return
    for wall,count in [(m.wall((E,N),(-22.35,N)),20),
                       (m.wall((-22.35,13.57),(W,13.57)),3)]:
        for row in range(1,12):
            z = 6.16+row*3.37
            for j in range(count):
                x = wall.length*(j+.5)/count
                if count == 20 and j in (8,9,15):
                    continue
                wall.panel(x,z,1.28,2.05,room_window("4d5a61",*wall.pt(x,z)),.06)
                if m.detail:
                    wall.panel(x,z-.12,1.54,.12,relief,.08)

    # Registered CityGML steps. Each storey has its own continuous silver fascia.
    def tier(ring, z, top):
        m.prism(ring,z,top-.33,metal("526871"),cap=False)
        m.prism(ring,top-.33,top,alum,cap=deck)
        for wall in m.walls(ring):
            count = max(1,round(wall.length/2.1))
            pitch = wall.length/count
            if pitch < .5:
                continue
            for i in range(count):
                x = pitch*(i+.5)
                wall.panel(x,z+.12,pitch-.12,top-z-.52,
                           room_window("809ca7",*wall.pt(x,z)),.06)
                if m.detail:
                    wall.panel(x,z+.15,.065,top-z-.62,iron,.105)
            if m.detail:
                wall.box(wall.length/2,top-.4,wall.length,.27,.09,iron)

    def rect(x,y,r,t):
        return [(x,y),(r,y),(r,t),(x,t)]

    tier([(6.33,S),(14.97,S),(14.97,-3.48),(28.55,-3.48),
          (28.55,N),(-8.42,N),(-8.42,2.68),(2.32,2.68),(2.32,-3.48),(6.33,-3.48)],46.7,52.1)
    tier([(2.32,-3.48),(28.55,-3.48),(28.55,N),(-2.76,N),(-2.76,2.68),(2.32,2.68)],52.1,56.1)
    tier([(10.79,-3.48),(28.55,-3.48),(28.55,N),(2.32,N),(2.32,.12),(10.79,.12)],56.1,60.5)
    tier([(10.79,-3.48),(25.52,-3.48),(25.52,3.12),(28.55,3.12),
          (28.55,N),(2.32,N),(2.32,.12),(10.79,.12)],60.5,65)
    m.prism([(6.93,5.04),(19.2,5.04),(19.2,2.79),(22.2,2.79),
             (22.2,N),(6.93,N)],65,68.5,alum,cap="888b86")
    m.prism([(2.32,2.68),(5.58,2.68),(5.58,5.04),(6.93,5.04),
             (6.93,N),(2.32,N)],65,73.8,"d3d1c8",cap="aaa89d")
    m.box(3.9,2.64,70.82,1.1,.14,2,iron)
    m.box(3.9,2.08,70.68,1.64,1.28,.15,iron)
    m.beam((3.9,1.77,70.72),(8.2,1.77,65),.34,iron,4)
    if m.detail:
        for i in range(12):
            m.box(4.15+i*.35,1.77,70.39-i*.475,.43,1,.1,alum)
        for i in range(6):
            m.box(8+i*1.86,6.25,68.5,1.41,1.52,.39,"777f80")
            m.column(8+i*1.86,6.25,68.89,.54,.09,iron,8)

    # West service court, raised deck, open pergola and parapet
    m.box(-17.08,-.44,46.7,9.35,15.9,4.99,"887f73",top="958d80")
    m.box(-17.1,3.5,51.69,8.9,7.63,2,"988d7f")
    m.box(-21.98,-3.86,46.7,.38,9.25,7,"b59e87")
    m.box(-25.73,8.9,46.7,6.2,8,3.5,"ccc5b8")
    m.box(-25.6,-4.3,46.7,4.65,4.65,1.55,"6d7272")
    m.column(-25.6,-4.3,48.25,1.68,.44,alum,12)
    m.column(-25.6,-4.3,48.69,1.32,.12,iron,12)
    for x in (-12.1,-3.9):
        for y in (-6.6,.56):
            m.box(x,y,46.7,.18,.18,3.1,iron)
        m.box(x,-3.02,49.8,.22,7.5,.18,alum)
    for i in range(8 if m.detail else 4):
        m.box(-8,-6.56+i*(1 if m.detail else 2.34),49.98,8.55,.15,.14,alum)
    m.box(23.26,S+.14,46.7,16.68,.28,.5,trim)
    m.box(E-.14,-.35,46.7,.28,15.82,.5,trim)
