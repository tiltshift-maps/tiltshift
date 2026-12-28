"""West Fourth, narrow western member of the paired walk-ups."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window, ashlar

PLACE = dict(name="145 West 4th Street", group="building",
             at=[-74.00027664, 40.73160732], angle=-32.805,
             view=[.1, -10.9, 9.4, 20.72, 56, 51], frame=320, detail=52,
             replace=[[0, 0, 1.2, 1.2]],
             buildingCut=[[(-2.515,-11.757),(-1.89,-11.757),
                           (-1.89,1.885),(-2.513,1.885)]])

PLAN = [(-2.516,-11.758),(2.813,-11.759),(2.814,-4.892),
        (1.666,-4.892),(1.666,-2.599),(2.815,-1.488),(2.815,.887),
        (1.55,.887),(1.551,4.703),(1.967,4.703),(1.968,13.637),
        (-1.905,13.638),(-1.907,1.885),(-2.514,1.885)]
IRON = metal("343335")
CAP = metal("45484a")
EDGE = metal("757675")
STONE = "d5a579"
DARK = "53382e"
FLOORS = (4.52,7.87,11.22,14.57)


def escape(m, w, center, span):
    # Grated landings, sloping stringers, and a drop ladder at the lower stop.
    def bar(x,z,u,v,d,r=.027):
        m.beam(w.pt(x,z,d), w.pt(u,v,d), r, IRON, 4)

    for k,z in enumerate(FLOORS):
        w.box(center,z,span,.92,.091,IRON,.48)
        w.box(center,z+.91,span,.055,.065,IRON,.93)
        for s in (center-span/2+.04,center+span/2-.04):
            w.box(s,z,.065,.064,.95,IRON,.93)
            w.box(s,z+.91,.05,.92,.055,IRON,.48)
            if m.detail:
                m.beam(w.pt(s,z-.67,.02),w.pt(s,z,.85),.04,IRON,4)
                for j in range(1,6):
                    w.box(s,z,.03,.033,.92,IRON,j*.15)
        if m.detail:
            for j in range(1,20):
                w.box(center+span*(j/20-.5),z,.032,.038,.92,IRON,.93)
            w.box(center,z+.24,span,.047,.04,IRON,.93)
        if k:
            x = center-span*.36
            u = center+span*.36
            for d in (.26,.76):
                bar(x,z-3.27,u,z+.07,d,.065)
                if m.detail:
                    bar(x,z-2.5,u,z+.84,d)
            if m.detail:
                for j in range(12):
                    w.box(x+(u-x)*j/12,z-3.27+3.34*j/12,.2,.54,.047,IRON,.5)
    if m.detail:
        for s in (center-.91,center-.49):
            w.box(s,3.1,.045,.052,2.46,IRON,1)
        for j in range(8):
            w.box(center-.7,3.2+j*.29,.42,.046,.04,IRON,1)


def facade(m,w):
    mid = w.length/2
    w.box(mid,0,w.length,.09,4.43,ashlar("aa7353"),.038)
    w.box(mid,0,w.length,.16,.82,"7b5646",.07)
    for z,h in [(4.36,.17),(7.8,.08),(11.13,.09),(14.43,.13),(17.08,.12)]:
        w.box(mid,z,w.length,.19,h,STONE,.07)
    for s in (1.24,3.61):
        door = s < 2
        sill = .72 if door else 1.04
        w.arch(s,sill,1.69,3.42-sill+.8,DARK,.119)
        w.arch(s,sill,1.47,4.08-sill,IRON,.15)
        w.arch(s,sill+.11,1.28,3.86-sill,
               glass("364046") if door else room_window("849697",*w.pt(s,sill)),.18)
        w.box(s,3.31,1.4,.08,.09,IRON,.21)
        if door:
            w.panel(s,.72,1.32,.68,"44332b",.216)
            w.box(s,.71,1.44,.08,2.58,DARK,.15)
            for j in range(4):
                w.box(s,.18*j,1.78,1.56-j*.31,.18,"948678",.78-j*.155)
            for x in (s-.87,s+.87):
                w.box(x,0,.14,1.53,.46,"806e61",.77)
                m.beam(w.pt(x,1.67,.2),w.pt(x,1.02,1.5),.05,IRON,5)
                for j in range(6):
                    w.box(x,.4,.042,.05,1.24-.12*j,IRON,.22+j*.25)
            if m.detail:
                for x in (s-.5,s+.5):
                    w.box(x,1.36,.07,.063,1.97,IRON,.208)
                w.box(s+.46,1.6,.054,.09,.26,"cbac74",.26)
        else:
            w.box(s,.92,1.67,.32,.14,STONE,.19)
            w.panel(s,2.22,1.31,.078,IRON,.218)
        for k,z in enumerate(FLOORS):
            sill=z+.36
            h=1.92 if k<3 else 1.72
            w.panel(s,sill-.06,1.31,h+.16,DARK,.05)
            w.panel(s,sill,1.094,h,room_window("627887",*w.pt(s,sill+h/2)),.089)
            w.box(s,sill-.13,1.48,.265,.14,STONE,.123)
            w.panel(s,sill+h*.53,1.15,.079,IRON,.13)
            w.box(s,sill+h+.06,1.43,.164,.14,"b87d51",.07)
            if k==2:
                for j in range(13):
                    a,b=pi*j/13,pi*(j+1)/13
                    def arc(t,r):
                        return w.pt(s+r*cos(t),sill+h+.06+.70*r*sin(t),.14)
                    m.quad(arc(a,.5),arc(a,.76),arc(b,.76),arc(b,.5),
                           STONE if j%2 else "cb905c")
            if m.detail:
                for x in (s-.575,s+.575):
                    w.box(x,sill,.06,.09,h,IRON,.084)
                if k==3:
                    w.box(s,16.78,1.6,.235,.25,STONE,.092)
                    for j in range(-3,4):
                        w.panel(s+j*.19,16.84,.105,.11,"a76943",.23)
    for s in (.15,w.length-.15):
        w.box(s,4.53,.26,.11,12.53,brick("ad6743"),.046)
        if m.detail:
            w.box(s,14.08,.29,.17,.49,STONE,.078)
            w.panel(s,14.16,.17,.31,"965138",.19)
    for z,d,h,c in [(17.2,.28,.14,CAP),(17.34,.45,.35,IRON),
                    (17.69,.59,.13,EDGE),(17.82,.36,.59,CAP),(18.41,.44,.11,EDGE)]:
        w.box(mid,z,w.length,d,h,c,d/2)
    for j in range(11):
        s=(j+.5)*w.length/11
        w.box(s,17.27,.18,.52,.41,CAP,.27)
        if m.detail:
            w.panel(s,17.88,.37,.46,IRON,.39)
            w.panel(s,17.94,.27,.34,EDGE,.42)
            w.panel(s,18,.16,.21,CAP,.45)
    if m.detail:
        for j in range(14):
            w.box(2.3+j*.214,0,.034,.04,.99,IRON,.71)
        w.box(3.69,.95,2.99,.06,.06,IRON,.71)
    escape(m,w,2.6,3.88)


def build(m):
    m.prism(PLAN,0,18.07,brick("936149"),cap="d4cec0")
    walls=list(m.walls(PLAN))
    w=walls[0]
    w.panel(w.length/2,4.43,w.length,12.78,brick("c57e50"),.019)
    facade(m,w)
    for i,w in enumerate(walls[1:],1):
        w.box(w.length/2,18.07,w.length,.15,.3,"b69e88",-.075,top="ece1ca")
        if i not in (3,7,9,10,11):
            continue
        bays={3:[1.14],7:[1.1,2.73],9:[1.32,3.48,5.64,7.8],
              10:[.92,2.94],11:[1.23,3.44,5.9,8.22]}[i]
        for z in (.5,*FLOORS):
            for s in bays:
                if i==11 and (z<4 or (s>8 and z<11)):
                    continue
                w.panel(s,z+.42,1.06,1.88,DARK)
                w.panel(s,z+.51,.9,1.68,room_window("60727a",*w.pt(s,z+.51)),.067)
                if m.detail:
                    w.panel(s,z+1.36,.93,.074,IRON,.1)
                    w.box(s,z+.38,1.2,.19,.11,"c4a887",.073)
    escape(m,walls[10],1.93,3.48)
    # Small stair enclosure set back within the neck, and vent stacks.
    m.box(-.29,2.53,18.07,2.26,2.67,1.99,brick("856253"))
    m.box(-.29,2.53,20.06,2.42,2.84,.15,EDGE,top="aea99d")
    m.box(-.31,1.16,18.08,1,.09,1.78,CAP)
    for x,y in [(1.33,-8.7),(-1.54,-1.7),(.98,7.9),(-1.1,11.7)]:
        m.column(x,y,18.07,.115,.62,CAP,8)
        m.column(x,y,18.69,.18,.1,EDGE,8)
    for x,y in [(2.31,-10.87),(1.48,6.74)]:
        m.box(x,y,18.07,.65,1.04,.91,brick("99715b"),top="cbb9a6")
