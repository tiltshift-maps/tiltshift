"""Joseph Dunn's southern market house on Washington, lot 33."""
from art import brick, glass, metal, window

SW = (-12.1651, -2.5710)
NW = (-11.8433, 2.4032)
SE = (11.9878, -2.4093)
NE = (11.9542, 2.6032)
# The generated row starts almost a metre too far south.
PLACE = dict(name="823 Washington Street", at=[-74.00775036, 40.739734],
             angle=0, group="building", view=[-9, 0, 4.8, 21.35, 54, 101],
             detail=52, replace=[[0, 0, 1, 1]],
             buildingCut=[[(-11.90, 1.42), (11.96, 1.62), NE, NW]])

iron = metal("423b39")
edge = metal("79665a")
sash = metal("292d32")
lead = metal("63696a")
wall = brick("a35a44")


def shop(m, f):
    c = f.length / 2
    f.panel(c, 0, f.length, 3.96, sash)
    for i in (-1, 0, 1):
        s = c + 1.59*i
        pane = window("728789") if i == 0 else glass("57727a")
        f.panel(s, .18, 1.36, 3.48, pane, .075)
        f.box(s, 2.57, 1.4, .09, .075, sash, .11)
        if i == 0:
            f.box(s-.22, .14, .064, .1, 2.45, iron, .13)
            if m.detail:
                f.box(s-.10, .88, .032, .055, .55, metal("b59872"), .22)
                f.box(s, .02, 1.45, .38, .065, "b2a79a", .17)
    for i in range(4):
        s = c + (i-1.5)*1.59
        f.box(s, 0, .21, .21, 3.87, iron, .12)
        if m.detail:
            for z,h in [(0,.19),(.93,.18),(3.38,.18),(3.67,.11)]:
                f.box(s, z, .23, .26, h, edge, .13)
            for d in (-.064, 0, .064):
                for z,h in [(.22,.68),(1.16,2.17)]:
                    f.panel(s+d,z,.024,h,edge,.242)
            for z in (1.02,3.47):
                m.beam(f.pt(s,z,.26),f.pt(s,z,.3),.052,iron,8)


def marquee(m, f):
    # Eaves end at the lateral boundaries, including on the skew front.
    c = f.length/2
    f.box(c-.075, 3.99, f.length-.16, 2.66, .11, lead, 1.32,
          top=metal("9ca9a6"))
    f.box(c-.17, 3.81, f.length-.07, .14, .31, sash, 2.62)
    f.box(c-.17, 4.09, f.length-.07, .18, .05, lead, 2.62)
    for i in range(5):
        s = .14+i*1.14
        f.box(s, 3.79, .095, 2.53, .2, iron, 1.32)
        if i in (0,4):
            m.beam(f.pt(s,4.12,2.54), f.pt(s,6.95,.04), .032, sash)
            f.box(s,6.82,.15,.12,.26,iron,.06)
    f.box(c, 2.93, .09, 1.26, .54, iron, 1.35)
    if m.detail:
        for d in (.94,1.76):
            f.box(c,3.46,.035,.035,.52,edge,d)
        for i in range(18):
            f.box(.09+.258*i,4.10,.029,2.48,.029,"828f90",1.32)


def upper(m, f):
    c = f.length/2
    for i in (-1,0,1):
        s = c+1.49*i
        pane = window("74868a") if i == -1 else glass("465d69")
        f.panel(s,4.74,.98,2.29,iron,.035)
        f.panel(s,4.83,.81,2.09,pane,.063)
        f.box(s,5.84,.87,.08,.075,sash,.09)
        f.box(s,4.64,1.11,.27,.13,"bc9a7a",.085)
        f.box(s,7.01,1.16,.22,.19,"b08565",.065)
        if m.detail:
            f.panel(s,4.83,.036,2.09,sash,.12)
            for z in (5.35,6.4):
                f.panel(s,z,.82,.034,sash,.12)
            f.box(s,7.19,1.21,.25,.052,"d2b398",.095)
    for z,h,d,t in [(7.57,.095,.18,edge),(7.68,.44,.14,iron),
                    (8.12,.15,.31,lead),(8.27,.19,.44,iron)]:
        f.box(c,z,f.length-.04,d,h,t,d*.46)
    if m.detail:
        for i in range(17):
            f.box(.24+.28*i,7.91,.105,.17,.21,edge,.15)


def build(m):
    # Preserve both corners of the low back shop and its roof break.
    a,b = (6.56,-2.4456),(6.52,2.5575)
    m.prism([SW,SE,NE,NW],0,4.1,wall,cap=False)
    m.cap([a,SE,NE,b],4.1,"bbb9ad")
    m.prism([SW,a,b,NW],4.1,8.1,wall,"dad6c9")
    f = m.wall(NW,SW)
    shop(m,f)
    marquee(m,f)
    upper(m,f)
    for p,q in [(SW,a),(a,b),(b,NW)]:
        w = m.wall(p,q)
        w.box(w.length/2,8.1,w.length,.15,.2,"988379",-.08)
        w.box(w.length/2,8.3,w.length,.18,.06,lead,-.09)
    for x in (-6.4,-.85):
        m.box(x,.38,8.1,1.74,2.12,.18,lead)
        m.box(x,.38,8.28,1.54,1.93,.07,glass("647b81"))
        if m.detail:
            for dx in (-.26,.26):
                m.box(x+dx,.38,8.35,.04,1.96,.045,lead)
            m.box(x,.38,8.35,1.55,.05,.045,lead)
    for x in (4.5,5.34):
        m.column(x,-1.38,8.1,.12,.27,lead,8)
        m.column(x,-1.38,8.37,.17,.065,iron,8)
    back = m.wall(a,b)
    for s in (1.32,3.68):
        back.panel(s,5.02,1.1,1.81,iron)
        back.panel(s,5.11,.93,1.62,glass("53636a"),.07)
        back.box(s,5.9,1,.08,.08,sash,.08)
    m.box(8.4,-.8,4.1,1.44,1.18,.67,"939791")
    m.column(8.4,-.8,4.77,.45,.085,iron,12)
    if m.detail:
        for i in range(6):
            m.box(8.4,-1.4,4.19+i*.083,1.24,.055,.032,lead)
