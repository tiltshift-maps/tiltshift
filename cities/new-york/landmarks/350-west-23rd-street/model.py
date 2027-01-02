"""Modern 23. The front wall walks from the red rowhouse toward Ninth."""
from art import brick, glass, metal, room_window, clear_glass

PLACE = dict(name="Modern 23", group="building", at=[-74.00061117, 40.74592379],
             angle=-28.32, view=[0, 5, 15, 19.94, 61, -139], detail=52,
             replace=[[0, 0, 3, 3]])

charcoal = brick("49474b")
slate = metal("818c94")
silver = metal("c5c9c4")
ink = "273640"
deck = "c4bdae"
blue = ("577d89", "7696a0", "69909f", "628593", "82a1a8")
east, west = (7.639,11.319), (-7.825,11.783)
back = [(-7.82338,-10.16325),(.168,-10.265),(.18,-14.302),(5.081,-14.3),
        (5.08,-9.398),(7.643,-9.397)]


def build(m):
    # Steps at the garden, then two independent terrace recesses at the street.
    m.prism(back+[east,west,(-7.82263,-7.30474)],0,16,charcoal,deck)
    m.prism([back[0],back[1],(.168,-9.398),back[-1],east,west],
            16,19.1,charcoal,deck)
    garden = [(-7.823,-7.55),(-2.05,-7.55),(-2.05,-6.65),(1.15,-6.65),
              (1.15,-6.18),(7.642,-6.32)]
    m.prism(garden+[east,west],19.1,21.7,charcoal,deck)
    notch = [(-1.55,11.595),(-1.55,8.06),(-7.825,8.2)]
    m.prism(garden+[east]+notch,21.7,22.1,charcoal,deck)
    m.prism(garden+[(7.64,8.14),(4.61,8.11),(4.61,11.41)]+notch,
            22.1,25.2,charcoal,deck)
    # Central spine and stepped lift house, with the high projecting screen.
    m.prism([(-2.05,-6.65),(1.15,-6.65),(1.39,2.52),(-1.77,2.62)],
            25.2,29.8,slate,"777875")
    m.prism([(-1.77,2.62),(2.2,2.48),(2.33,7.51),(.54,7.54),
             (.58,9.7),(-1.52,9.77)],25.2,32.6,metal("979da2"),"666668")
    m.box(.02,10.5,25.2,3.02,2.05,3.53,charcoal)
    m.box(3.04,5.92,25.2,3.03,4.24,3.03,"b6bec0")
    front = m.wall(east,west)

    def screen(w, start, width, z, count, h, doors=(), vents=()):
        step = width/count
        w.panel(start+width/2,z,width,h,ink,.026)
        for i in range(count):
            s = start+step*(i+.5)
            door = i in doors or i-1 in doors
            w.panel(s,z+.06,step-(.105 if door else .054),h-.12,
                    room_window(blue[(i+int(z))%5],*w.pt(s,z)),.055)
            if m.detail and i:
                # Deep dark gasket continues down over the spandrel.
                w.box(s-step/2,z-.31,.043,.098,h+.29,ink,.045)
            if door and m.detail:
                w.panel(s,z+.025,step,.075,silver,.075)
                w.panel(s,z+h-.1,step,.075,silver,.075)
                w.panel(s-step*.5,z+.1,.082,h-.2,silver,.075)
                if i-1 in doors:
                    w.panel(s+step*.5,z+.1,.082,h-.2,silver,.075)
            if i in vents:
                if m.detail:
                    w.panel(s,z+.04,.32,h-.08,silver,.097)
                w.panel(s,z+.14,.145,h-.28,"ac542f",.118)
        w.panel(start+width/2,z-.33,width,.32,slate,.048)
        if m.detail:
            w.box(start+width/2,z-.04,width,.115,.046,silver,.055)

    def juliet(w,s,z):
        if not m.detail:
            w.box(s,z-.14,1.88,.60,1.33,slate,.295)
            return
        w.box(s,z-.14,1.88,.59,.15,ink,.29)
        w.box(s,z,1.88,.11,1.15,slate,.54)
        for dx in (-.875,.875):
            w.box(s+dx,z,.13,.48,1.13,slate,.24)
        if m.detail:
            w.panel(s,z+.27,1.86,.033,"505b63",.616)
            w.box(s,z+1.15,1.89,.14,.045,silver,.54)

    def fence(a,b,z):
        w = m.wall(a,b)
        n = max(1,round(w.length/(1.4 if m.detail else 2.4)))
        w.panel(w.length/2,z+.07,w.length-.06,.89,clear_glass("96bcc4"),0)
        for i in range(n+1):
            w.box(.034+(w.length-.068)*i/n,z,.06,.07,1.01,ink)
        w.box(w.length/2,z+1,w.length,.08,.062,slate)

    # Staggered pairs of French doors. First residential floor has no boxes.
    for j,(doors,vents) in enumerate([((),(5,10,15)),((0,9),(4,7,14)),
                                     ((4,14),(1,7,12)),((1,9),(4,14)),
                                     ((5,12),(2,9)),((1,),(4,))]):
        z = 4.22+3.42*j
        n = 16 if j<5 else 8
        screen(front,.53,.90*n,z,n,3.03,doors,vents)
        for i in doors:
            juliet(front,.53+.9*(i+1),z)
    # Lobby portal, service door and two different low street walls.
    front.box(2.15,.38,4.16,.21,2.01,brick("38383d"),.1)
    front.panel(2.16,2.43,3.83,.91,glass("364752"),.06)
    front.panel(4.91,0,1.16,3.42,metal("49545c"),.055)
    front.box(7.41,.5,2.78,.32,2.87,silver,.15)
    front.panel(7.41,.61,2.57,2.65,glass("b95524"),.33)
    front.panel(7.87,.62,.13,2.61,"ff8937",.35)
    for s in (9.34,10.35):
        front.panel(s,.03,.964,3.38,glass("38545b"),.057)
    front.box(9.85,.93,.06,.13,1.16,silver,.1)
    front.box(13.18,0,4.5,.14,1.97,"e2dcce",.07)
    front.box(11.18,1.97,.5,.14,1.46,"e2dcce",.07)
    for s in (12.88,14.27):
        front.panel(s,2.6,1.3,.68,glass("384449"),.05)
    front.box(13.54,2.42,3.06,.25,.15,slate,.11)
    if m.detail:
        for i in range(14):
            front.panel(11.16+i*.31,.05,.022,1.91,"aaa89e",.157)
        for i in range(14):
            m.box(-1.39+.217*i,11.54,25.21,.038,.055,3.48,"777779")
    screen(m.wall(notch[1],notch[2]),.25,5.75,22.16,6,2.78,(),(4,))
    screen(m.wall((7.64,8.14),(4.61,8.11)),.13,2.76,22.53,3,2.43)
    screen(m.wall((4.555,8.04),(1.525,8.04)),.09,2.85,25.62,3,2.42,(),(1,))
    fence((-1.72,11.41),(-7.68,11.59),21.7)
    fence((7.48,11.17),(4.78,11.25),22.1)
    fence((4.47,11.23),(1.66,11.31),25.2)
    fence((-1.76,7.94),(-7.65,8.06),25.2)
    fence((4.45,7.93),(1.62,7.93),28.23)
    for x,y,z in [(-4.3,10.6,21.7),(-4.8,7.25,25.2)]:
        m.box(x,y,z,3.87,.69,.46,"69625a")
        if not m.detail:
            m.box(x,y,z+.46,3.82,.54,.74,"76834f")
            continue
        for i in range(8):
            m.box(x-1.68+i*.48,y,z+.46,.46,.54,.44+.15*(i%3),"76834f")

    # Projecting garden wing, open balconies and sheltered bedroom glazing.
    rear = m.wall(back[0],back[1])
    for j in range(5):
        z = .69+3.61*j
        screen(rear,.41,6.96,z,7,2.84)
        if j<4:
            screen(m.wall(back[2],back[3]),.28,4.32,z,4,2.84)
        screen(m.wall(back[4],back[5]),.25,2.07,z,2,2.84)
        if j == 4:
            screen(m.wall((.168,-9.398),back[4]),.27,4.36,16.42,4,2.31)
        if j:
            m.box(-3.22,-10.88,z-.23,3.05,1.46,.2,slate)
            fence((-4.68,-11.53),(-1.76,-11.53),z-.03)
            for x in (-4.68,-1.76):
                fence((x,-11.44),(x,-10.32),z-.03)
    for z in (19.65,22.61):
        for a,b in ((0,1),(2,3),(4,5)):
            wall = m.wall(garden[a],garden[b])
            screen(wall,.33,wall.length-.66,z,round(wall.length),2.35)
    fence((.32,-14.14),(4.94,-14.14),16)
    fence((-7.69,-9.99),(-.02,-10.09),19.1)
    fence((.34,-9.24),(7.46,-9.24),19.1)
    # Long marginal roof curbs and a bank of small condenser housings.
    for x in (-7.68,7.5):
        m.box(x,.96,25.2,.22,14.1,.45,slate)
    for x,y in [(-6.68,-4),(-6.68,-2),(-6.68,0),(6.51,-3),(6.51,-1),
                (6.51,1),(.98,-12), (2.69,-12)]:
        z = 16 if y==-12 else 25.2
        m.box(x,y,z,1.17,1.49,.74,metal("929791"))
        if m.detail:
            m.column(x,y,z+.74,.44,.105,"424d51",12)
            for k in range(-3,4):
                m.box(x+.106*k,y,z+.845,.034,.78-.035*k*k,.032,slate)
            grille = m.wall((x-.585,y-.745),(x+.585,y-.745))
            for k in range(5):
                grille.panel(.585,.13+z+.105*k,.97,.042,ink)
            m.box(x,y,z+.845,.22,.22,.04,silver,bottom=False)
    for x in (-4.8,4.74):
        m.box(x,-2.3,25.2,.47,6.23,.36,silver)
    for y in (-5.4,-3.6,-1.8,0):
        m.box(-.43,y,29.8,1.65,1.22,.41,"585f62")
        if m.detail:
            m.box(-.43,y,30.21,1.53,1.11,.16,silver)
            for i in range(6):
                m.box(-1.03+.24*i,y,30.37,.11,.9,.034,slate)
    if m.detail:
        # Fine horizontal courses on the projecting grille and jambs.
        for i in range(26):
            m.box(.02,11.531,25.27+.135*i,3.01,.034,.022,"686469")
        for side in (.26,15.2):
            for i in range(3):
                front.panel(side+.145*(i-1),3.6,.024,17.98,"797779",.033)
        for s in (8.86,9.845,10.83):
            front.box(s,.02,.048,.105,3.42,silver,.052)
        front.box(9.85,3.44,2.13,.27,.09,slate,.13)
