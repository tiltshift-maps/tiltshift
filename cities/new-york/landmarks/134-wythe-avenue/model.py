from art import brick, glass, metal, room_window

PLACE = dict(name="The People’s Firehouse · Former Engine 212",
             at=[-73.95973863, 40.72052229], angle=50.7515,
             group="building", view=[-.3, -11, 7.5, 20.1, 54, -41],
             replace=[[0, 0, 2, 2]])

# Wythe is the negative Y end. Local X runs along the apparatus door.
L, R, F = -3.695, 3.09, -15.27
C = (L + R) / 2
stone, edge, shadow = "d9d3c7", "eee4d1", "958878"
buff, common = brick("dcbf9a"), brick("96634d")
iron, slate = metal("403c39"), "544f50"
red, ruby = "d73328", "98241e"


def build(m):
    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint)

    def front(x, z, w, h, paint, reach=.1, back=.045):
        block(C+x, F+(back-reach)/2, z, w, back+reach, h, paint)

    def panel(x, z, w, h, paint, out):
        assert w > 0 and h > 0
        a, b = C+x-w/2, C+x+w/2
        y = F-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # The shared lot drops twice beyond the engine room.
    def tier(a, b, height, right):
        ring = [(L,a), *right, (L,b)]
        m.prism(ring, 0, height, common, cap=slate)
        for x in (L+.075, 2.98):
            block(x, (a+b)/2, height-.06, .15, b-a, .25, shadow)
        block(C, b-.08, height-.05, 6.45, .16, .22, stone)
        if m.detail:
            for i in range(1, 6):
                block(L+.3+i, (a+b)/2, height-.02, .04, b-a-.4, .045, "6b6260")

    tier(F+.42, -3.88, 14, [(3.115,F+.42),(3.09,-9.59),(3.08,-3.88)])
    tier(-3.88, 10.16, 10.4, [(3.08,-3.88),(3.07,3.87),(3.09,10.16)])
    tier(10.16, 14.6, 4.7, [(3.09,10.16),(3.09,14.6),(-1.32,14.57)])
    # Narrow flue rises just behind the raised right-hand parapet.
    block(2.1, F+1.03, 13.9, 1.55, 1.25, 1.37, buff)
    block(2.1, F+1.03, 15.27, 1.68, 1.36, .13, shadow)
    for x in (1.79, 2.41):
        block(x, F+1.03, 15.39, .43, .54, .04, iron)
    for x, y in ((-1.86, -1.1), (1.33, 8.75)):
        m.column(x, y, 10.36, .135, .54, iron, 8)
        m.column(x, y, 10.9, .2, .085, shadow, 8)

    # Service windows on the two exposed step walls.
    for y, z in ((-3.88,11.18), (10.16,6.75)):
        wall = m.wall((R,y), (L,y))
        for s in (1.38, 3.39, 5.4):
            wall.panel(s,z,1.28,2.13,iron,.035)
            wall.panel(s,z+.09,1.09,1.94,room_window("506270", *wall.pt(s,z)),.07)
            if m.detail:
                wall.panel(s,z+1.09,1.12,.075,iron,.1)
                wall.box(s,z-.1,1.48,.2,.12,stone,.065)

    # Deep door reveal, inset pedestrian leaf and raised coffer grid.
    for sign in (-1, 1):
        front(sign*2.66,0,1.46,4.19,stone,0,.42)
        panel(sign*2.66,0,1.45,.83,shadow,.025)
        front(sign*1.96,0,.13,4.19,red,.06,.41)
        front(sign*2.16,.81,.09,3.77,edge,.065)
        front(sign*2.84,3.54,.32,.26,iron,.18)
        panel(sign*2.84,3.59,.24,.15,"efe4cd",.19)
        front(sign*2.96,2.08,.24,.32,iron,.14)
    front(0,4.19,6.78,1.45,stone,0,.42)
    front(0,4.53,4.36,.09,edge,.07)
    front(0,0,3.86,4.19,ruby,-.32,.42)
    front(-1.68,0,.47,4.17,red,.035,.36)
    panel(.23,.09,3.26,3.85,red,-.29)
    panel(.23,0,3.29,.11,"f6b63d",-.255)
    if m.detail:
        for i in range(6):
            for j in range(7):
                x, z = -1.13+i*.545, .18+j*.53
                panel(x,z,.48,.45,ruby,-.26)
                panel(x,z+.025,.435,.4,"c62822",-.235)
        panel(.78,.12,.96,2.07,ruby,-.2)
        panel(.78,.17,.87,1.96,red,-.16)
        for x in (.57,.99):
            for j in range(4):
                panel(x,.27+.46*j,.33,.36,"b9231e",-.13)
        front(.46,1,.08,.19,iron,-.07,.35)
        for x in (-1.81,1.81):
            front(x,0,.1,.87,"ffc34d",.12,.34)
        m.beam((C-2.63,F,4.47),(C-2.63,F-2.12,7.8),.044,iron,8)
    front(0,4.18,.38,.78,edge,.17)
    front(0,4.8,.53,.22,shadow,.24)
    front(0,5.11,2.68,.32,iron,.095)
    for x in (-3.12,-2.14,2.14,3.12):
        front(x,5.06,.38,.42,edge,.16)
    front(0,5.48,6.78,.18,shadow,.205)
    front(0,5.66,6.78,.11,edge,.27)

    # Two four-light sash groups within a single rusticated arch.
    front(0,5.64,6.78,8.99,buff,0,.42)
    for sign in (-1,1):
        front(sign*2.69,5.77,1.39,.42,stone,.08)
        for i in range(15):
            front(sign*2.7,6.22+i*.42,1.36,.34,buff,.062)
    front(0,8.79,4.09,.87,stone,.1)
    for z in (5.79,9.72):
        panel(0,z,4.06,3,iron,.04)
        for i in range(4):
            x = i-1.5
            paint = room_window(("536877","667887","4e6170","596572")[i],C+x,F,z)
            panel(x,z+.07,.89,1.94,paint,.085)
            panel(x,z+2.13,.91,.78,glass("465361"),.085)
            if m.detail:
                front(x,z+1.08,.93,.073,iron,.13)
                front(x-.48,z,.069,2.94,iron,.14)
        front(0,z+2.01,4.05,.11,iron,.15)
        front(0,z-.06,4.17,.09,shadow,.18)

    def arch(x):
        return 12.46+.36*(1-(x/2)**2)

    for i in range(12):
        a, b = -2+i/3, -2+(i+1)/3
        def point(x, dz, out):
            return (C+x,F-out,arch(x)+dz)
        m.quad(point(a,-.05,.17),point(b,-.05,.17),point(b,.045,.17),point(a,.045,.17),iron)
        m.quad(point(a,.045,.13),point(b,.045,.13),(C+b,F-.13,13.52),(C+a,F-.13,13.52),buff)
        if m.detail:
            m.beam(point(a,.05,.14),(C+a,F-.14,13.5),.021,shadow,5)
    front(0,12.67,.4,.88,edge,.28)
    front(0,13.25,.54,.29,stone,.34)
    front(0,13.52,6.78,.41,shadow,.145)
    for i in range(7):
        front(i-3,13.57,.36,.42,stone,.32)
        if m.detail:
            front(i-3,13.89,.46,.11,edge,.365)
    front(0,13.99,6.78,.16,stone,.43)
    front(0,14.15,6.78,.09,edge,.49)
    front(0,14.63,6.78,.09,stone,.12,.46)
