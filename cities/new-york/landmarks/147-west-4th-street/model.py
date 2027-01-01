from art import brick, glass, metal, room_window, warm

PLACE = dict(name="147 West 4th Street", group="building",
             at=[-74.00033603, 40.73163175], angle=-32.81948,
             view=[-.4, -9.8, 8.5, 20.9, 64, 45],
             replace=[[0, 0, 1.5, 1.5]])

F = -11.3195
iron = metal("302c2c")
stone = "a88170"
edge = "cfaa91"
slate = "393939"
roof = "c6c2b8"
rear = brick("a35e47")


def build(m):
    # Keep the slight skew in the photogrammetric side lines.
    a, b = (-3.984, F), (3.1731, F)
    c, d = (3.1717, 2.3238), (-3.9854, 2.3238)
    e = (-1.7314, 2.3238)
    g, h = (3.1713, 6.48), (-1.7318, 6.48)
    j, k = (3.1706, 13.585), (-1.7325, 13.585)
    for u,v in ((b,c),(c,d),(d,a)):
        m.quad((*u,-.4),(*v,-.4),(*v,17.3),(*u,17.3),rear)
    m.cap([a,b,c,d],17.3,roof)
    m.quad((*a,-.4),(*b,-.4),(*b,17.3),(*a,17.3),"b39381")
    m.prism([e,c,g,h], -.4, 11.1, rear, roof)
    m.prism([h,g,j,k], -.4, 3.8, "af8671", roof)
    front = m.wall((0,F), (3,F))
    B = front.box
    P = front.panel

    def sash(w, x, z, width, ht, french=False):
        tint = room_window("51606a", *w.pt(x,z))
        w.panel(x,z-.06,width+.16,ht+.15,"443633",.025)
        w.panel(x,z,width,ht,tint,.055)
        w.box(x,z-.14,width+.27,.26,.14,stone,.09)
        if m.detail:
            w.box(x,z+ht+.07,width+.19,.14,.13,"886657",.055)
            w.box(x,z-.06,width+.29,.29,.05,edge,.09)
            for u in (-width/2,width/2):
                w.box(x+u,z,.045,.07,ht,iron,.08)
            w.panel(x,z+ht*.5,width,.065,iron,.095)
            if french:
                w.panel(x,z,.066,ht,iron,.1)
                for t in (.25,.75):
                    w.panel(x,z+ht*t,width,.035,iron,.1)

    for i,(z,ht) in enumerate(((7.1,2.61),(10.95,2.09),(14.2,1.69))):
        for x in (-2.72,-.55,1.77):
            sash(front,x,z,1.04,ht,i<2)
    # Parlor glazing below a continuous transom.
    P(-1.59,3.04,4.16,3.14,slate,.03)
    for x in (-2.95,-1.6,-.25):
        P(x,3.2,1.22,2.85,room_window("74828b",x,F,3.2),.07)
        if m.detail:
            for z in (4.28,5.34):
                B(x,z,1.26,.08,.075,iron,.1)
            for z in (3.48,3.76,4.04,4.56,4.84,5.12):
                P(x,z,1.21,.027,"adaba1",.09)
    B(-1.6,2.93,4.35,.28,.12,stone,.1)
    if m.detail:
        for x,z in ((-.25,3.2),(-2.47,7.1),(-.55,10.95),(-2.72,14.2)):
            B(x,z,.65,.46,.42,"c7bfb0",.25)
            P(x,z+.05,.55,.31,"565451",.5)
            for t in range(4):
                P(x,z+.09+t*.07,.55,.025,"999994",.52)
        B(-.55,7.1,1.05,.32,.17,"814c37",.23)
        for t in range(7):
            m.column(-.96+t*.14,F-.25,7.27,.095,.1,"607144",6)
    # Brownstone portal and raised double doors.
    P(1.78,2.02,1.96,3.49,"48342e",.04)
    front.arch(1.78,2.06,1.91,4.04,"332b29",.06)
    P(1.78,2.1,1.76,3.22,"312c29",.085)
    P(1.78,5.02,1.76,.49,glass("343d42"),.11)
    for x in (.74,2.82):
        B(x,2.01,.32,.41,3.58,stone,.17)
        B(x,5.47,.47,.53,.18,edge,.21)
        if m.detail:
            B(x,2.06,.4,.5,.45,edge,.21)
            B(x,2.51,.21,.06,2.93,"b99279",.39)
            B(x,5.37,.41,.47,.1,"815f50",.2)
    B(1.78,5.65,2.51,.36,.64,stone,.14)
    front.arch(1.78,5.46,1.64,.83,"40302c",.34)
    B(1.78,6.26,2.65,.54,.14,"815f50",.21)
    B(1.78,6.4,2.74,.63,.13,edge,.23)
    if m.detail:
        for x in (1.35,2.21):
            for z,ht in ((2.35,.68),(3.24,1.55)):
                P(x,z,.68,ht,"57443a",.13)
                P(x,z+.055,.57,ht-.11,"282527",.15)
            B(x,3.21,.06,.11,.29,metal("b78d50"),.19)
    for t in range(10):
        B(1.78,0,1.88,.285,2.1-.21*t,stone,.51+.28*t)
        if m.detail:
            B(1.78,2.04-.21*t,1.93,.31,.065,edge,.52+.28*t)
    B(1.78,0,1.88,.38,2.1,stone,.18)
    for x in (.86,2.7):
        m.beam(front.pt(x,3.02,.51),front.pt(x,1.04,3.16),.052,iron)
        for t in range(10 if m.detail else 2):
            f = t/(9 if m.detail else 1)
            B(x,2.03-1.98*f,.055,.06,1.02,iron,.51+2.65*f)
    # Below-grade bar. Dark stair well at map grade, shortened exposed door.
    B(-1.57,.03,1.55,1.82,.185,"332927",.91)
    if m.detail:
        for t in range(5):
            B(-1.57,.215,1.42,.045,.025,"6d5850",.58+t*.27)
    P(-1.57,0,1.11,1.74,edge,.045)
    P(-1.57,0,.99,1.65,"452b28",.07)
    P(-1.57,.1,.79,1.44,warm("b17d55"),.1)
    for x in (-2.95,-.19):
        P(x,.32,1.35,1.96,iron,.045)
        P(x,.41,1.19,1.79,glass("475052"),.08)
        if m.detail:
            P(x,.41,.05,1.79,iron,.11)
            for z in (.98,1.57):
                P(x,z,1.19,.055,iron,.11)
    for x in (-2.34,-.8):
        B(x,.92,.055,1.85,.06,iron,.93)
        for t in range(11 if m.detail else 2):
            B(x,0,.043,.043,.93,iron,.12+1.69*t/(10 if m.detail else 1))
    if m.detail:
        for x in (-1.71,-1.43):
            P(x,.1,.045,1.44,iron,.12)
        for z in (.58,1.06):
            P(-1.57,z,.8,.04,iron,.13)
        for x in (-3.75,.44):
            B(x,1.9,.1,.26,.39,iron,.13)
            m.lathe(x,F-.29,[(.04,1.82),(.13,1.99),(.14,2.25),(.015,2.4)],iron,6)
            m.column(x,F-.29,1.99,.15,.25,warm("efcd8b"),6)
    navy = "182d40"
    m.quad(front.pt(-3.59,2.52,1.01),front.pt(.45,2.52,1.01),
           front.pt(.45,2.91,.04),front.pt(-3.59,2.91,.04),navy)
    B(-1.57,2.3,4.04,.07,.24,navy,1)
    # Bracketed cornice.
    for z,dep,ht,col in ((16.17,.23,.12,slate),(16.29,.15,.6,"524844"),
                         (16.89,.46,.16,iron),(17.05,.66,.16,slate),(17.21,.72,.09,"76685d")):
        B(-.405,z,7.145,dep,ht,col,dep/2-.01)
    if m.detail:
        for t in range(16):
            x = -3.75+t*.446
            B(x,16.35,.135,.29,.55,iron,.17)
            B(x,16.66,.19,.42,.2,"675d53",.22)
            B(x,16.8,.23,.48,.09,iron,.24)
    # Exposed yard elevations and the two lower roofs.
    for y,left,right,levels in ((2.324,-3.985,3.17,(3.2,7.1,11.62,14.2)),
                                 (6.48,-1.73,3.17,(4.55,7.8)),(13.585,-1.73,3.17,(.84,))):
        wall = m.wall((right,y),(left,y))
        for z in levels:
            for u in ((1.26,3.55,6.02) if y<3 else (1.25,3.64)):
                if y<3 and u<5 and z<11: continue
                sash(wall,u,z,1,1.63)
    side = m.wall(h,e)
    for z in (4.6,7.82):
        sash(side,2.1,z,.9,1.63)
    for x,y,z,w,depth in ((-.405,-4.5,17.3,7.15,13.64),(.72,4.4,11.1,4.89,4.15),
                          (.72,10.03,3.8,4.89,7.1)):
        for sign in (-1,1):
            m.box(x+sign*(w/2-.085),y,z,.15,depth,.24,"988778")
        m.box(x,y+depth/2-.09,z,w-.32,.16,.24,"988778")
    for x,y in ((-3.42,-8.35),(2.65,-1.65)):
        m.box(x,y,17.3,.73,1.08,1.05,rear)
        m.box(x,y,18.35,.81,1.16,.14,"928478")
        for v in (-.24,.24):
            m.column(x,y+v,18.49,.13,.25,slate,8)
    m.box(.84,.78,17.3,2.1,2.27,.75,"90877e",top="c0b9ae")
    m.box(.25,7.2,3.8,1.63,1.02,.35,metal("928f89"))
    m.column(.25,7.2,4.15,.37,.09,slate,10)
    if m.detail:
        for x,y in ((-1,-3.05),(-.4,-7.8),(1.75,5.55)):
            z = 11.1 if y>0 else 17.3
            m.column(x,y,z,.12,.51,metal("867e76"),8)
            m.column(x,y,z+.51,.19,.1,slate,8)
