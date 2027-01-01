"""Broadway faces local -Y. The two long walls skew 7 mm over the lot."""
from art import ashlar, brick, glass, metal, room_window, window

F, B = -14.9874, 14.9873
STEP = 9.76
PLACE = dict(name="498–500 Broadway", at=[-73.99926934, 40.72204783],
             angle=-123.08933, group="building", view=[0, -10, 13, 19.78, 47, 107],
             replace=[[0, 0, 3, 4]],
             buildingCut=[[(-6.909, -14.98), (-6.12, -14.98),
                           (-6.12, 14.98), (-6.902, 14.98)]])

cream, white, shade = "e7ddc9", "fff4de", "b6a892"
limestone, ledge, reveal = "c9ac93", "e2c6aa", "977a66"
steel, sash = metal("292932"), "332c2c"


def storefront(m, w):
    # Five display bays with a sixth, separate loft entrance on the right.
    w.box(0, 0, 13.79, .7, .22, steel, .31)
    w.box(0, 4.95, 13.8, .62, .58, cream, .28)
    for z, depth, h, color in [(5.5,.76,.14,white),(5.64,.85,.15,cream),
                                (5.79,.94,.09,white)]:
        w.box(0,z,13.8,depth,h,color,depth/2-.03)
    for i in range(6):
        x = (i-2.5)*2.22
        door = i in (2,5)
        pane = window("655a59") if i==2 else glass("476171" if i!=5 else "34424c")
        w.panel(x,3.64,1.91,1.18,glass("5d7079"),.08)
        w.panel(x,.94,1.94,2.53,pane,.085)
        w.box(x,3.46,2.08,.15,.17,white,.13)
        if door:
            w.box(x,.18,2,.26,.77,cream,.105)
            w.box(x,.22,.105,.2,3.25,cream,.16)
            if m.detail:
                for side in [-1,1]:
                    w.box(x+side*.14,1.15,.045,.105,.58,steel,.31)
                    w.panel(x+side*.5,.36,.66,.44,shade,.25)
        elif m.detail:
            w.panel(x,.34,1.64,.46,shade,.075)
            w.panel(x,.39,1.55,.36,white,.106)
            w.box(x,.84,1.98,.23,.1,cream,.13)
    for i in range(7):
        x=(i-3)*2.22
        m.column(x,F-.32,.22,.203,4.36,cream,12 if m.detail else 6,upper=.176)
        m.column(x,F-.32,4.47,.19,.46,white,8,upper=.31)
        w.box(x,4.88,.49,.55,.09,cream,.32)
        w.box(x,.22,.49,.54,.13,white,.32)
        if m.detail:
            for z in (.36,4.41,4.74):
                m.column(x,F-.32,z,.245,.085,white,12)
            for dx in (-.16,0,.16):
                w.box(x+dx,4.63,.094,.14,.21,cream,.546)


def lofts(m,w):
    w.box(0,5.88,13.79,.1,18.18,ashlar(limestone),.012)
    w.box(0,6.24,13.8,.3,.15,ledge,.17)
    for side in (-1,1):
        for i in range(24 if m.detail else 1):
            w.box(side*6.66,5.9+i*.75,.44 if i%2 else .48,.16,
                  .716 if m.detail else 18,ledge,.14)
    for j,(z,h) in enumerate([(6.42,3.84),(11.18,3.13),(15.5,2.87),(20.19,2.27)]):
        if j==3:
            w.box(0,19.64,13.8,.46,.2,ledge,.19)
            w.box(0,19.47,13.8,.31,.17,reveal,.15)
        for i,x in enumerate((-5.22,-2.91,-.795,.795,2.91,5.22)):
            width=1.19 if i in (2,3) else 1.32
            if j==3:
                width-=.1
            pane=room_window(("445666","526674","394c58")[(i+j)%3],x,F-.18,z)
            w.panel(x,z-.08,width+.18,h+.18,sash,.102)
            w.panel(x,z,width,h,pane,.14)
            w.panel(x,z+h*.49,width,.085,sash,.182)
            if m.detail:
                w.panel(x,z,.04,h,sash,.18)
                for side in (-1,1):
                    w.box(x+side*(width/2+.135),z-.12,.126,.17,h+.28,ledge,.15)
                w.box(x,z+h+.11,width+.43,.23,.13,reveal,.16)
            if i==3:
                continue
            center=0 if i==2 else x
            span=3.17 if i==2 else width+.56
            w.box(center,z-.19,span,.36,.145,ledge,.19)
            w.box(center,z+h+.23,span,.42,.17,ledge,.21)
            if m.detail:
                w.box(center,z+h+.4,span+.085,.51,.085,limestone,.24)
                for side in (-1,1):
                    u=center+side*(span/2-.19)
                    w.box(u,z-.39,.145,.25,.205,limestone,.15)
                    if j<2 or i==2:
                        w.box(u,z+h-.09,.14,.27,.32,limestone,.19)
                        w.box(u,z+h+.08,.19,.32,.14,ledge,.21)
    for z,d,h,col in [(23.04,.39,.18,sash),(23.22,.5,.76,steel),
                      (23.98,.81,.14,sash),(24.12,1,.19,steel),(24.31,1.06,.09,"625649")]:
        w.box(0,z,13.8,d,h,col,d*.5-.03)
    for i in range(17):
        x=(i-8)*.828
        w.box(x,23.42,.17,.4,.56,sash,.56)
        if m.detail:
            w.box(x,23.78,.24,.44,.2,"52463f",.59)


def escape(m,w):
    # Platform spines, open stairs and the suspended lower flight.
    for j,z in enumerate([6.31,11.07,15.39,20.08]):
        w.box(-4.18,z,4.86,1.24,.115,steel,1)
        w.box(-4.18,z+1.04,4.88,.067,.068,steel,1.61)
        for i in range(25 if m.detail else 7):
            w.box(-6.58+4.8*i/(24 if m.detail else 6),z+.11,.038,.046,.94,steel,1.61)
        for x in (-6.58,-1.78):
            w.box(x,z+1.04,.06,1.22,.06,steel,1)
            w.box(x,z+.11,.06,.06,.94,steel,.42)
        if j==3:
            break
        rise=[4.76,4.32,4.69][j]
        for out in (.76,1.43):
            m.beam(w.pt(-2.46,z+.11,out),w.pt(-5.64,z+rise,out),.074,steel,4)
            m.beam(w.pt(-2.46,z+1,out),w.pt(-5.64,z+rise+.89,out),.036,steel,4)
        if m.detail:
            for i in range(1,18):
                t=i/18
                w.box(-2.46-3.18*t,z+.08+rise*t,.205,.68,.05,steel,1.095)
                if i%3==0:
                    w.box(-2.46-3.18*t,z+.08+rise*t,.04,.04,.88,steel,1.43)
    for out in (.77,1.41):
        m.beam(w.pt(-6.36,4.36,out),w.pt(-5.23,6.31,out),.068,steel,4)
    for i in range(8):
        w.box(-6.36+.14*i,4.36+i*.245,.12,.66,.052,steel,1.09)
    for x in (-6.46,-5.94):
        w.box(x,20.13,.065,.07,4.87,steel,1.11)
    if m.detail:
        for i in range(13):
            w.box(-6.2,20.42+.35*i,.54,.06,.04,steel,1.11)


def build(m):
    def section(a,b):
        def edge(y,side):
            return (side*6.90718-.0028+.0002325*(y-F),y)
        return [edge(a,-1),edge(a,1),edge(b,1),edge(b,-1)]

    wall=brick("a07762")
    m.prism(section(F,STEP),0,23.86,wall,"c5bdaa")
    m.prism(section(STEP,B),0,9.6,wall,"877f74")
    front=m.wall((0,F),(1,F))
    front.box(0,0,13.79,.07,5.5,cream)
    storefront(m,front)
    lofts(m,front)
    escape(m,front)
    rear=m.wall((0,STEP),(-1,STEP))
    for z,h in [(11.18,3.13),(15.5,2.87),(20.19,2.27)]:
        for i in range(6):
            x=(i-2.5)*2.15
            rear.panel(x,z-.06,1.32,h+.13,"513e35")
            rear.panel(x,z,1.15,h,room_window("48565b",*rear.pt(x,z)),.075)
            if m.detail:
                rear.panel(x,z+h/2,1.16,.09,sash,.12)
                rear.box(x,z-.18,1.46,.24,.13,shade,.1)
    for x in (-6.78,6.78):
        m.box(x,(STEP+F)/2,23.86,.2,STEP-F,.41,"ac9581")
        m.box(x,(B+STEP)/2,9.6,.2,B-STEP,.28,"786659")
    m.box(0,STEP-.12,23.86,13.34,.23,.42,"ab907c")
    m.box(0,B-.12,9.6,13.34,.23,.28,"786659")
    # Broad front patch, paired rooflights and parallel service runs.
    m.box(2.04,-9.42,23.86,6.8,6.54,.085,"999387")
    m.box(5.39,-11.86,23.86,1.85,3.5,1.14,"94816f",top="c2b8a6")
    for x in (1.46,3.07):
        m.box(x,-3.98,23.86,1.39,2.41,.31,"857a72")
        m.box(x,-3.98,24.17,1.21,2.18,.08,glass("5b737c"))
        if m.detail:
            for y in (-4.54,-3.98,-3.42):
                m.box(x,y,24.25,1.26,.05,.05,shade)
    for i in range(3):
        x=-5.39+i*1.11
        m.box(x,.65,23.86,.78,10,.55,metal("a49f92"),top="d9d7c7")
        m.box(x-.32,6.21,23.86,.8,1.92,.49,metal("b2afa2"),-.35)
    for x,y,z in [(-5,8,23.86),(5.46,6,23.86),(-4,12,9.6),(-1,13,9.6),(4,11.8,9.6)]:
        m.box(x,y,z,1.98,2.65,1.04,"827d74",top="c7c1b1")
        m.column(x,y,z+1.04,.64,.08,steel,10)
        if m.detail:
            m.column(x,y,z+1.12,.19,.02,shade,8)
