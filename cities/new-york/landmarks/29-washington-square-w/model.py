"""Washington Square at Waverly. Local +x follows the park toward the corner."""
from art import ashlar, brick, glass, metal, room_window, lit

PLACE = dict(name="29 Washington Square West", at=[-73.99897748,40.73210127],
             group="building", angle=57.15667, replace=[[0,0,2,2]],
             view=[0,-1,30,18.86,63,-84])

L, R, F = -18.667, 18.424, -11.012
PLAN = [(L,F),(R,F),(R,12.54),(3.566,12.54),(3.566,10.145),
        (2.39,10.145),(2.39,8.565),(3.566,8.565),(3.566,5.489),
        (4.35,5.489),(4.35,2.26),(-10.933,2.26),(-10.933,16.372),(L,16.372)]
BUFF = brick("ad906e")
COURT = brick("99785e")
STONE = ashlar("ead8b8")
EDGE = "ccb694"
DARK = metal("372e2b")
DECK = "afa99d"
TILE = "a35940"


def pointed(m, w, s, z, width, height, paint, d):
    def p(x,y):
        return w.pt(s+x*width,z+y*height,d)
    m.quad(p(-.5,0),p(.5,0),p(.35,.53),p(-.35,.53),paint)
    m.tri(p(-.35,.53),p(.35,.53),p(0,1),paint)


def lobby(m,w):
    # Double portal with a glazed return in the right bay
    w.box(0,0,8.2,.24,6.89,STONE,.11)
    for x in (-2,2):
        w.panel(x,.05,2.65,3.19,"654338",.26)
        w.panel(x,.1 if x<0 else .91,2.16,2.9 if x<0 else 2.09,glass("3c3432"),.29)
        for t in ([-.36,.36] if x>0 else [0]):
            w.panel(x+t,.1,.085,2.92,DARK,.33)
        for j in (-1,0,1):
            s=x+j*.87
            w.panel(s,4.07,.73,1.69,glass("29303b"),.27)
            pointed(m,w,s,5.76,.73,.57,glass("29303b"),.27)
            if m.detail:
                pointed(m,w,s,5.76,.92,.76,EDGE,.25)
                w.panel(s,4.07,.045,1.75,DARK,.31)
    for x in (-3.74,-.38,.38,3.74):
        w.box(x,0,.47,.49,6.97,STONE,.27)
        if m.detail:
            for z in (.47,6.45):
                w.box(x,z,.66,.62,.26,EDGE,.29)
            m.wire(w.pt(x,6.48,.58),w.pt(x,3.74,3.12),.041,"393432")
    w.box(0,3.36,9.24,3.25,.38,DARK,1.62)
    if m.detail:
        w.box(0,3.72,9.4,3.34,.09,metal("635447"),1.66)
        for j in range(-8,9):
            w.panel(j*.51,3.42,.18,.09,lit("ffda92"),3.27)


def street(m,w,bays,front):
    mid=w.length/2
    w.box(mid,0,w.length,.19,.76,"b9ac96")
    for z,h,d,c in [(6.85,.18,.28,STONE),(9.91,.38,.52,"78634e"),
                    (19.42,.1,.18,EDGE),(31.82,.1,.18,EDGE),(44.22,.19,.28,EDGE),
                    (46.89,.31,.63,EDGE),(47.2,.4,.95,TILE)]:
        w.box(mid,z,w.length,d,h,c)
    if m.detail:
        for i in range(int(w.length/.74)):
            w.box(.44+.74*i,46.62,.21,.58,.27,STONE)
        w.box(mid,9.77,w.length,.38,.14,STONE)
    for end,sign in ((0,1),(w.length,-1)):
        w.panel(end+sign*.26,.76,.52,46.12,EDGE,.051)
        if m.detail:
            for k in range(42):
                w.panel(end+sign*.39,.84+k*1.1,.78,.51,STONE,.076)

    for i in range(15):
        z=1 if i==0 else 4.35+(i-1)*3.1
        h=2.34 if i==0 else 1.88
        for j,(s,b) in enumerate(bays):
            if front and i<2 and abs(s-mid)<4:
                continue
            arcade = (i==0 and b==1) or (i==10 and abs(s-mid)<4 and b==2)
            hood = i in (6,10,14) and b==1
            width={0:.62,1:1.1,2:2.37}[b]
            pane=room_window("405362" if (i+j)%3 else "526674",*w.pt(s,z))
            if arcade:
                w.panel(s,z-.16,width+.48,h+.79,STONE,.06)
            if arcade and b==2:
                for dx in (-.6,.6):
                    pointed(m,w,s+dx,z+h,1.16,.62,"926f50",.092)
                    if m.detail:
                        pointed(m,w,s+dx,z+h,.87,.45,"634936",.118)
                for dx in (-1.31,1.31):
                    w.box(s+dx,z,.16,.34,h+.55,EDGE,.11)
            elif hood or arcade:
                pointed(m,w,s,z+h,width+.13,.62,STONE if hood else EDGE,.09)
                if m.detail:
                    pointed(m,w,s,z+h,width-.13,.47,"977655",.11)
            if m.detail:
                w.panel(s,z-.05,width+.14,h+.12,DARK,.125)
                w.panel(s,z-.1,width+.26,.09,EDGE,.18)
            w.panel(s,z,width,h,pane,.15)
            if b==2:
                w.panel(s,z,.12,h,DARK,.18)
            if m.detail:
                w.panel(s,z+h*.54,width,.074,DARK,.2)
                if i>1 and (7*i+3*j)%13==0:
                    w.box(s,z-.03,.74,.56,.39,metal("948e84"),.22)
                    w.panel(s,z+.05,.6,.2,"474643",.52)
            if arcade and i==10:
                w.box(s,z-.29,2.93,.84,.36,EDGE,.34)
                for x in (-1,0,1):
                    w.box(s+x,z-.64,.27,.53,.35,STONE,.22)
                w.panel(s,z-.05,2.86,.31,STONE,.71)


def roofs(m):
    # CityGML penthouse, translated into the plan's registration
    ph = [(-6.45,-7.29),(15.72,-7.29),(15.72,.38),(13.6,.38),
          (13.6,3.98),(15.15,3.98),(15.15,8.84),(10.62,8.84),
          (10.62,7.99),(5.94,7.99),(5.94,6.67),(5.37,6.67),
          (5.37,1.88),(-.59,1.88),(-.59,-.29),(-6.48,-.29),
          (-6.48,-1.15),(-7.31,-1.79),(-7.31,-5.46),(-6.45,-6.38)]
    m.prism(ph,47.6,51.4,BUFF,DECK)
    for w in m.walls(ph):
        if w.length>3:
            w.row(round(w.length/2.3),48.16,2.37,1.38,
                  lambda j:room_window("435260",*w.pt(j*2,48.16)))
        w.box(w.length/2,51.16,w.length,.23,.27,EDGE)
    for x,y,a,b in [(-14.1,9.55,5.06,7.82),(-14.85,-4.41,4.1,5.6),(-11.64,-3.12,2.32,3.1)]:
        m.box(x,y,47.6,a,b,2.8,BUFF,top=DECK)
    m.box(9.4,5.46,51.4,4.05,3.62,3.4,COURT,top="80766b")
    for x in (7.1,11.8):
        m.box(x,4,51.4,.85,1.33,.73,metal("898781"))
    # Enclosed tower, paired tall openings, pyramidal tile crown
    x,y=-14.34,2.03
    tower=[(x-3.4,y-3.6),(x+3.4,y-3.6),(x+3.4,y+3.6),(x-3.4,y+3.6)]
    m.prism(tower,47.6,63.44,BUFF,False)
    for w in m.walls(tower):
        for s in (w.length/2-1.19,w.length/2+1.19):
            w.panel(s,56.89,1.92,4.55,EDGE)
            w.arch(s,57.13,1.56,4.14,glass("393536"),.08,6)
            if m.detail:
                for k in range(7):
                    w.panel(s,57.44+k*.43,1.54,.109,"695447",.13)
    for z in (55.88,62.95):
        m.box(x,y,z,7.12,7.52,.36,EDGE)
    base=[(x-3.65,y-3.85),(x+3.65,y-3.85),(x+3.65,y+3.85),(x-3.65,y+3.85)]
    m.prism(base,63.36,63.59,TILE,False,bottom=True)
    for a,b in zip(base,base[1:]+base[:1]):
        m.tri((*a,63.59),(*b,63.59),(x,y,66.8),TILE)
        if m.detail:
            m.wire((*a,63.59),(x+(a[0]-x)*.025,y+(a[1]-y)*.025,66.72),.07,"ce7751")


def build(m):
    m.prism(PLAN,0,47.6,BUFF,"8e7666")
    # Bridge the registration seam only opposite the existing party wall
    for a,b,h in [(F,-8.54,19.1),(-8.54,8.69,21.69),(8.69,16.372,5)]:
        m.box((-19.36+L)/2,(a+b)/2,0,L+19.36,b-a,h,COURT)
    front,side,*rear=m.walls(PLAN)
    # Single windows in threes between paired lights
    half=[(1.92,2),(5.32,2),(8.43,2),(10.75,1),(12.41,1),(14.07,1),(16.44,2)]
    street(m,front,[(front.length/2+t*x,b) for t in (-1,1) for x,b in half],True)
    street(m,side,[(1.99,2),(4.53,0),(6.59,1),(8.36,1),(11.55,2),
                   (14.62,1),(16.4,1),(18.66,0),(21.29,2)],False)
    lobby(m,m.wall((-.121,F),(.879,F)))
    for j,w in enumerate(rear):
        w.box(w.length/2,47.49,w.length,.16,.26,"886346")
        if w.length<3:
            continue
        n=round(w.length/2.52)
        for i in range(15):
            z=1 if i==0 else 4.35+(i-1)*3.1
            for k in range(n):
                s=(k+.5)*w.length/n
                if j==len(rear)-1 and (z<22 or k%4!=1):
                    continue
                w.panel(s,z,1.17,1.78,room_window("485159",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z+.89,1.17,.075,DARK,.062)
                    w.panel(s,z-.14,1.37,.14,"87684f",.07)
    roofs(m)
