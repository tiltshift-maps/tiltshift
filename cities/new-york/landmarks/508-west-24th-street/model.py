"""508 W 24. Street is local north, High Line to the east."""
from art import glass, room_window, metal, clear_glass, warm

PLACE = dict(name="508 West 24th Street", at=[-74.00457334, 40.74848793],
             angle=-28.91, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 4, 20, 19.54, 59, -117], frame=390)

stone = "e1dbcf"
rib = "bcb8ad"
steel = metal("252e35")
deck = "b9b4a9"
W, N = 11.56, 15.02
back = -6.32


def build(m):
    # Each industrial sash gets one occupancy decision across all lights.
    def ribbon(a, b, z, h, count):
        wall = m.wall(a, b)
        pitch = wall.length / count
        wall.panel(wall.length/2, z, wall.length, h, steel, .027)
        for i in range(count):
            p = (i+.5)*pitch
            col = ("516674", "647888", "405667", "536875", "738592")[int(z+i*3) % 5]
            wall.panel(p, z+.09, pitch-.085, h-.18,
                       room_window(col, *wall.pt(p, z)), .058)
            if m.detail:
                wall.panel(p, z+.08, .042, h-.16, steel, .084)
        for j in ([1, 2, 3] if m.detail else [2]):
            wall.panel(wall.length/2, z+h*j/4-.024, wall.length, .048, steel, .11)
        if m.detail:
            wall.box(wall.length/2, z-.055, wall.length, .17, .064, steel, .065)

    def flutes(a, b, z, height):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, z, wall.length, height, rib, .024)
        if m.detail:
            n = round(wall.length/.17)
            for i in range(n):
                wall.panel((i+.5)*wall.length/n, z, .052, height, "95948e", .044)

    def guard(a, b, z, h=.92):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, h, clear_glass("94adb4"), 0)
        w.box(w.length/2, z+h-.04, w.length, .068, .055, steel)
        n = int(w.length/1.65)+1
        for i in range(n+1):
            p = .04+(w.length-.08)*i/n
            m.wire(w.pt(p,z), w.pt(p,z+h), .023, "384149")

    # Recessed lobby and two-part gallery frontage.
    plan = [(-W,-N),(W,-N),(W,N),(-4,N),(-4,13.6),(-7.65,13.6),(-7.65,N),(-W,N)]
    m.prism(plan, 0, 3.35, rib)
    m.box(0,0,3.35,2*W,2*N,1.65,stone,top=deck,bottom=False)
    flutes((-7.65,N),(-W,N),.14,3.21)
    flutes((.4,N),(-4,N),.14,3.21)
    door = m.wall((-4,13.6),(-7.65,13.6))
    door.panel(1.825,0,3.65,3.35,steel)
    for i in range(4):
        door.panel(.456+i*.912, .07, .83, 3.16,
                   warm("bea483") if i==1 else glass("796a59"), .07)
    m.box(-5.825,15.67,3.34,4.36,4.32,.41,stone)
    m.box(-5.825,15.7,3.29,4,4.15,.05,"966445")
    gallery = m.wall((W,N),(.4,N))
    gallery.panel(5.58,0,11.16,3.35,steel)
    for i in range(8):
        gallery.panel(.6975+1.395*i,.09,1.29,3.13,glass("61727a" if i<6 else "374952"),.073)
    if m.detail:
        gallery.panel(5.58,2.68,11.16,.08,steel,.11)
        for i in (1,2):
            door.box(1.62+.4*(i-1),.85,.045,.08,.87,"c4a376",.102)
            m.column(-7.9+i*1.38,16,3.26,.09,.03,warm("ffeabb"),8)

    # Six wraparound floors, with a solid spine on the High Line side.
    m.box(0,(N+back)/2,5,2*W,N-back,22.8,stone,top=deck,bottom=False)
    for floor in range(6):
        z = 5.05+floor*3.8
        ribbon((W,N),(-7.8,N),z,2.44,12)
        flutes((-7.8,N),(-9.1,N),z,2.44)
        ribbon((-9.1,N),(-10.56,N),z,2.44,1)
        ribbon((W,back),(W,2.65),z,2.44,6)
        flutes((W,2.65),(W,6.05),z,2.44)
        ribbon((W,6.05),(W,N),z,2.44,6)
        ribbon((-10.65,back),(-8.8,back),z,2.44,1)
        ribbon((-7.55,back),(W,back),z,2.44,12)
        # Slab plus raised solid breast, glass above the concrete.
        y = back-2.12
        m.box(2,y+1.06,z-.51,19.12,2.12,.33,stone,top=deck)
        m.box(2,y+.105,z-.18,19.12,.21,.77,stone,bottom=False)
        guard((-7.51,y+.105),(11.51,y+.105),z+.59,.36)
        for x in (-7.49,11.49):
            guard((x,y+.21),(x,back),z-.18,1.13)
        if m.detail:
            for wall in (m.wall((W,N),(-W,N)), m.wall((W,back),(W,N))):
                for i in range(1,10):
                    wall.panel(i*wall.length/10,z-1.28,.023,1.21,"afa99e",.02)
    m.wall((W,2.65),(W,6.05)).clock(1.7,25.27,.97,.09,"ede9dd","303639")

    # Stepped penthouse with a narrow return to the street on the west.
    upper = [(-W,back),(8.1,back),(8.1,10.55),(-6.35,10.55),(-6.35,N),(-W,N)]
    m.prism(upper,27.8,40.23,stone,cap="c4bfb4")
    for i in range(3):
        z = 27.96+4.03*i
        ribbon((8.1,10.55),(-6.35,10.55),z,2.58,9)
        ribbon((-6.35,N),(-10.35,N),z,2.58,3)
        ribbon((-6.35,10.55),(-6.35,N),z,2.58,3)
        ribbon((8.1,back),(8.1,10.55),z,2.58,11)
        ribbon((-10.55,back),(8.1,back),z,2.58,12)
    guard((W-.12,N-.12),(-6.35,N-.12),27.8)
    guard((W-.12,back),(W-.12,N-.12),27.8)
    guard((8.1,back+.1),(W-.12,back+.1),27.8)
    for a,b in zip(upper,upper[1:]+upper[:1]):
        guard(a,b,40.23,.62)

    # Service enclosure, banked condensers and an open eastern roof deck.
    m.box(-4.15,4.85,40.23,12.1,5.95,3.22,"c9c5ba",top="aaa9a0",bottom=False)
    m.box(-.26,4.35,43.45,2.1,4.1,.61,"919590",bottom=False)
    m.box(-5.6,-2.17,40.23,9.4,6.55,.38,"555c5b",bottom=False)
    for i in range(5):
        for j in range(3):
            x,y = -9.2+i*1.8, -4.18+j*2
            m.box(x,y,40.61,1.51,1.64,1.02,"989b96",top="d4d2c6",bottom=False)
            m.column(x,y,41.63,.54,.085,"495452",10 if m.detail else 6)
            if m.detail:
                m.column(x,y,41.715,.16,.045,"929795",8)
    for i in range(8):
        m.box(-9.1+i*.94,5,43.45,.68,1.37,.32,"eeeae0",bottom=False)
    if m.detail:
        for j in range(6):
            m.box(1.93,4.85,40.62+j*.38,.12,4.7,.19,"757e7d")
    for x,y in ((5,7),(5,-3),(6.7,2)):
        m.box(x,y,40.23,1.34,2.7,.38,"a39c8d",bottom=False)
        m.box(x,y,40.61,1.23,2.57,.27,"788159",bottom=False)
