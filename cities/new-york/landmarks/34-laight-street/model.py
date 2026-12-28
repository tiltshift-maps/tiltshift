"""Reissmann loft, looking from Laight. Local north runs up the lot."""
from art import brick, glass, metal, room_window

W, E = -4.436, 4.387
S, N = -26.781, 26.798
PLAN = [(W,S),(E,S),(E,-3.696),(3.329,-3.696),(3.329,4.114),
        (E,4.114),(E,N),(W,N),(W,4.115),(-2.928,4.115),
        (-2.928,-3.695),(W,-3.695)]
PLACE = dict(name="34 Laight Street / 13 Vestry Street",
             at=[-74.00734131,40.7222292], angle=-7.3149, group="building",
             frame=320, view=[0,-25.9,11.4,20.54,49,29], replace=[[0,0,2,2]],
             buildingCut=[[(W,a),(-4.16,a),(-4.16,b),(W,b)]
                          for a,b in [(S,-10.601),(4.115,25.924)]])

gold = brick("ce8850")
ochre = brick("b77546")
edge = "e3a869"
iron = metal("473937")
wood = "bca992"


def frontage(m, north):
    # Work west to east on both fronts, reversing the viewing direction.
    wall = m.wall((E,N),(W,N)) if north else m.wall((W,S),(E,S))

    def s(x):
        return E-x if north else x-W

    def block(x,z,w,h,c,d=.12):
        wall.box(s(x),z,w,d,h,c,d/2)

    def panel(x,z,w,h,c,out=.055):
        wall.panel(s(x),z,w,h,c,out)

    panel(-.025,0,8.82,19.49,gold,.018)
    bays = [(-1.31,4.94,3),(2.77,1.86,1)]
    for row,z in enumerate((5.18,8.58,11.98,15.38)):
        for x,w,count in bays:
            panel(x,z,w,2.23,iron)
            step=(w-.1)/count
            for i in range(count):
                mid=x+(i-(count-1)/2)*step
                tint=room_window(("59707a","46596a","617482")[(i+row)%3],
                                 *wall.pt(s(mid),z+(0 if north else 1)))
                panel(mid,z+.105,step-.155,2.02,tint,.082)
                if m.detail:
                    for dx in ((-.25,0,.25) if count==1 else (-.16,.16)):
                        panel(mid+dx*step,z+.08,.042,2.07,iron,.111)
                    for dz in (.68,1.2,1.78):
                        panel(mid,z+dz,step-.1,.052 if dz!=1.2 else .09,iron,.113)
                    if i:
                        block(mid-step/2,z,.115,2.23,iron,.15)
            block(x,z-.1,w+.16,.11,"a97150",.21)
            if m.detail:
                block(x,z+2.23,w+.12,.125,ochre,.105)
                if row in (1,2):
                    for i in range(count):
                        mid=x+(i-(count-1)/2)*step
                        panel(mid,z-.93,step-.16,.61,ochre)
                        panel(mid,z-.86,step-.31,.47,gold,.09)
                        block(mid,z-.34,step-.11,.075,edge,.12)

    # Two corbel tables and a taller stepped crown.
    for z in (4.52,14.93,19.24):
        block(-.025,z,8.82,.16,ochre,.22)
        block(-.025,z+.16,8.82,.09,edge,.30)
        if m.detail:
            for i in range(29):
                block(-4.225+i*.30,z-.14,.145,.145,gold,.17)
    for i in range(14):
        x=-4.055+i*.62
        block(x,18.41,.21,.62,ochre,.15)
        block(x,18.65,.41,.42,gold,.2)
        if m.detail:
            block(x,18.88,.62,.25,edge,.23)
            block(x,18.28,.14,.14,edge,.19)
    block(-.025,19.08,8.82,.16,gold,.24)
    block(2.76,19.49,3.12 if north else 3.23,2.65,gold,.07)

    # Raised loading doors and separate at-grade entry.
    for x,w,count in bays:
        base=1.02 if count==3 else .17
        panel(x,base,w,4.04-base,"453735")
        step=(w-.12)/count
        for i in range(count):
            mid=x+(i-(count-1)/2)*step
            panel(mid,base,step-.05,3.9-base,wood,.087)
            panes=2 if count==1 else 1
            for j in range(panes):
                cx=mid+(j-(panes-1)/2)*step/panes
                panel(cx,base+.78,step/panes-.19,2.74-base,glass("46545a"),.12)
                if m.detail and count==3:
                    for k in (-1,0,1):
                        panel(cx+k*.35,1.79,.045,.95,wood,.143)
                    panel(cx,2.28,1.46,.05,wood,.15)
                    panel(cx,base+.04,1.4,.67,"827064",.12)
                    for sign in (-1,1):
                        m.beam(wall.pt(s(cx-.67),1.08+(.31*sign+.31),.165),
                               wall.pt(s(cx+.67),1.08+(.31-.31*sign),.165),.061,wood,4)
            panel(mid,3.08,step-.17,.76,glass("39444b"),.12)
            if m.detail:
                for k in (-1,0,1):
                    panel(mid+k*.38,3.08,.04,.76,wood,.15)
        block(x,3.99,w+.16,.11,iron,.18)
    block(-1.79,0,4.12,1.01,"b4a597",1.12)
    for i in range(4):
        block(.685,0,.8,.245*(i+1),"cdbfb1",1.12-i*.26)
    block(2.77,0,1.98,.17,"a59585",.34)
    if north:
        wall.box(s(-1.74),1.01,3.98,.45,.28,"ece1d0",.85)
        for i in range(7):
            h=.54+.15*((i*5)%3)
            m.column(*wall.xy(s(-3.4+.54*i),.84),1.29,.26,h,"556638",7,upper=.12)


def build(m):
    m.prism(PLAN,0,19.5,brick("9d6249"),cap="746963")
    for wall in m.walls(PLAN):
        wall.box(wall.length/2,19.5,wall.length,.16,.32,ochre,-.08)
    for north,y,d,w,h in [(True,N,8.3,3.16,22.2),(False,S,9,3.28,22.4)]:
        x=E-w/2
        cy=y+(-1 if north else 1)*d/2
        m.box(x,cy,19.5,w,d,h-19.5,gold,top="746d69")
        m.box(x,cy,h,w,d,.19,metal("928882"))
        frontage(m,north)
        if m.detail and north:
            for dy in (-2.4,1.8):
                m.column(x+.4,cy+dy,h+.19,.21,.20,"beb8ad",8)
    m.box(2.23,-12.32,19.5,4.27,3.04,2.7,ochre,top="84756b")
    # North terrace and planted roof, with two raised lights.
    m.box(-1.54,22.53,19.5,5.29,7.98,.11,"a6927d")
    m.box(-.04,12.24,19.5,8.19,11.32,.12,"596949")
    for x,y in [(-1.21,10.48),(1.43,14.7),(-2.02,20.35),(-1.84,-21.5)]:
        m.box(x,y,19.5,1.83,1.53,.43,"524947")
        m.box(x,y,19.93,1.67,1.38,.095,glass("8799a0"))
        if m.detail:
            for dx in (-.42,0,.42):
                m.box(x+dx,y,20.025,.05,1.38,.05,"544d48")
    for x,y,w,d in [(0,.15,4.1,4.8),(-2.55,25.43,2.6,1.1),(-1.8,-15,2,1.2)]:
        m.box(x,y,19.5,w,d,.86,metal("b2ada1"))
        for sign in (-1,1):
            m.column(x+sign*w*.24,y,20.36,min(w*.19,d*.37),.12,"484b4c",10)
    if m.detail:
        for j in range(16):
            m.box(-1.54,18.87+j*.48,19.61,5.24,.036,.035,"685849")
        for sign in (-1,1):
            for i in range(3):
                m.column(.1+sign*2.51,-1.93+i*2,19.5,.24,1.12,"cbc1b2",8)
        for i in range(2):
            m.box(-1.81,-8.5-i*3.08,19.5,2.8,2.9,.11,"8a7564")
