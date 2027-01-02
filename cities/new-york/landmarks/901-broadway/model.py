"""The surviving Second Empire pavilion and 20th Street range."""
from art import glass, metal, room_window

# Axes along the two shared walls, origin at the footprint centroid.
A, B = (-14.7712, -3.8564), (16.8358, -3.8564)
C, D, E = (15.5759, .1629), (10.5816, 4.1389), (-14.7711, 4.1389)
PLAN = [A, B, C, D, E]
PLACE = dict(name="Former Lord & Taylor Building (901 Broadway)",
             at=[-73.99008254, 40.73917881], angle=-28.8234, group="building",
             replace=[[0, 0, 3, 3]],
             frame=350, view=[3, 1, 17, 19.66, 51, -71])

ivory, light, sand, shade = "e6d6bc", "fff0d4", "cdb99f", "968777"
slate, iron, sash = metal("465167"), metal("393d47"), "b5a78e"


def opening(w, x, z, width, height, tint, depth):
    """Stilted head with clipped shoulders, recessed between the columns."""
    r = min(.28, width * .21)
    a, b, h = x-width/2, x+width/2, z+height
    w.panel(x, z, width, height-r, tint, depth)
    w.model.quad(w.pt(a,h-r,depth), w.pt(b,h-r,depth),
                 w.pt(b-r,h,depth), w.pt(a+r,h,depth), tint)


def bay(w, x, z, width, height, i, out=0):
    pane = room_window(("485463", "536274", "3b4955")[i%3], *w.pt(x,z))
    opening(w, x, z-.09, width+.34, height+.32, shade, out+.035)
    opening(w, x, z, width, height, pane, out+.075)
    if w.model.detail:
        w.panel(x,z+height*.47,width,.09,sash,out+.11)
        if width>1.4:
            w.panel(x,z,.045,height,sash,out+.12)
        for side in (-1,1):
            u = x+side*(width/2+.15)
            w.model.column(*w.xy(u,out+.17),z,.108,height-.18,light,7)
            w.box(u,z+height-.35,.32,.30,.22,sand,out+.17)
            w.box(u,z+height-.15,.39,.35,.1,light,out+.17)
        w.box(x,z+height+.26,width-.08,.22,.13,light,out+.12)
        w.box(x,z+height+.17,.26,.29,.28,ivory,out+.19)
        w.box(x,z-.16,width+.48,.3,.14,light,out+.15)


def cornice(w, z, span=None, center=None):
    span = span or w.length
    center = center or w.length/2
    w.box(center,z-.93,span,.49,.23,sand,.19)
    w.box(center,z-.37,span+.06,.97,.24,ivory,.37)
    w.box(center,z-.13,span+.1,1.08,.13,light,.39)
    if w.model.detail:
        n = round(span/.46)
        for j in range(n):
            w.box(center+span*((j+.5)/n-.5),z-.73,.155,.66,.36,ivory,.35)


def rail(w,x,z,length,d,h=.86):
    w.box(x,z+h,length,.074,.075,ivory,d)
    w.panel(x,z,length,.27,iron,d)
    if w.model.detail:
        n = round(length/.23)
        for i in range(n+1):
            u = x+length*(i/n-.5)
            w.panel(u,z,.04,h,iron,d+.025)


def balcony(w,z,points):
    m = w.model
    rim = [w.xy(x,d) for x,d in points]
    m.prism([w.xy(points[0][0]), *rim, w.xy(points[-1][0])],
            z-.31,z,sand,light,bottom=True)
    for a,b in zip(rim,rim[1:]):
        face = m.wall(a,b)
        rail(face,face.length/2,z,face.length,.015)


def storefront(w, bays):
    for i,(x,width) in enumerate(bays):
        opening(w,x,.39,width,5.35,shade,.04)
        opening(w,x,.52,width-.22,5.08,glass("354c53"),.08)
        if w.model.detail:
            for side in (-1,1):
                w.panel(x+side*(width/2-.29),.5,.045,4.96,sash,.12)
            w.box(x,.23,width,.3,.17,sand,.12)
    w.box(w.length/2,6.04,w.length,.58,.3,ivory,.22)
    w.box(w.length/2,6.35,w.length,.82,.18,light,.3)


def escape(w):
    m = w.model
    for i,(z,top) in enumerate([(6.7,12.6),(12.6,18),(18,23.6),(23.6,29)]):
        x = 6.45
        w.box(x,z,5.15,1.27,.145,shade,1)
        rail(w,x,z+.15,5.15,1.62,1.04)
        if m.detail:
            for end in (-1,1):
                w.box(x+end*2.53,z+.15,.06,1.26,1.04,sash,1)
        a,b = (8.59,5.06) if i%2==0 else (5.06,8.59)
        if i==3:
            a,b=5.06,6.55
        for d in (.94,1.49):
            m.beam(w.pt(a,z+.14,d),w.pt(b,top,d),.073,sand,4)
        if m.detail:
            for j in range(1,17):
                w.box(a+(b-a)*j/17,z+.12+(top-z)*j/17,.24,.59,.057,sash,1.21)


def roof(m, side, corner):
    ridge = [A,(14.73,-3.8564),(13.88,-.94),(9.73,2.09),(-14.7711,2.09)]
    m.prism(PLAN,23.5,29,slate,"b6aa96",roof=ridge)
    # West L-shaped lift housing and two low rooftop lights.
    house = [A,(-8.35,-3.8564),(-8.35,-.74),(-11.89,-.74),
             (-11.89,2.07),(-14.7711,2.07)]
    m.prism(house,28.94,31.7,metal("928c82"),"cac6ba")
    for x in (-5.3,2.1):
        m.box(x,-1.15,29,2.37,1.9,.32,shade)
        m.box(x,-1.15,29.32,2.1,1.62,.21,metal("685958"))
    for s in (6.56,12.68,18.8):
        side.box(s,23.5,2.75,1.98,3.73,ivory,-.94)
        side.arch(s,25.4,2.75,2.93,sand,.095,10)
        side.arch(s,25.51,2.4,2.6,light,.13,10)
        side.box(s,27,2.91,.45,.19,light,.09)
        bay(side,s,23.91,1.54,2.48,int(s),.15)
    for s in (3.94,21.42):
        m.beam(side.pt(s,23.5),side.pt(s,29.21,-2),.16,ivory,5)
        side.box(s,28.85,.45,.48,.65,ivory,-2)
        m.column(*side.xy(s,-2),29.5,.26,.73,iron,6,upper=.028)
    rail(side,12.68,29,17.42,-2.07,.65)

    # Oblique tower, clipped on the south party line.
    t = corner
    foot = [C,D,t.xy(6.38,-6.18),t.xy(1.43,-6.18),t.xy(0,-5.12)]
    m.prism(foot,23.5,29.22,ivory,cap="b1a695")
    for j in range(5):
        s = 1.13+1.03*j
        t.arch(s,24.24,.99,3.57,sand,.035,8)
        t.panel(s,24.04,.66,2.52,room_window("44515f",*t.pt(s,24.04)),.08)
        if m.detail:
            t.panel(s,25.21,.66,.072,sash,.1)
            t.box(s,26.6,.83,.24,.14,light,.14)
    for j in range(6):
        m.column(*t.xy(.615+j*1.03,.15),23.52,.115,3.83,light,6)
    cornice(t,29.22)
    for a,b in zip(foot[1:],foot[2:]+foot[:1]):
        edge=m.wall(a,b)
        edge.box(edge.length/2,28.89,edge.length,.36,.33,sand)
    rail(t,3.19,29.22,5.91,.14)
    for s in (.28,2.28,4.1,6.1):
        t.box(s,29.22,.42,.45,1.06,ivory,.12)
        m.column(*t.xy(s,.12),30.28,.27,.72,iron,6,upper=.03)

    base=[t.xy(.35,-.53),t.xy(6.04,-.53),t.xy(6.04,-5.99),t.xy(.35,-5.32)]
    cap=[t.xy(1.31,-2.33),t.xy(5.24,-2.18),t.xy(5.27,-4.54),t.xy(1.43,-4.72)]
    m.prism(base,29.22,36.99,slate,False,cap)
    for a,b in zip(base,cap):
        m.beam((*a,29.22),(*b,37),.132,light,5)
    t.box(3.3,36.96,4.33,2.77,.44,sand,-3.44)
    t.box(3.3,37.4,4.53,2.95,.2,light,-3.44)
    t.box(3.3,37.6,3.42,1.72,.065,slate,-3.44)
    rail(t,3.3,37.67,3.82,-2.26,.59)


def build(m):
    m.prism(PLAN,0,23.5,ivory,False)
    broad, corner, side = m.wall(B,C), m.wall(C,D), m.wall(D,E)
    storefront(broad,[(2.1,3.03)])
    storefront(corner,[(3.19,5.58)])
    storefront(side,[(2.35+4.44*j,3.99) for j in range(5)]+[(23.73,2.08)])
    side.panel(20.11,3,3.72,2.34,iron,.17)
    if m.detail:
        for j in range(11):
            side.panel(20.11,3.1+.2*j,3.72,.052,shade,.2)
    for w,x in [(corner,3.19),(side,23.73)]:
        w.box(x,0,2.25,.37,3.43,iron,.23)
        w.box(x,3.42,2.95,.74,.35,light,.39)
        for d in (-1,1):
            w.box(x+d*1.19,0,.22,.43,3.49,ivory,.28)
            w.panel(x+d*.52,.27,.92,2.65,glass("24303d"),.44)
    for w, piers in [(broad,[.32,3.89]),(corner,[.24,6.14]),(side,[.31,3.65,21.7,25.01])]:
        cornice(w,23.5)
        for z in (12.42,17.81):
            w.box(w.length/2,z-.19,w.length,.52,.26,sand,.18)
            w.box(w.length/2,z+.07,w.length,.69,.13,light,.23)
        for s in piers:
            for z,h in [(6.53,5.73),(12.62,4.99),(18.01,4.49)]:
                w.box(s,z,.53,.52,h,ivory,.16)
                w.box(s,z+h-.39,.74,.7,.36,sand,.23)
                if m.detail:
                    w.box(s,z+h-.12,.87,.75,.16,light,.24)
                    for j in range(4):
                        w.box(s,z+.42+.49*j,.59,.59,.1,light,.16)
    for i,(z,h) in enumerate([(7.14,4.37),(13.11,3.85),(18.51,3.21)]):
        bay(broad,2.1,z,2.21,h,i)
        for j,x in enumerate([1.97]+[4.93+2.58*k for k in range(7)]+[23.53]):
            bay(side,x,z,1.73 if j in (0,8) else 1.59,h,i+j)
            if m.detail and i<2:
                rail(side,x,z-.54,1.83,.32,.42)
        for j,(x,width) in enumerate([(1.41,.81),(3.19,1.53),(4.97,.81)]):
            depth=.92 if i==0 and j==1 else 0
            if depth:
                corner.box(x,6.56,2.21,depth,5.81,ivory,depth/2)
            bay(corner,x,z,width,h,i+j,depth)
    balcony(corner,6.61,[(.37,.49),(2.05,1.38),(4.33,1.38),(6.01,.49)])
    balcony(corner,12.71,[(.92,.39),(1.34,.94),(2.09,1.23),(4.29,1.23),(5.04,.94),(5.46,.39)])
    balcony(corner,18.13,[(.47,.44),(1.18,.49),(2.11,1),(4.27,1),(5.2,.49),(5.91,.44)])
    m.prism([side.xy(x,d) for x,d in [(10,0),(10,.48),(11.8,1),(13.6,1),(15.37,.48),(15.37,0)]],
            12.27,12.59,ivory,bottom=True)
    escape(side)
    roof(m,side,corner)
