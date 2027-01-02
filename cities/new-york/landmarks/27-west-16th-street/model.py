"""Through block apartments, local x along West 16th towards Fifth."""
from math import cos, sin, tau
from art import brick, metal, glass, room_window

PLACE = dict(name="True North Flatiron 27", group="building",
             at=[-73.99437766, 40.73839504], angle=-29.09,
             replace=[[0, 0, 3, 3]], view=[1.2, -21, 13, 19.94, 43, 32], frame=345,
             anchor=[1, -15, 27.2])

clay = brick("ad5741")
common = brick("945144")
stone = "d4c7ad"
iron = metal("343d40")
bronze = metal("756953")
copper = metal("405958")
roof = "e2dfd4"


def build(m):
    # The unregistered outline runs to -6.26 on the west. Fit the
    # two projecting survey walls only along their contact intervals.
    m.prism([(-6.26,-23), (8.67,-23), (8.67,5.02), (-6.26,5.02),
             (-6.26,-3.67), (-5.71,-3.67), (-5.71,-6.89),
             (-5.68,-21.61), (-6.26,-21.61)], 0, 24.3, common, cap="82786e")
    m.prism([(-6.26,-23),(8.67,-23),(8.67,-14.4),(5.76,-14.4),
             (3.2,-11.47),(2.82,-10.4),(-1.47,-10.4),(-.85,-11.77),
             (-3.44,-14.57),(-5.68,-14.57),(-5.68,-21.61),(-6.26,-21.61)],
            24.3, 27.2, common, cap=roof)
    m.prism([(-6.26,-3.67),(-2.41,-3.67),(-1.85,-4.32),(-1.06,-4.32),
             (-.33,-5.77),(.29,-5.72),(2.65,-3.4),(8.67,-3.4),
             (8.67,5.02),(-6.26,5.02)],24.3,27.4,common,cap=roof)
    m.prism([(-1.47,-10.4),(2.53,-10.4),(2.5,-7.77),(-1.86,-7.77),
             (-1.81,-8.25),(-.73,-8.78)],24.3,28.8,"997769",cap=roof)
    tower = [(-5.25,-9.66),(-1.88,-11.21),(-.73,-8.78),(-4.13,-7.17)]
    m.prism(tower,24.3,32.2,brick("895346"),cap=roof)
    m.prism([(-6.26,5.02),(1.31,5.02),(1.29,7.1),(1.29,15.39),
             (-5.71,15.39),(-5.73,7.42),(-6.26,7.42)],0,8.8,common,cap="777674")
    m.prism([(-5.71,15.39),(1.29,15.39),(1.29,31.94),(-5.72,31.94),
             (-5.65,27.33),(-5.7,22.01)],0,21.7,brick("66514b"),cap="aaa69e")
    m.box(-.69,23.8,21.7,3.96,2.84,2.5,"79645c",top=roof)

    def pane(wall,x,z,w,h,split=False):
        assert w > .25 and h > .32
        paint = room_window("67808a", *wall.pt(x,z))
        wall.panel(x,z,w,h,paint,.125)
        if m.detail:
            wall.panel(x,z+h*.46,w,.085,iron,.155)
            if split:
                wall.panel(x,z,.075,h,iron,.18)
            wall.box(x,z-.09,w+.12,.22,.095,bronze,.09)

    # Continuous metal spandrels in four slots through the brick piers.
    front = m.wall((0,-23),(1,-23))
    front.panel(1.205,0,14.93,27.2,clay,.025)
    for x,w in [(-3.16,1.64),(.27,1.75),(2.14,1.75),(5.57,1.64)]:
        front.box(x,0,w+.17,.12,24.5,iron,.045)
        for i in range(5):
            z = 8.68+3.16*i
            pane(front,x,z,w,2.49,True)
            if m.detail:
                front.panel(x,z+2.55,w-.13,.47,bronze,.13)
        if x != -3.16:
            for z,h in [(1.12,2.79),(4.65,2.05)]:
                pane(front,x,z,w,h,True)
        else:
            pane(front,x,4.65,w,2.05,True)
    for x,w in [(-5.14,2.22),(-1.84,.9),(4.23,.88),(7.55,2.2)]:
        for z in (1.38,3.39,5.4):
            front.box(x,z,w,.19,.96,stone,.08)
    for z,h,d,col in [(0,.77,.27,iron),(6.81,.92,.26,stone),(7.73,.21,.41,bronze),
                      (7.94,.42,.49,stone),(8.36,.16,.56,"efe1c2"),
                      (24.04,.22,.31,copper),(24.26,1.03,.25,copper),
                      (25.29,.24,.67,iron),(25.53,.24,.86,copper),
                      (27.04,.16,.21,bronze)]:
        front.box(1.205,z,14.93,d,h,col,d/2-.01)
    for x in (-5.7,-4.71,-1.56,3.97,7.12,8.11):
        front.box(x,23.58,.46,.54,1.71,copper,.25)
        if m.detail:
            front.box(x,24.85,.63,.71,.26,"67807a",.34)
            front.box(x,23.48,.56,.42,.17,iron,.2)
    if m.detail:
        for i in range(24):
            front.box(-5.88+i*.615,25.1,.18,.46,.19,copper,.31)
    # Central medallion and entrance on left, raised above the basement.
    front.box(1.2,6.57,2.03,.67,1.83,stone,.32)
    m.beam((1.2,-23.61,7.52),(1.2,-23.745,7.52),.75,iron,20)
    for y,r,c in [(-23.75,.77,iron),(-23.78,.6,"f3e5cb")]:
        ring = [(1.2+r*cos(tau*i/20),y,7.52+r*sin(tau*i/20)) for i in range(20)]
        for i,a in enumerate(ring):
            m.tri((1.2,y,7.52),a,ring[(i+1)%20],c)
    m.box(-3.16,-23.79,0,2.68,1.58,1.07,"8b8375")
    for i in range(5):
        m.box(-3.16,-24.73-i*.3,0,2.55,.3,.89-i*.178,"b7ad9c")
    for x in (-4.39,-1.93):
        for y,z in [(-23.27,1.07),(-24.54,1.07),(-25.94,.18)]:
            m.box(x,y,z,.075,.075,1,iron)
        for h in ([.41,.69,.96] if m.detail else [.96]):
            m.rail([(x,-23.27,1.07+h),(x,-24.54,1.07+h),(x,-25.94,.18+h)],.047,iron)
        m.beam((x,-23,4.94),(x,-24.47,4.15),.045,iron)
    front.box(-3.16,3.89,2.99,1.76,.28,iron,.86)
    front.box(-3.16,1.07,1.88,.26,2.82,bronze,.11)
    front.panel(-3.16,1.26,1.52,2.4,glass("374a4e"),.26)
    front.box(-2.58,1.85,.065,.13,.85,stone,.28)

    # Court elevations and smaller 17th Street end.
    back = m.wall((0,5.02),(-1,5.02))
    side = m.wall((8.67,0),(8.67,1))
    for i in range(7):
        for x in (-4.56,-2.12,.3,2.58,4.95,7.22):
            if i>=2 or x>1.4:
                pane(back,-x,1.04+3.76*i,1.33,2.22)
        for y in (-2.07,.65,3.42):
            pane(side,y,1.04+3.76*i,1.2,2.22)
    north = m.wall((0,31.94),(-1,31.94))
    north.box(2.21,0,6.96,.1,3.66,"ac9887")
    north.box(2.21,18,6.96,.1,3.7,"b8a895")
    for x in (1.06,3.36):
        north.box(x,3.66,.42,.21,14.34,"a69281")
    for i in range(6):
        for x in ((.71,3.71) if i==5 else (-.09,2.21,4.51)):
            pane(north,x,.92+3.56*i,1.22,1.97)
            if not i and m.detail:
                for dx in (-.46,-.23,0,.23,.46):
                    north.box(x+dx,.91,.04,.07,2,iron,.19)
    for i in range(1,6):
        z = .7+3.56*i
        north.box(2.21,z-.12,4.87,1.02,.12,iron,.51)
        for j in range(9):
            north.box(.01+j*.55,z,.055,.055,.97,iron,.98)
        for h in ([.45,.94] if m.detail else [.94]):
            north.box(2.21,z+h,4.5,.07,.065,iron,.98)
        if i<5:
            for d in (.23,.79):
                m.beam(north.pt(.31,z,d),north.pt(4.11,z+3.56,d),.073,iron)
            if m.detail:
                for k in range(1,12):
                    north.box(.31+k*3.8/12,z+k*3.56/12,.28,.63,.055,iron,.51)
    for x in (-4.86,-2.2,.35):
        m.box(x,31.8,21.7,.075,.075,.82,iron)
    m.box(-2.25,31.8,22.48,5.32,.08,.08,iron)

    # Shallow coping and terrace-facing lights on the two high roofs.
    for x in (4.19, 5.87, 7.55):
        pane(m.wall((0,-3.4),(1,-3.4)),x,24.73,1.16,2.08)
    for x in (-4.56, 6.62, 7.99):
        pane(m.wall((0,-14.4 if x>0 else -14.57),(-1,-14.4 if x>0 else -14.57)),
             -x,24.72,.99,1.91)
    if m.detail:
        for x in (-5.51,8.49):
            m.box(x,-18.85,27.2,.18,8.23,.18,stone)
            m.box(x,.76,27.4,.18,8.3,.18,stone)
        m.box(1.21,4.82,27.4,14.22,.18,.19,stone)
        for x in (-5.46,-5.19):
            m.column(x,-13.39,24.3,.095,2.26,iron,8)
        m.box(-2.31,10.61,8.8,2.6,1.74,.23,iron,top=glass("72868b"))
    for x,y,z,w,d in [(-2,1,27.4,1.45,.89),(5.8,.4,27.4,1.8,1.13),
                      (6.4,-18,27.2,.96,1.2),(-2.4,-16.7,27.2,1.36,.75),
                      (-1.27,27.4,21.7,1.44,1.32)]:
        m.box(x,y,z,w,d,.49,"b5b6af",top="747d7c")
        if m.detail:
            m.column(x,y,z+.49,.28,.08,iron,10)
    m.box(6,-8.5,24.3,4,3.1,.13,"69806a")
    if m.detail:
        for x in (-4.7,6.98):
            for i in range(3):
                m.column(x,-20+i*.66,27.2,.115,.63,bronze,8)
