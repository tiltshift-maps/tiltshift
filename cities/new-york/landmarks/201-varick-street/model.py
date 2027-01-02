"""U.S. Appraisers' Stores, looking southwest over Houston and Varick."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Federal Building at 201 Varick Street",
             at=[-74.00626559, 40.72833215], angle=-7.12, group="building",
             view=[0, 0, 25, 18.06, 55, -123], detail=115,
             replace=[[0, 0, 6, 6]])

X, Y = 61.175, 30.575
buff = brick("baa18a")
pier = brick("cab49d")
stone = ashlar("d6cebb")
trim = "e3d8be"
shadow = "856d5c"
iron = metal("464b4a")
deck = "837f78"


def build(m):
    # Three continuous skins. Cap only the exposed part at each shoulder.
    a, b = -20.98, 20.75
    s, n = -Y+7.38, Y-6.75
    east = X-2.4
    lo, hi = -23, 23
    plan = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
    waist = [(-X,-Y), (a,-Y), (a,s), (b,s), (b,-Y), (X,-Y),
             (X,Y), (b,Y), (b,n), (a,n), (a,Y), (-X,Y)]
    crown = waist[:6]+[(X,lo), (east,lo), (east,hi), (X,hi)]+waist[6:]
    m.prism(plan, 0, 9.1, stone, cap=False)
    m.prism(plan, 9.1, 29.6, buff, cap=False)
    m.prism(waist, 29.6, 46.4, buff, cap=False)
    m.prism(crown, 46.4, 50.2, buff, cap=deck)
    for y1,y2 in [(-Y,s), (n,Y)]:
        m.cap([(a,y1),(b,y1),(b,y2),(a,y2)], 29.6, "968f83")
    m.cap([(east,lo),(X,lo),(X,hi),(east,hi)], 46.4, deck)

    for side,w in enumerate(m.walls(plan)):
        long = side in (0,2)
        count = 18 if long else 9
        # The narrow east attic has its own end piers.
        if long:
            l,r = (X+a,X+b) if side==0 else (X-b,X-a)
            edges = [l*j/6 for j in range(6)]+[l+(r-l)*j/6 for j in range(6)]
            edges += [r+(2*X-r)*j/6 for j in range(7)]
        elif side==1:
            edges = [0]+[Y+lo+46*j/7 for j in range(8)]+[2*Y]
        else:
            edges = [2*Y*j/9 for j in range(10)]
        w.box(w.length/2, 8.93, w.length, .36, .23, trim)
        for i in range(count):
            left,right = edges[i:i+2]
            u, span = (left+right)/2, right-left
            corner = i in (0,count-1)
            paired = (side==1 and corner) or (side==0 and i>=16) or (side==2 and i<2)
            triple = side==3 and corner or side==0 and i==0 or side==2 and i==17
            panes = 2 if paired else 3 if triple else 4 if side==1 else 1
            step = long and 6<=i<12
            attic = side==1 and not corner
            retreat = (7.38 if side==0 else 6.75) if step else 2.4 if attic else 0
            shoulder = 29.6 if step else 46.4 if attic else 50.2
            back = m.wall(w.xy(left,-retreat),w.xy(right,-retreat))
            entry = (side,i) in [(1,4),(2,5),(2,8),(3,4)]
            if entry:
                portal(w,u,side==2 and i==5,m.detail)
            elif long and 3<=i<=14:
                w.panel(u,.33,span-1,3.96,metal("716f68"),.06)
                if m.detail:
                    for j in range(6):
                        w.panel(u,.65+j*.59,span-1.15,.1,iron,.11)
            else:
                for j in range(2):
                    w.panel(u+(j-.5)*2.2,.58,1.94,3.72,glass("38484d"),.07)
            if m.detail:
                w.panel(u,4.64,span-1,.52,"beb39e",.06)
                if not corner:
                    w.box(left+.21,9.16,.42,.28,shoulder-9.16,pier)
                    if retreat:
                        back.box(.21,shoulder,.42,.28,50.2-shoulder,pier)
            for floor in range(1,12):
                z = 5.8 if floor==1 else 9.87+(floor-2)*4.1
                if floor==11:
                    z = 46.85
                wall,c = (back,span/2) if z>shoulder else (w,u)
                pitch = 2.12 if paired else 1.58 if triple else 1.37
                width = (1.21 if paired else 1.04) if panes>1 else span-1.28
                for j in range(panes):
                    pos = c+(j-(panes-1)/2)*pitch
                    tone = "42545a" if panes>1 else "536069"
                    pane = room_window(tone,*wall.pt(pos,z))
                    wall.panel(pos,z,width,2.66,pane,.09)
                    if m.detail:
                        wall.panel(pos,z-.14,width+.12,.14,trim,.1)
                        wall.panel(pos,z+2.1,width,.095,iron,.16)
                        if panes==1:
                            for offset in (-.28,0,.28):
                                wall.panel(pos+width*offset,z,.11,2.66,iron,.13)
                            if (i+floor*3)%5<2:
                                wall.panel(pos-width*.39,z,width*.21,2.66,metal("838585"),.12)
                        elif side==1 and floor>=9:
                            for k in range(3):
                                wall.panel(pos,z-.41-k*.23,width-.19*k,.13,shadow,.08)
            # Tall masonry frames, with a lower corbelled crest over the terraces.
            w.box(u,shoulder-.04,span,.34,.31,stone)
            if retreat:
                back.box(span/2,50.16,span,.34,.31,stone)
            if paired and corner:
                w.box(u,50.47,span,.49,.93,pier)
                w.box(u,51.4,span,.67,.27,trim)
                for k in range(8):
                    center = left+(k+.5)*span/8
                    if m.detail:
                        w.arch(center,50.49,.52,.85,shadow,.29,5)
                    else:
                        w.panel(center,50.49,.52,.85,shadow,.29)
            if m.detail:
                for k in range(5):
                    w.panel(u+(k-2)*.78,shoulder-.5,.41,.4,shadow,.07)
                if triple:
                    for k in range(2,12):
                        w.panel(u,9.33+(k-2)*4.1,span,.16,trim,.07)
                if paired:
                    for j in (-1,1):
                        w.box(u+j*1.93,41.96,.28,.44,8.18,pier)
                if side==1:
                    for z in (37.62,41.72):
                        w.box(u,z,span,.36,.16,trim)
    # Windows on the short returns inside both long-street notches.
    for k in (1,3,7,9):
        wall = m.wall(waist[k],waist[k+1])
        for j in range(5):
            z = 30.37+j*4.1
            wall.panel(wall.length/2,z,wall.length-1.45,2.66,
                       room_window("43545b",*wall.pt(wall.length/2,z)),.09)
    # Light service enclosure on the King Street terrace.
    m.box(6,-26.7,29.6,23,5.1,2.62,metal("a7a193"),top="d9d3c4",bottom=False)
    if m.detail:
        for j in range(5):
            m.box(10+j*1.4,-26.7,32.22,.68,3,.35,iron)
        for j in range(4):
            m.box(-4+j*3,-26.7,32.22,.13,5.08,.14,"b4ac99")
    roof(m)


def portal(w,u,arched,detail):
    w.panel(u,0,5.9,5.48,"908c82",.08)
    if arched:
        w.arch(u,0,4.55,5.23,glass("34484c"),.14)
    else:
        w.panel(u,0,4.8,4.48,glass("34484c"),.14)
        w.box(u,3.32,5.6,1.78,.27,iron,.65)
    if detail:
        for j in range(-2,3):
            w.panel(u+j*1.04,0,.11,3.15,trim,.2)
        w.panel(u,3.09,4.45,.12,trim,.23)


def roof(m):
    def house(x,y,w,d,h):
        m.box(x,y,50.2,w,d,h-50.2,brick("a18c79"),top="e2dbcb",bottom=False)
        if m.detail:
            for sign in (-1,1):
                face = m.wall((x+sign*w/2,y+sign*d/2),(x-sign*w/2,y+sign*d/2))
                for j in range(int(w/4)):
                    face.panel(2+j*4,h-3,2.5,1.8,iron,.08)
    house(-52.9,.35,10,7.8,57.4)
    house(-45.4,.7,5,5,54.6)
    house(51.1,.3,6.8,21,59)
    house(46.15,.3,3.1,21,54.3)
    house(42.9,.3,3.4,5,54.3)
    house(0,.4,42.4,7.3,56.3)
    for x in (-28.2,28.2):
        house(x,.4,14,7.3,61)
    for x,num in [(-17,8),(11,5)]:
        spacing = 19/num
        m.box(x,12,50.2,20,7,4,metal("898c83"),bottom=False)
        for j in range(num):
            cx = x+(j-(num-1)/2)*spacing
            m.column(cx,12,54.2,spacing*.43,.39,iron,10 if m.detail else 6)
            if m.detail:
                m.column(cx,12,54.59,.38,.19,"c5bfae",8)
                for k in range(3):
                    m.box(cx,12,54.61+k*.04,spacing*.78,.18,.035,"b5b6ac",k*1.047)
    m.box(20,-12,50.2,35,10,2.3,metal("697575"),bottom=False)
    for k in range(11):
        m.box(5+k*3,-12,52.5,.23,10,.24,"c5c7bf")
    if m.detail:
        for j in range(4):
            m.box(20,-16+j*2.6,52.5,35,.18,.17,"b7b7a9")
        for x in (-38,38):
            m.box(x,7,50.2,4,18,1.15,"bfbab0")
