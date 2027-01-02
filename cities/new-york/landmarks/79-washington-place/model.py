"""Former Hotel Colborne. Local south faces Washington Place."""
from math import cos, sin, tau
from art import brick, metal, room_window, glass

PLACE = dict(name="79 Washington Place", at=[-73.99979525, 40.73218034],
             group="building", angle=-32.8481, replace=[[0, 0, 2, 2]],
             view=[0, -6, 15, 19.76, 43, 24], frame=365)

PLAN = [(-6.412,-10.399),(6.711,-10.399),(6.710,-3.739),(4.240,-3.739),
        (4.238,12.514),(-4.425,12.514),(-4.424,-3.739),(-6.413,-3.739)]
STONE, SASH, IRON = 'dacbb4', 'eee7d6', metal('2d3033')
DECK = '817c74'


def gallery(m, f, x, z, span):
    f.box(x,z-.13,span,.63,.13,IRON,.30)
    n = round(span/.14) if m.detail else 6
    for i in range(n+1):
        u = x + (span-.08)*(i/n-.5)
        m.wire(f.pt(u,z,.57),f.pt(u,z+.85,.57),.025,IRON)
    for h in (.12,.85):
        for sign in (-1,1):
            u = x + sign*(span/2-.04)
            m.wire(f.pt(u,z+h),f.pt(u,z+h,.57),.035,IRON)
        m.wire(f.pt(x-span/2+.04,z+h,.57),f.pt(x+span/2-.04,z+h,.57),.035,IRON)
    if m.detail:
        for sign in (-1,1):
            u = x + sign*(span/2-.22)
            m.wire(f.pt(u,z-.58),f.pt(u,z-.12,.53),.045,IRON)


def opening(m, w, x, z, h, pair=False, front=False):
    width = 2.13 if pair else 1.04
    assert width > .2 and h > .25
    tint = room_window('43535b' if front else '394750', *w.pt(x,z+h/2))
    w.panel(x,z,width,h,SASH if front else '68574b',.032)
    for offset in ((-.54,.54) if pair else (0,)):
        u = x + offset
        w.panel(u,z+.07,.90,h-.14,tint,.065)
        if front or m.detail:
            w.panel(u,z+h*.51,.92,.065,SASH if front else 'a59782',.095)
        if m.detail and front:
            for dx in (-.15,.15):
                w.panel(u+dx,z+.07,.024,h-.14,SASH,.092)
            for t in (.27,.77):
                w.panel(u,z+h*t,.90,.026,SASH,.092)
    if m.detail:
        w.box(x,z-.105,width+.15,.23,.105,STONE if front else 'ab9378',.065)
        w.box(x,z+h,width+.12,.12,.19,brick('804737'),.025)
        if front:
            for side in (-1,1):
                w.box(x+side*(width/2+.034),z,.068,.17,h,'764536',.04)


def street(m,f):
    for i,z in enumerate((2.10,5.55,8.67,12,15.33,18.66,21.99,25.56)):
        for x in (2.36,5.57,7.55,10.76):
            pair = x < 4 or x > 9
            if not i and not pair:
                continue
            opening(m,f,x,z,1.76 if i==7 else 2.03,pair,True)
            if i in (1,6) and pair:
                gallery(m,f,x,z,2.48)
            if not i:
                f.box(x,1.76,2.12,.42,.26,'b19a76',.20)
                f.box(x,2.02,2.18,.46,.08,STONE,.20)
                f.box(x,2.10,2,.32,.12,'495d38',.22)
                if m.detail:
                    for j in range(7):
                        m.ellipsoid(*f.pt(x-.86+j*.28,2.24,.25),.13,.12,.10,'99567e',6,4)
                f.panel(x,.26,1.46,.33,'292827')
    gallery(m,f,6.56,18.66,3.57)
    # Basement soldier course, service grille and limestone doorcase
    f.box(6.56,0,13.10,.16,.22,'958773')
    f.panel(7.31,.64,11.54,.29,brick('784331'),.05)
    f.panel(.88,.01,1.05,1.73,IRON,.10)
    if m.detail:
        for i in range(10):
            f.panel(.43+i*.1,.08,.025,1.58,'525152',.13)
    f.box(6.56,.03,2.18,.30,3.39,IRON,.085)
    for sign in (-1,1):
        x=6.56+sign*1.04
        f.box(x,.03,.41,.48,3.36,SASH,.21)
        f.box(x,3.39,.49,.55,.17,STONE,.23)
        f.panel(6.56+sign*.40,.72,.68,1.84,glass('344449'),.265)
        if m.detail:
            f.box(6.56+sign*.10,1,.045,.10,.57,metal('c89950'),.28)
    f.box(6.56,3.56,2.75,.66,.27,SASH,.28)
    f.panel(6.56,2.76,1.58,.47,glass('495863'),.26)
    for z,h,d,c in [(7.91,.15,.32,'b29a83'),(8.06,.31,.52,STONE),
                    (24.97,.19,.39,STONE),(27.64,.18,.32,STONE),
                    (27.82,.48,.29,'baa893'),(28.30,.23,.78,SASH),
                    (28.53,.31,.92,STONE)]:
        f.box(6.56,z,13.11,d,h,c,d*.43)
    for i in range(19):
        f.box(.35+i*.69,27.85,.24,.48,.45,SASH,.26)


def tank(m):
    x,y = 4.62,-6.35
    corners=[(x+i*1.1,y+j*1.1) for i,j in ((1,1),(-1,1),(-1,-1),(1,-1))]
    for i,(a,b) in enumerate(corners):
        m.box(a,b,28,.20,.20,4.70,IRON)
        nxt=corners[(i+1)%4]
        for low,high in ((28.1,32.6),(32.6,28.1)):
            m.wire((a,b,low),(*nxt,high),.054,IRON)
    m.box(x,y,32.7,3.26,3.26,.26,IRON)
    n=24 if m.detail else 12
    m.column(x,y,32.96,1.58,3.44,'887466',n,cap=False)
    if m.detail:
        for i in range(n):
            a,b=x+1.58*cos(tau*i/n),y+1.58*sin(tau*i/n)
            m.wire((a,b,32.96),(a,b,36.4),.019,'594f48')
    for z in ([32.88,33.38,33.98,34.66,35.45,36.28] if m.detail else [32.88,34.66,36.28]):
        m.column(x,y,z,1.61,.12,IRON,n,cap=False)
    m.column(x,y,36.40,1.65,.6,'94765a',n,upper=0)


def build(m):
    walls=m.walls(PLAN)
    for i,w in enumerate(walls):
        w.panel(w.length/2,0,w.length,28,brick('99513f' if i==0 else 'b2a18b' if i in (1,7) else '987961'),0)
    m.cap(PLAN,28,DECK)
    street(m,walls[0])
    for i in (3,4,5):
        w=walls[i]
        bays=(1.38,3.34,5.32,7.28) if i==4 else (2.1,5.68,10.66,14.1)
        for j in range(8):
            for x in bays:
                opening(m,w,x,1.43+3.43*j,1.83)
    for w in walls[1:]:
        w.box(w.length/2,28,w.length,.16,.54,'a28e77',-.08)
        if m.detail:
            w.box(w.length/2,28.54,w.length,.19,.075,STONE,-.09)
    m.prism([(-4.39,-6.11),(1.31,-6.14),(1.31,-2.71),(-.31,-2.71),
             (-.35,.45),(-4.40,.51)],28,31.2,brick('90725b'),cap='777672')
    m.box(-2.21,-1.66,31.2,2.73,2.34,1.71,metal('979796'),top='606568')
    m.box(-2.21,-1.66,32.91,2.35,1.85,.11,IRON)
    m.box(-1.20,-8.22,28,1.59,2.52,.37,'575453',top=glass('acc5c4'))
    m.box(-.1,8.44,28,8.16,7.49,.1,'bcac95')
    m.box(2.45,9.52,28.1,2.16,3.21,1.28,metal('626769'))
    if m.detail:
        for j in range(8):
            m.box(-2.21,-2.45+j*.22,33.02,2.29,.07,.065,'afb1a9')
        for j in range(4):
            m.box(-1.2,-9.38+j*.77,28.37,1.59,.055,.06,IRON)
        m.box(-1.2,-8.22,28.37,.06,2.52,.06,IRON)
        for y in (8.76,10.28):
            m.column(2.45,y,29.38,.63,.09,IRON,12)
        for y in (1.84,4.14):
            m.column(-3.87,y,28,.23,1.4,'66534a',8)
            m.column(-3.87,y,29.4,.32,.15,IRON,8)
    tank(m)
