"""520 West 27th. Local north faces the street."""
from art import glass, metal, room_window

PLACE = dict(name="520 West 27th Street", at=[-74.00364943, 40.75052545],
             angle=-28.4, group="building", view=[0, 3, 20, 18.95, 49, -126],
             detail=52, replace=[[0, 0, 2, 2]])

ink = metal("29303b")
rim = metal("d6dcd9")
slate = "414350"
cement = "b9ada2"
pane = ("658092", "77959f", "4c677b", "94adb1", "52697e", "728895")
outline = [(-14.7,-14.92), (-14.63,-14.92), (14.54,-14.89), (14.76,-14.89),
           (14.79,12.57), (14.79,14.89), (-14.26,14.87), (-14.83,14.87),
           (-14.84,14.17)]


def entrance(m):
    # Gallery to the left when seen from the street. Twin inset stair runs.
    ground = outline[:6] + [(5,14.883),(5,12),(-2.4,12),(-2.4,14.878)] + outline[6:]
    m.prism(ground, 0, 3.6, "a59f95", cap=False)
    m.box(1.3,13.44,3.55,7.4,2.88,.05,rim,top=False)
    for x,w in [(9.9,9.5),(-6.03,6.96)]:
        m.box(x,14.89,.56,w,.12,2.72,glass("b2cfc9"))
        for z in (.48,3.28):
            m.box(x,14.91,z,w+.06,.19,.08,rim)
        if m.detail:
            for i in range(1,5):
                m.box(x+w*(i/5-.5),14.955,.58,.035,.04,2.68,"8caaa9")
    m.box(-12.4,14.9,0,4.4,.11,3.23,ink)
    m.box(-12.4,14.96,0,4.13,.08,3.04,metal("88827d"))
    if m.detail:
        for j in range(16):
            m.box(-12.4,15,.12+j*.18,4.1,.035,.03,"625f60")
        for j in range(13):
            m.box(-9.82,14.91,.67+j*.19,.47,.1,.09,ink)
    m.box(1.3,13.43,0,.16,2.86,3.55,metal("a76439"))
    for x in (3.19,-.59):
        m.box(x,12.64,0,3.62,1.28,.85,slate)
        for j in range(5):
            m.box(x,14.72-j*.32,0,3.62,.32,.17*(j+1),ink)
        for u in (x-.64,x+.64):
            m.box(u,12.04,.85,1.28,.12,2.48,ink)
            m.box(u,12.1,.98,1.17,.07,2.26,glass("46616a"))
            if m.detail:
                m.box((u+x*5)/6,12.16,1.62,.05,.09,.63,rim)
        for u in (x-1.64,x+1.64):
            for y,z in [(14.8,.14),(13.4,.85),(12.81,.85)]:
                m.wire((u,y,z),(u,y,z+.93),.044,ink)
            for h in ([.25,.51,.74,.93] if m.detail else [.93]):
                m.wire((u,14.8,.14+h),(u,13.4,.85+h),.037,ink)
                m.wire((u,13.4,.85+h),(u,12.81,.85+h),.037,ink)


def podium(m):
    entrance(m)
    m.prism(outline,3.6,13.2,slate,cap="afa99f")
    front = m.wall((14.79,14.89),(-14.83,14.87))
    front.box(14.81,3.59,29.57,.2,.29,ink,.065)
    front.box(14.81,13.05,29.58,.21,.21,rim,.06)
    for j in range(3):
        z = 4.24+j*3.04
        for i in range(11):
            s = 1.35+2.69*i
            tint = room_window(pane[(i*3+j*2+i//2)%6],*front.pt(s,z))
            front.panel(s,z,1.58,2.03,rim,.065)
            front.panel(s,z+.07,1.44,1.89,tint,.1)
            if m.detail:
                front.box(s,z+.62,1.48,.06,.057,rim,.12)
                front.box(s,z,1.63,.18,.065,rim,.09)
    if m.detail:
        for i in range(1,49):
            front.panel(i*.604,3.91,.018,9.1,"63636c",.024)
        for i in range(1,30):
            front.panel(14.8,3.91+i*.304,29.54,.016,"63636c",.024)
    # Open deck under the overhanging screen
    for x in (-14.28,-5.42,5.42,14.28):
        m.box(x,6.08,13.2,.56,.76,3.52,"918781")
    m.box(0,-1.8,13.2,25.7,10,3.52,ink)
    for i in range(10):
        m.box(-11.34+2.52*i,3.22,13.37,2.36,.09,2.94,glass("58676c"))
    if m.detail:
        for i in range(15):
            m.box(i*1.85-12.95,9,13.2,.03,11,.02,"827f7c")


def screen(m):
    # Glass block fields separated by dark, continuous mullions
    m.box(-.02,.47,16.72,29.5,12.86,24.28,"c4b8ab",top="b7b3af")
    f = m.wall((14.73,6.9),(-14.77,6.9))
    f.panel(14.75,16.72,29.5,24.28,ink,.04)
    step = 29.5/22
    for j in range(6):
        z = 16.72+j*3.62
        h = 3.62 if j<5 else 4.65
        light = 1.32 if j<5 else 2.88
        for i in range(22):
            s = (i+.5)*step
            # One occupancy decision for adjoining panes of a room
            finish = room_window(pane[(j*3+i//2+i*i)%6],*f.pt((i//2*2+1)*step,z))
            f.panel(s,z+.07,step-.075,h-light-.13,"becdcf" if i%3 else "b3c5c7",.092)
            f.panel(s,z+h-light+.04,step-.075,light-.09,finish,.092)
            if j == 5:
                f.panel(s,39.53,step-.075,1.41,"c9d5d4",.092)
        if m.detail:
            for k in range(1,10 if j<5 else 11):
                f.panel(14.75,z+k*(h-light)/(10 if j<5 else 11),29.45,.026,"8a9fa5",.108)
            if j==5:
                for k in range(1,7):
                    f.panel(14.75,39.53+k*.2,29.45,.026,"8a9fa5",.108)
                f.box(14.75,z+2.87,29.46,.09,.09,ink,.13)
    for i in range(23):
        s = .035+i*(29.43/22)
        if m.detail:
            f.box(s,16.72,.066,.19,24.28,ink,.092)
            if i<22:
                for j in range(1,6):
                    f.panel(s+j*step/6,39.53,.022,1.41,"8a9fa5",.114)
                    for k in range(6):
                        f.panel(s+j*step/6,16.79+k*3.62,.022,2.16 if k<5 else 1.64,"8a9fa5",.114)
    for side in (-1,1):
        wall = m.wall((side*14.75-.02,.47-side*6.43),(side*14.75-.02,.47+side*6.43))
        for i in range(1,9):
            wall.panel(i*1.43,16.74,.038,24.2,"a39991",.03)
        for i in (1,2,3):
            wall.panel(6.43,16.72+i*6.04,12.84,.04,"a39991",.03)


def back(m):
    # Lower wings flanking projecting stair and services
    m.box(-.02,-7.12,13.2,29.42,2.4,22.5,cement,top="9a9690")
    for x in (-9.39,9.39):
        for j in range(6):
            z = 14.04+3.62*j
            for i in range(4):
                u = x+(i-1.5)*2.38
                m.box(u,-8.35,z,2.12,.1,2.31,room_window(pane[(i+j)%6],u,-8.35,z))
                if m.detail:
                    m.box(u,-8.42,z+.74,2.13,.08,.07,ink)
        for i in range(5):
            u=x+(i-2)*1.94
            m.box(u,-6,36.36,1.81,.12,3.56,room_window("6a8089",u,-6,36.36))
    m.box(-.15,-7.15,13.2,8.29,2.46,30.6,"a3988d")
    for j in range(7):
        m.box(.3,-8.4,14.1+j*3.6,1.04,.12,1.92,glass("53606b"))
    for j in range(3):
        for i in range(10):
            x = -12.6+2.8*i
            z = 4.32+j*3.04
            m.box(x,-14.94,z,1.82,.12,1.92,room_window("6f8792",x,-14.94,z))
    m.box(0,-14.76,13.2,29.28,.21,.56,slate)


def plant(m):
    m.box(-.2,-2.5875,41,11.44,6.665,2.8,"91887e")
    m.box(-.18,1.51,41,14.9,1.53,2.8,metal("787875"))
    for x in (-2.44,2.13):
        m.box(x,1.23,43.8,3.92,2.31,1.32,metal("626e75"))
        m.box(x,1.23,45.12,3.99,2.39,.11,rim)
        for u in (x-1,x+1):
            m.column(u,1.23,45.23,.79,.18,ink,12)
            if m.detail:
                m.column(u,1.23,45.41,.49,.06,metal("828783"),12)
        if m.detail:
            for j in range(6):
                m.box(x,2.4,43.91+j*.19,3.87,.08,.06,rim)
    m.column(-1.52,-5.04,43.8,1.86,1.74,"95725a",16)
    for z in (43.88,45.41):
        m.column(-1.52,-5.04,z,1.89,.09,ink,16)
    m.column(-1.52,-5.04,45.54,1.96,.48,metal("76675e"),16,.12)
    for x in (-10.7,10.7):
        m.box(x,.18,41,1.26,1.62,.4,"827f76")
        m.column(x,.18,41.4,.46,.91,metal("949796"),8)
        m.column(x,.18,42.31,.68,.4,rim,8,.38)
    for x in (-14.61,14.57):
        m.box(x,.46,41,.21,12.84,.25,ink)
    m.box(-.02,6.8,41,29,.18,.25,ink)


def build(m):
    podium(m)
    screen(m)
    back(m)
    plant(m)
