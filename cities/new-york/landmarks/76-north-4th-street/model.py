"""Lewis Steel Building. Local X walks North Fourth from Berry to Wythe."""
from art import brick, metal, room_window, glass

PLACE = dict(name="Lewis Steel Building", at=[-73.96164334,40.71729548],
             angle=140.755, group="building", replace=[[0,0,4,4]],
             view=[-4,-5,8,18.32,44,-124], frame=420)

iron = metal("313334")
red = brick("995948")
white = "eee8dd"
L = 68.44
F = -8.896
B = 8.89


def build(m):
    m.box(0,(B+F)/2,0,2*L,B-F,14.2,red)
    front = m.wall((-L,F),(L,F))
    back = m.wall((L,B),(-L,B))
    berry = m.wall((-L,B),(-L,F))
    wythe = m.wall((L,F),(L,B))

    def sash(w,s,z,d,h,n=4,shop=False):
        assert d > .4 and h > .5 and n >= 1
        tint = room_window("537482" if not shop else "415861", *w.pt(s,z))
        w.panel(s,z,d,h,iron,.035)
        w.panel(s,z+.1,d-.2,h-.2,tint,.065)
        if m.detail:
            for i in range(1,n):
                w.panel(s+d*(i/n-.5),z+.08,.085,h-.16,iron,.105)
            w.panel(s,z+h*.72,d,.085,iron,.115)
            if n>=3:
                w.panel(s,z+h*.26,d*(1-2/n),.075,iron,.12)
            w.box(s,z-.09,d+.15,.19,.09,"78473a",.065)

    # Broad factory lights with paired narrow returns at the stair bay.
    pitch = 2*L/26
    for i in range(26):
        s = (i+.5)*pitch
        narrow = i in (0,12,13,25)
        for z in (7,10.95):
            sash(front,s,z,1.94 if narrow else 4.22,2.45,2 if narrow else 4)
            if m.detail and not narrow:
                front.panel(s,z+2.48,4.53,.22,brick("b37058"))
            sash(back,s,z,3.42,2.32,3)
        if i==13:
            sash(front,s,0,2.92,4.87,4,True)
            front.box(s,3.39,5.42,2.12,.36,metal("b95230"),1)
            front.panel(s,5.36,7.75,.98,"a18b76")
            for t in (-2.49,2.49):
                m.beam(front.pt(s+t,3.75,1.92),front.pt(s+t,5.18),.045,iron)
        elif narrow:
            sash(front,s,1.65,1.9,1.36,2)
            sash(front,s,3.45,1.9,1.57,2)
        elif i<10 or i in (14,18,19,24):
            sash(front,s,.06,4.17,4.8,5,True)
            front.panel(s,3.23,4.14,.65,iron if i%3 else "d2c8b4",.15)
        else:
            sash(front,s,2,4.15,2.89)
        if i<13:
            sash(back,s,1.67,3.55,3,3)
    for i in range(4):
        sash(front,67.7,3.6+2.93*i,.67,1.44,1)
    front.panel(67.36,0,1,2.25,iron)
    for s in (18.43,44.75):
        front.panel(s,5.18,25.85,1.22,"d5c7b5")
    for end in (berry,wythe):
        for z in (7,10.95):
            for s,d in ((2.6,3.3),(7.5,3.5),(10.73,1.8),(15.57,1.96)):
                sash(end,s,z,d,2.45,3 if d>3 else 2)
        for s in (2.65,8.85):
            sash(end,s,.05,4.55,4.93,5,True)
            end.panel(s,3.1,4.55,.72,iron,.15)
        for z in (1.52,3.46):
            sash(end,15.57,z,1.96,1.42,2)
    berry.panel(6.3,9.66,11.1,1.03,"d8cbbb")

    # Brick fourth storey and split communal deck with central skylight run.
    m.box(L/2,(B+F)/2,14.2,L,B-F,3.7,brick("a2604d"),top="78815b")
    for i in range(13):
        sash(front,L+(i+.5)*pitch,14.52,4.12,2.28)
        sash(back,(i+.5)*pitch,14.52,3.56,2.28)
    for s in (3,8.9,14.8):
        sash(wythe,s,14.52,4,2.28)
    m.box(35,0,17.9,63,2,.09,"b8aa98")
    for x in range(9,61,6):
        m.box(x,0,17.99,3.75,1.58,.33,metal("a8b4b3"))
        m.box(x,0,18.32,3.47,1.3,.08,glass("74919a"))
    for x,y in ((1.75,-5.7),(4.8,4.6),(55,4.75)):
        m.box(x,y,17.9,3.35,5,3.1,white,top="bdbcb4")
        m.box(x,y-2.51,19.45,1,.1,.68,iron)

    # Berry penthouses and four inclined clerestories.
    m.box(-L/2,2.19,14.2,L,8.65,3.23,white,top="d6d2c9")
    for i in range(13):
        sash(m.wall((0,6.515),(-L,6.515)),(i+.5)*pitch,14.65,3.2,2.18,3)
    m.box(-L+9,(F-2.135)/2,14.2,18,-2.135-F,3.7,white,top="7d8866")
    for s in (2.8,7.55,11.15,14.57):
        sash(front,s,14.5,2.44,2.29,2)
    for s in (10.8,15.5):
        sash(berry,s,14.49,2.36,2.22,2)
    for i in range(4):
        x = -L+18+i*12.61
        m.box(x+2.25,(F-2.135)/2,14.2,4.5,-2.135-F,6.8,white,top="ccc9bf")
        for z in (14.46,17.79):
            for t in (1.17,3.33):
                sash(front,L+x+t,z,1.64,2.28,2)
        side = m.wall((x+4.5,F),(x+4.5,-2.135))
        sash(side,3.82,18.25,1.42,1.53,2)
        a,b = x+4.5,x+12.61
        m.box((a+b)/2,-4.43,14.2,b-a,4.59,2.34,"aba799")
        m.quad((a,F,14.2),(b,F,14.2),(b,-6.725,16.54),(a,-6.725,16.54),glass("77959b"))
        m.box((a+b)/2,-6.74,16.5,b-a,.31,.17,metal("50806f"))
        for j in range(1,8 if m.detail else 4):
            u = a+(b-a)*j/(8 if m.detail else 4)
            m.beam((u,F,14.2),(u,-6.725,16.54),.053,iron,4)
        m.box(x+7,7.6,14.2,3.4,1.72,1.33,metal("978f83"),top="bcbab2")

    def rail(x,y,z,length):
        m.box(x,y,z+.92,length,.08,.08,iron)
        count = int(length/(1.5 if m.detail else 3))+1
        for i in range(count+1):
            m.box(x+(i/count-.5)*(length-.1),y,z,.07,.07,.92,iron)
    for y in (-8.68,8.67):
        rail(L/2,y,17.9,L)
    rail(-L+9,-8.68,17.9,18)
    rail(-L/2,6.34,17.43,L)
    for x in (16,29,42,60):
        m.box(x,-4.8,17.9,3.9,2.6,.23,"ac815e")
        for t in (-1,1):
            for u in (-1,1):
                m.box(x+t*1.82,-4.8+u*1.14,18.13,.13,.13,2.04,"855d43")
        m.box(x,-4.8,20.17,4,2.7,.14,"dcc49b")

    # Terrace dividers, end guards and long planters.
    for x in (-68.23,68.23):
        lo,hi = (-8.68,-2.35) if x<0 else (-8.68,8.67)
        m.box(x,(lo+hi)/2,18.82,.08,hi-lo-.08,.08,iron)
        for j in range(10):
            m.box(x,lo+.15+(hi-lo-.3)*j/9,17.9,.07,.07,.92,iron)
    for x in (10,20,30,40,50,60):
        m.box(x,5.35,17.9,.12,6.35,1.14,"836d56")
        m.box(x-2,7.79,17.9,3.56,.71,.53,"a58d76")
        m.box(x-2,7.79,18.43,3.42,.62,.43,"586c3e")
    for x in (-44,-32,-20,-8):
        m.box(x,2.14,17.43,3.46,1.83,.22,"9a9a93")
        m.box(x,2.14,17.65,3.19,1.6,.12,glass("81989f"))
    if m.detail:
        for x in (16,29,42,60):
            for j in range(6):
                m.box(x-1.75+j*.7,-4.8,20.31,.1,2.8,.09,"9b7952")
        for i in range(4):
            x = -L+25+i*12.61
            for j in (-.81,.81):
                m.column(x+j,7.6,15.53,.59,.11,iron,10)
