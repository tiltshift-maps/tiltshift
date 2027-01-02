"""Through-block loft with a four-part glazed front on East 23rd."""
from art import ashlar, brick, glass, metal, room_window

N, S = 27.857, -32.316
W, L = -16.289, -8.701
PLACE = dict(name="120 East 23rd Street", at=[-73.98573175, 40.73948158],
             group="building", angle=-28.9, view=[-1, 23, 27, 19.39, 46, 158], frame=320,
             replace=[[0, 0, 3, 3]], buildingCut=[
                 [(W,-2.573),(-15.69,-2.573),(-15.69,27.14),(W,27.14)],
                 [(L,S),(-8.09,S),(-8.09,-3.28),(L,-3.28)]])
stone = ashlar("cdbda7")
ivory = "f2e4cc"
taupe = brick("a09284")
side = brick("956f5c")
iron = metal("353f49")
lead = metal("70787b")
deck = "afa69b"


def build(m):
    # The east edge eases into the adjacent built mesh by about 2 cm.
    ring = [(L,S),(13.829,S),(13.84,-10.12),(10.755,-10.12),
            (10.755,5.832),(13.855,5.832),(13.871,N),(W,N),(W,.78),(L,.78)]
    m.prism(ring,0,49.5,side,deck)
    m.box((W+L)/2,-.8965,0,L-W,3.353,24.1,side,top=deck,bottom=False)
    front = m.wall(ring[6],ring[7])
    rear = m.wall(*ring[:2])
    floors = [(5.55,3.65),(10.15,3.54)] + [(15.2+3.67*i,2.62) for i in range(7)]
    floors += [(41.4,2.61),(45,2.99)]

    def sash(w,x,z,width,h,count,arched=False):
        step = width/count
        if not arched:
            w.panel(x,z,width,h,iron,.091)
        for j in range(count):
            u = x+(j-(count-1)/2)*step
            paint = room_window("516878" if j%2 else "496172",*w.pt(u,z))
            if arched:
                # Shallow segmental heads in the attic.
                for d,b,c,rise,material in [(.094,step-.04,0,.43,iron),
                                             (.118,step-.23,.11,.32,paint)]:
                    w.panel(u,z+c,b,h-.44-c,material,d)
                    def pt(k):
                        return w.pt(u+b*k/2,z+h-.44+rise*(1-k*k),d)
                    for a,beta in [(-1,-.5),(-.5,0),(0,.5),(.5,1)]:
                        m.tri(w.pt(u,z+h-.44,d),pt(beta),pt(a),material)
            else:
                w.panel(u,z+.105,step-.15,h-.21,paint,.115)
            if m.detail:
                w.panel(u,z+.1,.061,h-(.31 if arched else .2),iron,.139)
        if m.detail:
            w.panel(x,z+h*.54,width,.09,iron,.154)
            w.box(x,z-.095,width+.08,.22,.105,stone,.118)

    def band(z,h,depth,color):
        front.box(15.08,z,30.14,depth,h,color,depth/2-.01)

    front.panel(15.08,0,30.16,14.7,stone)
    front.panel(15.08,14.7,30.16,26.3,taupe)
    front.panel(15.08,41,30.16,8.5,ivory)
    for z,h,d,c in [(4.98,.32,.34,stone),(14,.32,.32,"b09d85"),
                    (14.32,.48,.55,ivory),(40.63,.25,.38,stone),
                    (40.88,.35,.62,ivory),(48.45,.28,.33,stone),(49,.5,.47,ivory)]:
        band(z,h,d,c)
    for j in range(5):
        x = .78+7.15*j
        front.box(x,0,1.22,.24,14,stone,.14)
        front.box(x,0,1.27,.31,1.12,"847b73",.18)
        for z in (12.64,39.25,47.8):
            front.box(x,z,1.02,.43,1.36,ivory,.25)
            if m.detail:
                front.panel(x,z+.22,.68,.91,stone,.48)
                for dx in (-.32,0,.32):
                    front.box(x+dx,z-.19,.19,.37,.42,stone,.31)
        front.box(x,41.24,.78,.26,6.56,ivory,.17)
        front.box(x,49.5,.93,.54,.44,stone,.02)
    for i in range(4):
        x = 4.355+7.15*i
        for k,(z,h) in enumerate(floors):
            sash(front,x,z,5.76,h,3 if k>=9 or k==0 else 4,k==10)
            if 2<=k<=7:
                front.box(x,z+h+.08,5.82,.23,.73,stone,.105)
                front.panel(x,z+h+.2,5.61,.46,ivory,.24)
                if m.detail:
                    for dx in (-1.45,0,1.45):
                        front.box(x+dx,z+h+.22,.24,.14,.41,stone,.263)
            if k==10 and m.detail:
                for dx in (-1.92,0,1.92):
                    front.box(x+dx,47.93,.32,.26,.41,stone,.18)
            if k>=9:
                for dx in (-.96,.96):
                    front.box(x+dx,z-.03,.19,.23,h+.19,ivory,.116)
        if i==3:
            front.box(x,3.65,5.8,.37,1.31,stone,.21)
            front.panel(x,3.82,5.37,.94,ivory,.42)
            front.box(x,3.7,.88,.34,1.25,stone,.39)
            for dx in (-2.61,2.61):
                front.box(x+dx,0,.51,.51,3.65,ivory,.24)
            sash(front,x,0,4.61,3.62,3)
        else:
            sash(front,x,.18,5.75,4.64,4)
            if i==1:
                front.box(x,3.03,6.16,1.52,.23,lead,.79)
                front.panel(x,.26,2.56,2.71,iron,.17)
                for dx in (-.61,.61):
                    front.panel(x+dx,.37,1.09,2.44,glass("304753"),.21)

    # 22nd Street school frontage and exposed returns.
    rear.panel(11.265,0,22.53,14.8,stone)
    for x in (3.965,11.265,18.565):
        sash(rear,x,.16,5.89,4.58,3)
        for z,h in floors:
            sash(rear,x,z,5.89,h,3)
    for z in (5,14.3,40.9,48.87):
        rear.box(11.265,z,22.5,.32,.36,stone,.17)
    rear.box(3.965,3.33,5.98,1.35,.26,iron,.67)
    for a,b,row,start in [(7,8,[7,10,19,22],4),(9,0,[6,9,17,20,25,28],4),
                          (3,4,[2,5,8,11,14],0),(8,9,[2,5],5)]:
        wall = m.wall(ring[a],ring[b])
        for z,h in floors[start:]:
            for u in row:
                wall.panel(u,z,1.38,2.25,iron,.042)
                wall.panel(u,z+.1,1.21,2.03,room_window("465966",*wall.pt(u,z)),.078)
                if m.detail:
                    wall.panel(u,z+1.17,1.28,.1,iron,.104)
                    wall.box(u,z-.1,1.55,.24,.13,stone,.08)
    for i in (0,2,3,4,7,8,9):
        wall = m.wall(ring[i],ring[(i+1)%10])
        wall.box(wall.length/2,49.5,wall.length,.23,.32,"897d70",-.115)
    roof(m)


def roof(m):
    for x,y,w,d,h in [(2.29,-4.78,7.63,11.5,4.2),(-14.95,16.99,2.63,11.26,2.6),
                      (12.24,-22.1,3.13,12.7,3.5)]:
        m.box(x,y,49.5,w,d,h,"877c70",top="c4bcb2",bottom=False)
    for x,y,col in [(2.22,-2.08,"a27650"),(.51,-7.42,"976b4b"),(4.1,-6.06,"999a94")]:
        n = 16 if m.detail else 10
        m.column(x,y,53.7,1.62,.54,iron,n,upper=1.79,cap=False)
        m.column(x,y,54.24,1.79,3.81,col,n,cap=False)
        m.column(x,y,58.05,1.79,.82,"c4aa88" if x<4 else "babab4",n,upper=.08)
        if m.detail:
            for z in (54.35,55.18,56.28,57.8):
                m.lathe(x,y,[(1.785,z),(1.83,z+.02),(1.83,z+.07),(1.785,z+.09)],iron,n)
    for x in (-9,-1,6):
        m.box(x,12,49.5,4.32,6,.71,lead,bottom=False)
        m.box(x,12,50.21,3.92,5.6,.56,glass("80969e"),bottom=False)
        if m.detail:
            for j in range(5):
                m.box(x,9.6+j*1.2,50.77,4,.09,.06,iron)
    for x,y in [(-4,-16),(2,-18),(6,-25),(-2,-26),(-13.7,4),(11.1,14)]:
        m.box(x,y,49.5,3.2,4.2,1.7,lead,top="c0bdb1",bottom=False)
        if m.detail:
            for dy in (-.98,.98):
                m.column(x,y+dy,51.2,.82,.17,iron,10)
                m.column(x,y+dy,51.37,.28,.08,lead,8)
    if m.detail:
        for x in (-11.7,-5.3,2.5,9):
            m.box(x,16.5,49.5,.18,14,1.53,iron)
            m.beam((x,10,51),(x,23,53.1),.095,iron,4)
            m.beam((x,23,49.5),(x,23,53.1),.105,iron,4)
        m.beam((-11.7,23,53.1),(9,23,53.1),.105,iron,4)
