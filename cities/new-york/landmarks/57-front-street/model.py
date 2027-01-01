"""River Front, drawn along the Front Street building line."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="River Front", group="building", at=[-73.9912657, 40.70275353],
             angle=-2.56, view=[-3, -3, 13, 19.85, 47, 56], frame=340,
             replace=[[0, 0, 3, 3]], buildingCut=[[
                 (-9.24, 9.56), (-1.48, 9.56), (-1.48, 10.515), (-9.24, 10.515)]])

W, E, F, N, STEP = -17.085, 16.884, -10.385, 10.515, 9.39
clay = brick("ad6651")
cream = "decdb4"
stone = ashlar("cfb18a")
trim = metal("eee2cd")
iron = metal("40454a")
roof = "817c75"


def opening(wall, s, z, width, h, detail, divisions=2, balcony=False):
    pane = room_window("536979", *wall.pt(s, z))
    wall.panel(s, z, width, h, pane, .07)
    if detail:
        wall.panel(s, z-.09, width+.21, h+.2, "54493f", .04)
        for j in range(divisions+1):
            wall.panel(s+width*(j/divisions-.5), z, .072, h, trim, .11)
        for dz in ([h-.52] if balcony else [h*.33, h*.69]):
            wall.panel(s, z+dz, width, .064, trim, .12)
        wall.box(s, z-.13, width+.24, .24, .12, iron, .09)
    if balcony:
        wall.box(s, z-.1, width+.22, .51, .1, iron, .21)
        wall.box(s, z+.88, width+.18, .075, .075, iron, .44)
        if detail:
            for j in range(17):
                wall.panel(s+(width+.12)*(j/16-.5), z, .038, .9, iron, .44)
            wall.panel(s, z+.63, width+.15, .045, iron, .45)
            for sign in (-1,1):
                wall.box(s+sign*(width/2+.06), z+.87, .055, .42, .07, iron, .23)


def street(m):
    front = m.wall((W,F), (STEP,F))
    length = STEP-W
    front.panel(length/2, 0, length, 3.3, stone)
    front.panel(length/2, 3.3, length, 20.5, cream)
    for z, depth, height, color in [(3.25,.24,.13,"ad9478"), (4.25,.3,.16,cream),
                                    (23.27,.36,.17,"ae967c"), (23.62,.56,.18,trim)]:
        front.box(length/2,z,length+.1,depth,height,color,.12)
    for s in (.32,length-.32):
        for j in range(39 if m.detail else 1):
            front.box(s,4.42+.48*j,.77 if j%2 else .53,.2,
                      .37 if m.detail else 18.8,"f2dfc3",.13)
    for i in range(6):
        for s,w,n in [(3.38,3.92,4),(8.08,2,2),(12.72,3.94,4),
                      (18.49,3.66,4),(23.38,3.54,4)]:
            balcony = i>0 and s in (3.38,12.72,23.38)
            opening(front,s,4.68+i*3.1+(.32 if n==2 else 0),w,
                    2.53 if balcony else 2.12,m.detail,n,balcony)
    # Display windows, separate grid doors under a deep silver canopy.
    for s,w in [(3.5,4.4),(8.04,3),(18.55,4.58),(23.47,3.84)]:
        opening(front,s,.36,w,2.51,m.detail,3)
        front.box(s,3.51,w,.18,.49,"73534c",.14)
    front.panel(12.72,.02,3.44,3.02,glass("273943"),.12)
    for j in range(7):
        front.panel(11.04+j*.56,0,.075,3.06,iron,.17)
        front.panel(12.72,j*.49,3.43,.066,iron,.18)
    front.box(12.72,3.7,5.35,2.69,.23,metal("b9b9b3"),1.33)
    if m.detail:
        for s in (10.55,14.89):
            front.box(s,0,.76,.78,.69,"999794",.6)
            m.column(*front.xy(s,.6),.69,.42,1.46,"41583d",8,upper=.19)
        for j in range(7):
            front.panel(length/2,.47*j,length,.028,"957e63",.054)


def build(m):
    # The rear step clears the west court. The east roof belongs to the same BIN.
    ring = [(W,F),(E,F),(E,N),(-12.71,N),(-12.71,9.42),(W,9.42)]
    m.prism(ring,0,14.1,clay,cap=False)
    m.cap([(STEP,F),(E,F),(E,N),(STEP,N)],14.1,"656465")
    m.prism([(W,F),(STEP,F),(STEP,N)]+ring[3:],14.1,23.8,clay,cap=roof)
    street(m)
    wing = m.wall((STEP,F),(E,F))
    wing.panel(3.74,0,7.48,3.6,stone)
    opening(wing,3.74,.3,5.96,2.7,m.detail,5)
    wing.box(3.74,3.12,6.52,.62,.55,iron,.32)
    for i in range(3):
        for s in (1.57,3.74,5.91):
            opening(wing,s,4.14+3.23*i,1.47,2.18,m.detail)
    wing.box(3.74,13.84,7.48,.43,.26,cream)
    west=m.wall((W,9.42),(W,F))
    for s in (1.12,5.02,8.91,12.8,16.7):
        west.box(s,0,.34,.16,23.74,brick("995745"))
    for j,s in enumerate((2.99,6.89,10.78,14.67,18.22)):
        for i in range(6):
            z=4.87+i*3.1
            opening(west,s,z,1.54,2.03,m.detail,1)
            west.panel(s,z+2.09,1.82,.21,"edd9bb",.09)
        if j<4:
            west.panel(s,.24,1.73,2.78,iron)
    rear=m.wall((STEP,N),(-12.71,N))
    east=m.wall((STEP,F),(STEP,N))
    for i in range(6):
        for s in (1.38,4.2,7.02,9.84,20.53):
            opening(rear,s,4.8+3.1*i,1.7,2.03,m.detail)
        if i>=3:
            for s in (2,5.38,8.76,12.14,15.52,18.9):
                opening(east,s,4.8+3.1*i,1.67,2.02,m.detail)
    # Survey roof houses and re-entrant service core.
    for x,y,w,d,h in [(-13.835,5.65,6.5,3.2,26.3),(-14.71,-1.72,4.75,2.9,26.4),
                      (-3.75,-4.2,3.03,8.95,28.1),(1.57,-4.15,5.32,3.47,26.8)]:
        m.box(x,y,23.8,w,d,h-23.8,clay,top="aaa59c",bottom=False)
        if m.detail:
            m.box(x,y,h-.17,w+.16,d+.16,.12,iron)
            m.wall((x-w/2,y-d/2),(x+w/2,y-d/2)).panel(w/2,24.15,w*.63,1.59,glass("45545d"))
    m.prism([(-4.57,1.6),(.32,1.6),(.32,7.22),(-2.32,7.22),
             (-2.32,6.51),(-3.47,6.51),(-4.57,4.7)],23.8,26.7,"89857e",cap="b3b2ab")
    for a,b in zip(ring[2:],ring[3:]+[ring[0]]):
        wall=m.wall(a,b)
        if a==ring[2]:
            wall=m.wall((STEP,N),b)
        wall.box(wall.length/2,23.8,wall.length,.14,.33,"ac806b",-.09)
    m.box(5.26,2.9,23.8,6.7,9,.09,"ab8b70")
    for x,y in [(-8.5,0),(-7.4,5),(1,8.36),(2.96,-.37)]:
        m.box(x,y,23.8,1.74,1.45,1.02,metal("9eaaa8"))
        if m.detail:
            m.column(x,y,24.82,.54,.09,iron,12)
            m.column(x,y,24.91,.18,.05,"9fa3a1",8)
    if m.detail:
        for i in range(12):
            m.box(5.26,-1.22+i*.75,23.89,6.7,.04,.02,"836b57")
        for x in (11.4,14.9):
            m.box(x,4.4,14.1,1.54,2.67,.68,"858889")
