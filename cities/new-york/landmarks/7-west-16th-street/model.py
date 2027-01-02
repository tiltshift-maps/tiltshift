from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="7 West 16th Street Building", group="building",
             at=[-73.99345993, 40.7378837], angle=-29.1,
             replace=[[0, 0, 2, 2]], view=[0, -5.6, 7, 20.35, 22, 23], frame=320)

W, F, R = 5.175, -9.123, 9.123
BOW = [(-W,F), (-4.55,-9.48), (-3.04,-9.94), (-2.15,-10.01),
       (-1.26,-9.94), (.25,-9.48), (.875,F)]
RED = brick("9e5946")
STONE = ashlar("b5ada3")
CAP = "d5c7af"
IRON = metal("343038")
ROOF = "58545a"


def sash(m, wall, x, z, width, height, filled=False, triple=False):
    span = width + (1.26 if filled else .21)
    assert width > .25 and height > .35 and span < wall.length
    pane = room_window("486070", *wall.pt(x,z))
    wall.panel(x,z,width,height,IRON,.038)
    wall.panel(x,z+.09,width-.16,height-.18,pane,.063)
    if m.detail:
        if triple:
            for sign in (-1,1):
                wall.box(x+sign*width/6,z,.055,.11,height,"d1c4b6",.054)
        else:
            wall.box(x,z+height*.49,width,.105,.063,IRON,.055)
        for sign in (-1,1):
            wall.box(x+sign*(width/2-.04),z,.08,.12,height,IRON,.045)
            if filled:
                s = x+sign*(width/2+.3)
                wall.panel(s,z,.55,height,"683d32",.032)
                wall.panel(s,z+.1,.43,height-.2,brick("935344"),.059)
    wall.box(x,z-.12,span,.27,.12,STONE,.088)
    wall.box(x,z+height,span,.17,.28 if not triple else .11,CAP,.041)


def entrance(m):
    # Door plane behind the cheeks of the portal
    x = 2.96
    face = m.wall((0,F+.36),(W,F+.36))
    face.panel(x,1.84,2.22,3.08,"362929",.03)
    for s,w in [(2.53,1.1),(3.69,.56)]:
        face.panel(s,2.12,w,2.17,glass("84786a"),.056)
        if m.detail:
            for j in range(1,5):
                face.box(s,2.12+j*.434,w,.116,.048,IRON,.062)
            face.box(s,2.12,.043,.13,2.17,IRON,.062)
    face.panel(x,4.54,2.03,.28,glass("a58760"),.057)
    m.box(3.24,F+.25,1.84,.17,.22,2.64,"473434")
    for sign in (-1,1):
        s = x+sign*1.29
        m.box(s,F+.09,1.81,.39,.63,3.32,"ccc6bc")
        m.box(s,F-.23,1.82,.23,.14,3.28,STONE)
        m.box(s,F-.04,4.94,.56,.6,.22,CAP)
    for z,w,d,h,c in [(4.93,2.44,.55,.23,STONE),(5.16,3.08,.62,.32,"c7c1b6"),
                       (5.48,3.46,.89,.13,CAP),(5.61,3.18,.64,.12,STONE)]:
        m.box(x,F-.08,z,w,d,h,c)
    m.box(x,F-.24,0,3.31,1.39,1.84,STONE)
    for i in range(10):
        y = F-1.09-i*.31
        h = 1.68-i*.16
        m.box(x,y,0,3.31,.31,h,ashlar("b39a80"))
        if m.detail:
            m.box(x,y-.153,h-.054,3.34,.084,.054,CAP)
    for s in (1.38,4.54):
        for y,z,Y,Z in [(F-.21,2.75,F-.94,2.75),(F-.94,2.75,F-4.04,1.15)]:
            m.beam((s,y,z),(s,Y,Z),.054,IRON,6)
        for i in range(11):
            y = F-.94-i*.31
            m.column(s,y,1.69-i*.16,.065 if i in (0,10) else .033,1.08,IRON,6)
        m.column(s,F-.23,1.82,.046,.94,IRON,6)
        m.column(s,F-4.04,1.14,.092,.13,IRON,8)
    # Low areaway fence with raised end posts
    for a,b in [((-5.1,F-4),(.91,F-4)),((.91,F-4),(.91,F-1.05)),
                ((-5.1,F-4),(-5.1,F-.14))]:
        wall = m.wall(a,b)
        n = int(wall.length/(.16 if m.detail else .55))
        for i in range(n+1):
            m.column(*wall.xy(i*wall.length/n),0,.032,1.12,IRON,4)
        for z in (.16,1.03):
            wall.box(wall.length/2,z,wall.length,.08,.06,IRON)


def build(m):
    front = BOW+[(W,F)]
    ring = front+[(W,R),(-W,R)]
    m.prism(ring,0,1.84,ashlar("99958f"),cap=False)
    m.prism(BOW+[(1.86,F),(1.86,F+.36),(4.06,F+.36),(4.06,F),
                 (W,F),(W,R),(-W,R)],1.84,5.08,RED,cap=False)
    m.prism(ring,5.08,12.1,RED,cap=ROOF)
    m.prism(front+[(W,6.5),(-W,6.5)],12.1,13.84,RED,cap=ROOF)
    walls = list(m.walls(front+[(W,6.5),(-W,6.5)]))
    for i in (1,4,6):
        wall = walls[i]
        x = wall.length/2 if i!=6 else 2.085
        if i!=6:
            sash(m,wall,x,.29,1.16,1.05)
            sash(m,wall,x,2.34,1.24,2.91)
            if m.detail:
                for sign in (-1,1):
                    wall.box(x+sign*.49,1.91,.1,.24,.33,IRON,.08)
        for z,h in [(6.21,2.47),(9.91,2.08)]:
            sash(m,wall,x,z,1.27,h,filled=i==6)
    entrance(m)
    # Follow the swell with nested projecting cornice courses.
    for z,h,d,c in [(12.89,.49,.1,"67544a"),(13.38,.19,.37,IRON),
                    (13.57,.09,.43,"a09080"),(13.66,.22,.48,metal("504c50"))]:
        edge = [(x,y-d) for x,y in front]
        m.prism(edge+[(W,F+.08),(-W,F+.08)],z,z+h,c,bottom=True)
    for wall in walls[:7]:
        n = max(1,round(wall.length/.62))
        for j in range(n):
            x = (j+.5)*wall.length/n
            wall.box(x,13.14,.18,.33,.24,"483d3a",.153)
            if m.detail:
                wall.box(x,13.29,.22,.39,.056,STONE,.165)
    rear = m.wall((W,R),(-W,R))
    for x in (1.72,5.16,8.6):
        for z,h in ((.4,1),(2.57,2.37),(6.52,2.01),(9.79,1.73)):
            sash(m,rear,x,z,1.32,h)
    # Recessed cement attic, lower rear roof and raised service head
    m.box(0,-.78,13.84,2*W,14.56,2.89,"bb8071",top=ROOF,bottom=False)
    attic = m.wall((-W,-8.06),(W,-8.06))
    for x in (2.8,7.56):
        sash(m,attic,x,14.31,2.64,1.54,triple=True)
        sash(m,m.wall((W,6.5),(-W,6.5)),x,14.23,1.8,1.51)
    m.box(0,-7.99,16.59,2*W,.29,.14,"775953")
    for sign in (-1,1):
        m.box(sign*5.07,-.7,16.73,.21,14.4,.2,"816359")
        m.box(sign*5.07,7.81,12.1,.21,2.62,.26,"79584d")
    m.box(0,9.02,12.1,9.93,.2,.26,"79584d")
    m.box(1.78,-3.29,16.73,1.86,3.95,1.58,"665f60")
    m.box(1.78,-3.29,18.31,2.08,4.16,.19,"464349")
    for x,y in [(-2.4,-4),(-1.32,.28),(-2.52,3.6)]:
        m.box(x,y,16.73,1.06,1.28,.34,IRON)
        m.box(x,y,17.07,.92,1.15,.14,glass("80969e"))
    for x,y in [(-3.87,-1.7),(-.52,-4.46),(3.94,4.91),(-3.9,5.3)]:
        m.column(x,y,16.73,.18,.68,metal("898584"),8)
        if m.detail:
            m.column(x,y,17.41,.23,.09,IRON,8)
