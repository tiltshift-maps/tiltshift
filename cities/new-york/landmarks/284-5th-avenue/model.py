"""The Wilbraham. Local X runs from the residential entry toward Fifth."""
from art import ashlar, brick, glass, metal, room_window, standing_seam

X, Y = 19.208, 6.03
PLACE = dict(name="The Wilbraham", at=[-73.98666523, 40.74619639],
             angle=-28.697108, group="building", view=[6,-3,17,19.12,43,-6],
             frame=360, detail=55, replace=[[0,0,2,2]],
             buildingCut=[[0,5.63,2*X,.80],[-18.898,-.40,.62,11.26]])

stone = ashlar("966d5b")
edge = "b48c72"
iron = metal("624c44")
shadow = "402f30"
copper = standing_seam("80b7a0")
green = metal("41766a")
red = brick("a45040")
bays = [2.15, 7.65, 13.5, 20.3, 25.75, 31.0, 35.65]


def build(m):
    for lo, hi, paint in [(0,.68,"827571"),(.68,9.52,stone),(9.52,25.96,red),
                          (25.96,29.15,ashlar("886351"))]:
        m.box(0,0,lo,2*X,2*Y,hi-lo,paint,top=False,bottom=False)
    south = m.wall((-X,-Y),(X,-Y))
    east = m.wall((X,-Y),(X,Y))
    elevation(m,south,bays,False)
    elevation(m,east,[3.24,8.82],True)
    escape(m,south)
    roof(m,south,east)


def elevation(m,w,centres,avenue):
    # Trim returns around the corner, stopping at the two party lines.
    for z,h,d,paint in [(9.04,.66,.21,iron),(9.7,.16,.43,edge),
                        (21.28,.82,.13,stone),(22.1,.14,.24,edge),
                        (24.92,.76,.13,stone),(25.68,.34,.38,iron),
                        (26.02,.17,.46,edge),(28.82,.33,.28,stone)]:
        w.box(w.length/2,z,w.length,d,h,paint,d/2)
    if m.detail:
        for i in range(int(w.length/.61)):
            w.box(.35+.61*i,25.48,.24,.2,.42,edge,.22)
    for i,s in enumerate(centres):
        count = 3 if avenue else 2
        step = 1.42
        width = count*step
        # Recess color, iron shafts, and relief panels between the three loft tiers.
        w.panel(s,9.86,width+.33,11.42,iron,.045)
        for j in range(count+1):
            u = s+(j-count/2)*step
            if m.detail:
                if j in (0,count):
                    w.box(u,9.87,.2,.17,11.5,stone,.12)
                else:
                    m.column(*w.xy(u,.14),9.87,.145,11.48,"8b6856",8)
                for z in (12.76,13.72,16.78,17.82,21.08):
                    w.box(u,z,.34,.27,.19,edge,.16)
            else:
                w.panel(u,9.86,.22,11.42,stone,.12)
        for j in range(count):
            u = s+(j-(count-1)/2)*step
            for k,z in enumerate((10.03,14.02,18.11,22.46)):
                tint = room_window(("52616a","667479","435763")[(i+j+k)%3],*w.pt(u,z))
                h = 2.65 if k<3 else 2.35
                if k==1:
                    w.arch(u,z,1.13,h,tint,.084,8 if m.detail else 4)
                else:
                    w.panel(u,z,1.13,h,tint,.084)
                if m.detail:
                    w.panel(u,z+h-.63,1.14,.09,shadow,.13)
                    w.box(u,z-.08,1.19,.15,.1,edge,.16)
                    if k<2:
                        a = z+3.14
                        w.panel(u,a-.32,1.05,.65,"795849",.10)
                        m.quad(w.pt(u-.45,a,.14),w.pt(u,a-.25,.14),
                               w.pt(u+.45,a,.14),w.pt(u,a+.25,.14),iron)
                    if k in (1,3) and (i*3+j+k)%6==2:
                        w.box(u,z,.74,.48,.38,"c4bcb1",.31)
                        w.panel(u,z+.06,.61,.24,"535453",.57)
        attic = [s-1.42,s,s+1.42] if avenue else [s]
        for u in attic:
            w.panel(u,26.41,1.32,2.12,shadow,.05)
            w.panel(u,26.51,1.1,1.92,room_window("54646a",*w.pt(u,26.51)),.09)
            if m.detail:
                w.panel(u,27.45,1.11,.07,iron,.14)
        dormer(m,w,s)
    if not avenue:
        for u in (10.57,16.9):
            for z in (10.36,14.39,18.46,22.63,26.72):
                w.panel(u,z,.66,1.73,room_window("384955",*w.pt(u,z)),.08)
                if m.detail:
                    w.box(u,z-.13,.86,.2,.13,edge,.11)
    base(m,w,avenue)


def base(m,w,avenue):
    shops = [(1.21,10.85)] if avenue else [(4.7,15.47),(28.42,37.22)]
    piers = [(.6,1.18),(11.46,1.18)] if avenue else [(4.11,1.1),(16.11,1.2),
             (22.12,1.08),(27.78,1.18),(37.81,1.13)]
    for s,b in piers:
        w.box(s,.7,b,.22,8.31,stone,.11)
        if m.detail:
            for j in range(16):
                w.panel(s,.83+j*.49,b,.055,iron,.245)
            w.box(s,8.55,b+.14,.32,.46,edge,.17)
    for a,b in shops:
        s = (a+b)/2
        step = (b-a)/4
        w.panel(s,.15,b-a,8.88,iron,.05)
        for j in range(4):
            u = a+(j+.5)*step
            w.panel(u,.23,step-.17,3.34,glass("39464c"),.10)
            w.panel(u,5.07,step-.2,3.51,room_window("799099",*w.pt(u,5.07)),.10)
            if m.detail:
                w.panel(u,6.91,step-.18,.095,shadow,.15)
                for k in range(8):
                    w.panel(u,.4+.4*k,step-.16,.05,"857e71",.17)
        w.box(s,.06,.48,.3,3.55,stone,.17)
        w.box(s,3.65,b-a,.64,1.22,"302d36",.34)
        m.column(*w.xy(s,.15),4.91,.275,3.94,iron,8)
        w.box(s,8.54,.83,.46,.43,stone,.23)
    if avenue:
        return
    for s in (2.13,19.35,24.97):
        portal = s<4
        w.arch(s,.06,3.65,5.75,edge,.11)
        w.arch(s,.08,3.18,5.42,iron,.15)
        w.arch(s,.1,2.61,5.08,glass("303e45"),.19)
        w.box(s,3.18,3.24,.23,.18,iron,.25)
        w.panel(s,.1,.12,3.08,iron,.24)
        w.box(s,5.68,3.92,.37,.2,edge,.2)
        for sign in (-1,1):
            u = s+sign*.66
            w.panel(u,6.07,1.21,2.44,room_window("475762",*w.pt(u,6.07)),.10)
            if portal or m.detail:
                for r in (1.32,1.72):
                    m.column(*w.xy(s+sign*r,.28),.04,.18,3.18,stone,8)
                w.box(s+sign*1.52,3.07,.8,.48,.35,edge,.29)
        if m.detail:
            w.box(s,5.22,.43,.28,.55,stone,.31)


def dormer(m,w,s):
    w.box(s,29.16,2.95,1.24,2.94,green,-.57)
    w.box(s,29.01,3.18,.4,.49,stone,.11)
    w.box(s,32.1,3.27,1.42,.22,"497d70",-.45)
    for u in (s-.63,s+.63):
        w.panel(u,29.58,1.04,2.36,room_window("435666",*w.pt(u,29.58)),.11)
        if m.detail:
            w.panel(u,30.65,1.07,.095,green,.15)
    if m.detail:
        for u in (s-1.32,s,s+1.32):
            w.box(u,29.54,.14,.16,2.52,"97c5aa",.14)

def escape(m,w):
    levels = (5.93,9.94,13.93,18.02,22.37,26.42,29.55)
    for level,z in enumerate(levels):
        w.box(22.1,z,5.28,1.33,.14,green,.66)
        w.box(22.1,z+1.09,5.28,.08,.085,green,1.29)
        n = 24 if m.detail else 6
        for i in range(n+1):
            u = 19.5+5.2*i/n
            m.wire(w.pt(u,z+.11,1.29),w.pt(u,z+1.14,1.29),.028,green)
        for u in (19.5,24.7):
            m.wire(w.pt(u,z+1.13),w.pt(u,z+1.13,1.29),.045,green)
        if level+1<len(levels):
            end = levels[level+1]
            for d in (.43,1.03):
                m.wire(w.pt(20.66,z,d),w.pt(23.54,end+.1,d),.075,green)
            if m.detail:
                for j in range(1,14):
                    u = 20.66+2.88*j/14
                    a = z+(end+.1-z)*j/14
                    m.wire(w.pt(u,a,.43),w.pt(u,a,1.03),.042,green)


def roof(m,south,east):
    # Mansard turns the corner at Fifth. Both party faces rise vertically.
    bottom = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    deck = [(-X,-4.74),(17.92,-4.74),(17.92,Y),(-X,Y)]
    for i in range(4):
        j = (i+1)%4
        m.quad((*bottom[i],29.15),(*bottom[j],29.15),(*deck[j],33.2),
               (*deck[i],33.2),copper if i<2 else brick("a18875"))
    m.cap(deck,33.2,"73635a")
    for wall in (south,east):
        d = 1.37
        start = 0 if wall is south else 1.42
        wall.box(start+(wall.length-1.42)/2,33.15,wall.length-1.42,.2,.17,green,-d)
        n = round((wall.length-1.42)/1.64)
        for i in range(n+1):
            u = start+(wall.length-1.42)*i/n
            m.wire(wall.pt(u,33.24,-d),wall.pt(u,34.18,-d),.033,iron)
        m.wire(wall.pt(start,34.18,-d),wall.pt(start+wall.length-1.42,34.18,-d),.04,iron)
    for s in (4.54,16.92,28.34,33.32):
        south.box(s,29.34,1.21,1.67,4.83,red,-.8)
        south.box(s,34.17,1.42,1.84,.27,stone,-.8)
        if m.detail:
            for sign in (-1,1):
                south.box(s+sign*.53,29.48,.19,.21,4.58,edge,.04)
    # CityGML high plane wraps around the tank end.
    pent = [(-X,-2.27),(-14.56,-2.27),(-14.56,-4.08),(.54,-4.08),(.54,Y),(-X,Y)]
    m.prism(pent,33.2,35.9,ashlar("b29a80"),cap="ded2ba")
    for i in range(8):
        x = -13.54+1.85*i
        m.wall((x,-4.08),(x+1,-4.08)).panel(0,33.59,1.45,1.83,
                 room_window("50616a",x,-4.08,33.59),.04)
    m.box(-6.34,1.36,35.9,13.62,1.07,.47,"998f7e")
    for x in (-12,-8,-3):
        m.box(x,1.36,36.37,1.66,1.55,.44,"c7bda9")
        if m.detail:
            m.column(x,1.36,36.81,.54,.08,iron,10)
    m.box(-16.28,3.08,35.9,3.42,3.42,.61,iron)
    m.column(-16.28,3.08,36.51,1.5,2.9,"956d4f",12)
    if m.detail:
        for z in (36.77,37.8,38.96):
            m.column(-16.28,3.08,z,1.55,.09,iron,12)
    m.column(-16.28,3.08,39.41,1.5,.68,"b18c6d",12,upper=.08)
    for x,y in ((2,-3.6),(7,-3.6),(12,-3.6),(16,-2),(16,3),(7,4.9)):
        m.box(x,y,33.2,2.1,1,.57,"96593d")
        m.column(x,y,33.77,.62,1.07,"526541",6,upper=.41)
        if m.detail:
            m.column(x+.62,y,33.77,.44,.72,"758251",6,upper=.29)
    for x,y in ((4,2),(11,0)):
        m.column(x,y,33.2,.08,2.33,iron,6)
        m.column(x,y,35.1,1.23,.44,"c58262",8,upper=.12)
