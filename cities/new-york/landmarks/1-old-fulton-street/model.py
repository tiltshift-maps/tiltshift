from art import brick, glass, metal, room_window

# Old Fulton runs along AB. Water returns from D to A.
A, B, C, D = (-9.34,-10.008), (9.35,-10.009), (9.34,10.008), (-9.349,10.009)
PLACE = dict(name="Franklin House (1 Old Fulton Street)", group="building",
             at=[-73.99394941,40.70307037], angle=-36.542,
             replace=[[0,0,3,3]],
             view=[0,0,7,19.85,61,62])

iron = metal("403936")
bronze = metal("65554a")
stone = "d3c6ac"
sage = "667370"
slate = "414d4e"


def shop(m, w, count):
    step = w.length/count
    for i in range(count):
        s = (i+.5)*step
        entry = (count == 8 and i == 4) or (count == 9 and i == 5)
        display = i == 6
        pane = room_window("405659", *w.pt(s,.7))
        w.panel(s,.05,step-.03,3.14,slate if entry else sage,.025)
        w.panel(s,2.43,step-.53,.54,glass("273537"),.06)
        w.panel(s,.65,step-.54,1.62,pane,.06)
        if m.detail:
            if not display:
                w.box(s,.14,.095,.13,2.25,sage,.066)
                for q in (-1,1):
                    w.panel(s+q*.44,.16,.64,.37,slate,.07)
                    w.panel(s+q*.44,.21,.55,.27,sage,.1)
                    if entry:
                        w.box(s+q*.15,.86,.04,.19,.39,"c8aa70",.12)
            else:
                w.box(s,.54,step-.4,.35,.1,sage,.12)
            w.box(s,2.3,step-.38,.17,.1,slate,.075)
    for i in range(count+1):
        s = min(max(i*step,.18),w.length-.18)
        w.box(s,0,.345,.32,3.16,stone,.09)
        if m.detail:
            w.box(s,2.97,.48,.43,.17,"e2d7c1",.1)
            w.box(s,.02,.41,.39,.24,"a59987",.1)
    w.box(w.length/2,3.14,w.length,.52,.31,sage,.15)
    w.box(w.length/2,3.45,w.length,.76,.13,stone,.22)


def sash(m,w,s,z,h,order):
    trim = bronze if order else stone
    pane = room_window("53626a",*w.pt(s,z))
    w.panel(s,z-.06,1.16,h+.12,iron,.028)
    w.panel(s,z,1.0,h,pane,.063)
    if m.detail:
        w.panel(s,z+h*.5,1,.072,iron,.097)
        w.box(s,z-.12,1.29,.24,.1,trim,.09)
        w.box(s,z+h+.04,1.33,.24,.15,trim,.09)
        if order:
            w.box(s,z+h+.19,1.52,.36,.085,iron,.14)
            for side in (-.61,.61):
                w.box(s+side,z+h-.18,.135,.26,.35,bronze,.12)
    else:
        w.panel(s,z+h+.04,1.34,.16,trim,.085)
    if order == 2:
        y = z+h+.26
        w.model.tri(w.pt(s-.77,y,.22),w.pt(s+.77,y,.22),w.pt(s,y+.34,.22),iron)
        if m.detail:
            for side in (-.76,.76):
                m.beam(w.pt(s+side,y,.22),w.pt(s,y+.34,.22),.065,bronze,4)


def cornice(m,w):
    for z,d,h,col in [(13.12,.26,.12,bronze),(13.24,.19,.51,iron),
                      (13.75,.53,.14,bronze),(13.89,.66,.1,iron)]:
        w.box(w.length/2,z,w.length,d+.06,h,col,(d-.06)/2)
    for j in range(11):
        s = .22+(w.length-.44)*j/10
        w.box(s,13.07,.21,.47,.67,bronze,.2)
        if m.detail:
            w.box(s,13.52,.3,.62,.19,iron,.26)
    if m.detail:
        for j in range(50):
            w.box((j+.5)*w.length/50,13.62,.14,.34,.105,"917c64",.14)


def escape(m,w):
    for left,right,z in [(5.0,9.55,3.83),(5,16.1,7.57),(3,14.55,10.56)]:
        c = (left+right)/2
        w.box(c,z,right-left,1.06,.105,iron,.48)
        w.box(c,z+.99,right-left,.075,.07,iron,.95)
        n = round((right-left)/(.26 if m.detail else .66))
        for i in range(n+1):
            s = left+(right-left)*i/n
            w.box(s,z+.1,.045,.06,.9,iron,.95)
            if m.detail and i%5 == 0:
                m.beam(w.pt(s,z-.48,-.03),w.pt(s,z,.89),.052,iron,4)
        for s in (left,right):
            w.box(s,z+.99,.075,1,.07,iron,.47)
    for s,z,h in [(6.65,3.91,3.72),(9.7,7.63,2.99)]:
        for out in (.23,.84):
            m.beam(w.pt(s,z,out),w.pt(s+2.4,z+h,out),.104,iron,4)
        for i in range(12 if m.detail else 6):
            t = i/(12 if m.detail else 6)
            w.box(s+2.4*t,z+h*t,.23,.67,.056,iron,.53)
    if m.detail:
        for s in (5.19,5.8):
            w.box(s,2.32,.052,.065,3.75,iron,1)
        for i in range(13):
            w.box(5.5,2.4+i*.29,.65,.055,.045,iron,1)


def build(m):
    e,f,g = (9.342,5.69),(-2.64,5.69),(-2.64,10.009)
    ring = [A,B,e,f,g,D]
    m.prism([A,B,C,D],0,3.58,"514e48",cap=False)
    m.prism([e,C,g,f],3.58,4.4,brick("886654"),cap="847e74")
    m.prism(ring,3.58,13.78,brick("a76854"),cap="b6b1a3")
    front, water = m.wall(A,B),m.wall(D,A)
    shop(m,front,8)
    shop(m,water,9)
    for wall in (front,water):
        cornice(m,wall)
    for w,n in [(front,9),(water,9),(m.wall(e,f),5),(m.wall(f,g),2)]:
        for i in range(n):
            s = (i+.5)*w.length/n
            for j,(z,h) in enumerate([(4.01,2.54),(7.82,1.86),(10.94,1.68)]):
                order = 0
                if w is front:
                    if j == 0 and 2 <= i <= 6:
                        order = 2
                    elif j == 2 and i < 7 or j == 1 and i == 3:
                        order = 1
                sash(m,w,s,z,h,order)
    escape(m,front)
    for w in m.walls(ring):
        w.box(w.length/2,13.78,w.length,.18,.19,"847365",-.1)
    for x,y in [(-6.7,7.6),(-2,-3.6),(7,3.85)]:
        m.box(x,y,13.78,.85,1.38,.56,slate)
        m.box(x,y,14.34,1,1.52,.11,"d3cfc1")
        if m.detail:
            for j in range(4):
                m.box(x,y-.45+.3*j,14.45,.86,.075,.045,bronze)
    for x,y in [(-4,8.9),(8.5,-6),(-8.4,4.6),(8.5,-3.4)]:
        m.box(x,y,13.78,.56,.74,.85,brick("935d48"))
        m.box(x,y,14.63,.66,.85,.115,stone)
    m.box(3.1,7.82,4.4,2.6,1.17,.68,sage)
