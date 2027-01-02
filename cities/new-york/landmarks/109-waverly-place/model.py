"""109 Waverly Place. X follows the street, positive Y faces the garden."""
from art import brick, metal, glass, room_window

L, R, F, B, G = -3.5762, 3.9029, -8.4129, 6.4856, 9.4973
W = R - L
C = (L + R) / 2
PLACE = dict(name="109 Waverly Place", group="building",
             at=[-73.998953, 40.73258492], angle=-32.78387,
             replace=[[0, 0, 2, 2]],
             view=[.15, -5.3, 9, 20.38, 54, 44])

iron = metal("292833")
sand = "a67664"
edge = "c39883"
cream = "f7ebd7"
red = brick("b8563c")
crown = "483333"


def build(m):
    box = m.box
    # Garden level and three full-height floors under the low attic.
    main = [(L,F), (R,F), (3.9016,B), (-3.5774,B)]
    m.prism(main, 0, 2.38, sand, cap=False)
    m.prism(main, 2.38, 17.87, red, cap="958e82")
    m.prism([(-3.5774,B), (.8835,B), (.8833,G), (-3.5777,G)],
            0, 11.6, brick("b46850"), cap="aea092")

    def front(x,z,w,h,d,tint,out=0):
        box(x,F-out-d/2,z,w,d,h,tint)

    def rail(a,b,z,height,n):
        x,y = a
        dx,dy = b[0]-x,b[1]-y
        m.beam((x,y,z+height), (*b,z+height), .045, iron, 6)
        for i in range(n+1):
            u=i/n
            box(x+u*dx,y+u*dy,z,.048,.048,height,iron)

    front(C,2.27,W,.11,.12,edge)
    for z in (.38,.91,1.44,1.97):
        if m.detail:
            for x,w in ((-3.23,.65),(-1.05,1.16),(2.34,3.06)):
                front(x,z,w,.026,.016,"82584d")

    for row,(z,h) in enumerate(((.22,1.64),(2.62,3.2),(7.3,2.48),
                                (11.53,2.18),(14.97,.83))):
        for bay,x in enumerate((C-2.4,C,C+2.4)):
            if bay==2 and row<2:
                continue
            # Buff stone hoods with a very shallow peaked upper moulding.
            frame = sand if row==0 else cream
            front(x,z-.13,1.36,.14,.18,frame)
            front(x,z,1.17,h,.075,frame)
            front(x,z+.07,1.02,h-.14,.035,
                  room_window("435869",x,F,z),.075)
            if row in (1,2,3):
                front(x,z+h,1.36,.22,.145,cream)
                front(x,z+h+.22,1.51,.08,.205,"dfcdb5")
                if m.detail:
                    for s in (-1,1):
                        m.beam((x,F-.17,z+h+.41),(x+s*.75,F-.17,z+h+.30),
                               .069,cream,4)
            if row!=4:
                front(x,z+h/2-.04,1.07,.08,.04,frame,.11)
            if m.detail:
                for dx in (-.17,.17):
                    front(x+dx,z+.06,.028,h-.12,.022,frame,.11)
                for i in range(1,4 if row else 5):
                    if i!=2 and row!=4:
                        front(x,z+h*i/(4 if row else 5),1.03,.03,.02,frame,.133)
                if row==0:
                    for j in range(-3,4):
                        front(x+j*.15,z,.028,h,.03,iron,.155)

    # Raised portal, square pilasters, narrow sidelights and transom.
    door=C+2.4
    front(door,2.25,1.75,3.45,.09,"32272a")
    front(door,2.3,1.07,2.77,.09,iron,.09)
    for s in (-1,1):
        front(door+s*1.03,2.25,.39,3.39,.32,sand)
        front(door+s*1.03,5.42,.48,.22,.39,edge)
        front(door+s*.683,2.43,.185,2.57,.05,glass("423d39"),.09)
    front(door,5.24,1.51,.29,.05,glass("534842"),.09)
    front(door,5.64,2.57,.6,.37,sand)
    front(door,6.24,2.83,.15,.51,edge)
    if m.detail:
        front(door,5.83,2.64,.075,.42,edge)
        front(door,2.55,.84,2.27,.027,"413839",.18)
        front(door-.39,3.2,.06,.37,.07,metal("c1995c"),.21)

    # Broad landing, ten descending treads and paired cast-iron guards.
    front(door,0,2.64,2.25,1.12,sand)
    for i in range(10):
        h=2.25-(i+1)*2.25/11
        front(door,0,2.64,h,.29,sand,1.12+.29*i)
        if m.detail:
            front(door,h-.06,2.67,.06,.055,edge,1.41+.29*i)
    for s in (-1,1):
        x=door+s*1.206
        rail((x,F-.33),(x,F-1.12),2.25,.93,4)
        m.beam((x,F-1.12,3.18),(x,F-4.02,1.135),.06,iron,6)
        for i in range(11):
            y=F-1.12-.29*i
            box(x,y,2.25-i*2.25/11,.065,.065,.94,iron)
            if m.detail:
                box(x,y,2.69-i*2.25/11,.11,.11,.13,iron)
    rail((L+.08,F-1.06),(1.22,F-1.06),0,1.04,24 if m.detail else 8)
    for x in (C-2.4,C):
        front(x,0,1.68,.48,.44,"534946",.48)
        front(x,.48,1.63,.34,.42,"536438",.49)

    # Dark stepped cornice and dentils framing the attic.
    for z,d,h,tint in ((16.15,.16,.18,crown),(16.33,.28,.58,"543932"),
                       (16.91,.51,.18,iron),(17.09,.43,.47,crown),
                       (17.56,.58,.31,"583e37")):
        front(C,z,W-.03,h,d,tint)
    if m.detail:
        for j in range(36):
            front(L+.14+j*.205,16.66,.103,.25,.16,"785549",.28)

    # Modern garden addition. Tall glazing, alternating ventilator stacks.
    for i,(z,h) in enumerate(((.15,3.12),(3.72,3.62),(7.82,3.47))):
        y=G
        box(-1.35,y+.04,z,4.27,.08,h,iron)
        for j,x in enumerate((-2.69,-1.35,-.01)):
            box(x,y+.097,z+.09,1.265,.034,h-.18,
                room_window("537384",x,y,z))
        if m.detail:
            box(-1.35,y+.135,z+h-.68,4.1,.045,.075,iron)
            for k in range(1,5):
                box(-2.69 if i==1 else -.01,y+.16,z+k*h/6,1.28,.04,.051,iron)
        box(2.36,B+.05,z+.3,1.25,.1,h-.68,iron)
        box(2.36,B+.125,z+.4,1.07,.05,h-.9,room_window("526776",2.36,B,z))
        box(2.36,B+.08,z+h-.38,1.42,.16,.15,edge)
    for z in (3.27,7.34,11.29):
        box(-1.35,G+.09,z,4.37,.18,.31 if z>11 else (.48 if z>7 else .45),iron)
    for x in (-2.25,.14,2.5):
        box(x,B+.05,13.47,1.21,.10,2.32,iron)
        box(x,B+.12,13.56,1.03,.04,2.14,room_window("506781",x,B,13.56))
    rail((-3.47,G-.13),(.79,G-.13),11.6,1,10)
    rail((.79,G-.13),(.79,B),11.6,1,5)

    # Front rooflight, recessed timber deck, access and plant along the east.
    box(C,-6.67,17.87,6.9,2.54,.28,iron)
    box(C,-6.67,18.15,6.55,2.21,.09,glass("577584"))
    for j in range(1,8):
        box(C-3.28+j*.82,-6.67,18.24,.059,2.26,.056,iron)
    box(-1.39,.45,17.87,3.82,10.66,.12,"a67e62")
    if m.detail:
        for i in range(30):
            box(-1.39,-4.7+i*.35,17.99,3.75,.025,.012,"775745")
    for x in (-3.17,.42):
        box(x,.48,17.99,.24,10.38,.72,"896855")
        for y in (-4.1,-2.78,4.7):
            box(x,y,18.71,.32,1.04,.19,"627341")
    box(2.1,.35,17.87,2.26,5.37,.91,"a49d93",top="dad5c7")
    for y in (-3.36,4.23,5.49):
        box(2.62,y,17.87,1.27,1.04,.69,metal("726f69"))
        if m.detail:
            m.column(2.62,y,18.56,.39,.08,iron,10)
    rail((L+.1,-5.24),(R-.1,-5.24),17.87,1.03,12)
    rail((L+.1,B-.14),(R-.1,B-.14),17.87,1.03,12)
