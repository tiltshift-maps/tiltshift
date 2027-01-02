"""John Scott Boyd House. Positive y faces West 23rd."""
from art import brick, metal, glass, room_window

PLACE = dict(name="John Scott Boyd House (336 West 23rd Street)",
             at=[-74.0000374, 40.74564617], angle=-28.32, group="building",
             view=[0, 12, 11.7, 20.16, 67, -144], detail=65,
             replace=[[0, 0, 1.5, 1.5]])

F = 15.312
W = 7.516
stone, edge, cream = "76554a", "553d36", "f5e4c4"
iron = metal("373239")
deck = "aa9680"


def build(m):
    box = m.box
    # Each cross-section occupies a disjoint length of the lot.
    steps = [(-F, -8.4, 3.2), (-8.4, -4.85, 7.3), (-4.85, -2.67, 14.1),
             (-2.67, -1.1, 17.3), (-1.1, 12.26, 24.8), (12.26, F, 15.5)]
    for a,b,h in steps:
        box(0,(a+b)/2,0,W,b-a,h,brick("996457" if b<F else "b35440"),
            top="ded7c7" if h==24.8 else deck)
    # Western bulkhead, skylights and plant on the pale membrane.
    box(-2.44,5.58,24.8,2.63,6.38,2.19,brick("886057"))
    box(-2.42,5.58,26.99,2.67,6.6,.11,"e5e1d4")
    for x in (-3.67,3.67):
        box(x,5.58,24.8,.15,13.36,.22,"bcab98")
    for x in (-2.1,1.1):
        box(x,.62,24.8,1.34,1.36,.16,"968579")
        box(x,.62,24.96,1.17,1.18,.12,glass("768488"))
    for x,y in ((-2.2,10.37),(.5,9.77),(2.55,9.77),(2.55,7.85)):
        box(x,y,24.8,1.24,1.37,.22,iron)
        box(x,y,25.02,1.15,1.28,.86,metal("a4a39d"))
        if m.detail:
            m.column(x,y,25.88,.44,.08,iron,10)
            for i in range(4):
                box(x,y+.65,25.13+.15*i,1,.04,.06,"575454")

    def sash(x,y,z,w,h,front=True,hood=False):
        sign = 1 if front else -1
        pane = room_window("495664",x,y,z)
        assert w>.22 and h>.22
        def panel(width,height,base,color,d):
            m.wall((x+sign*width/2,y),(x-sign*width/2,y)).panel(
                width/2,base,width,height,color,d)
        panel(w+.12,h+.12,z-.06,edge,.03)
        panel(w,h,z,cream if hood else "c7b8a6",.065)
        panel(w-.18,h-.19,z+.095,pane,.10)
        panel(w-.16,.07,z+h*.48,cream if hood else iron,.14)
        if m.detail:
            panel(.04,h-.18,z+.09,cream if hood else iron,.17)
        if hood:
            box(x,y+.105,z-.13,w+.23,.3,.13,stone)
            box(x,y+.09,z+h,w+.25,.25,.26,stone)
            box(x,y+.16,z+h+.26,w+.52,.4,.13,edge)
            if m.detail:
                box(x,y+.18,z+h+.39,w+.62,.49,.075,stone)
                for side in (-1,1):
                    box(x+side*(w/2+.04),y+.05,z,.075,.18,h,"aa8070")

    def fence(x1,x2,y,z,h):
        span = x2-x1
        n = max(2,round(span/(.24 if m.detail else 1.15)))
        box((x1+x2)/2,y,z+h,span+.08,.085,.08,iron)
        for i in range(n+1):
            box(x1+span*i/n,y,z,.052,.06,h,iron)
        if m.detail:
            box((x1+x2)/2,y,z+.16,span+.1,.08,.055,iron)

    for a,b,h in steps[:4]:
        fence(-3.58,3.58,a+.14,h,.93)
        for x in (-3.58,3.58):
            box(x,(a+b)/2,h,.13,b-a,.94,"957769")
        for z in {3.2:[.38],7.3:[3.85],14.1:[7.85,11.13],17.3:[14.54]}[h]:
            for x in (-2.36,0,2.36):
                sash(x,a,z,1.54,2.15,False)
    for z in (17.8,21.25):
        for x in (-2.36,0,2.36):
            sash(x,-1.1,z,1.73,2.47,False)
            sash(x,12.26,z,1.48,2.35)
    fence(-3.54,3.54,14.88,15.5,.94)
    # Rusticated garden level and high parlor.
    wall = m.wall((W/2,F),(-W/2,F))
    wall.panel(W/2,0,W,3.1,stone,.02)
    if m.detail:
        for i in range(1,6):
            wall.panel(W/2,.51*i,W,.038,edge,.045)
    for x in (.05,2.57):
        sash(x,F,.24,1.16,2.03)
        sash(x,F,3.28,1.23,3.1,hood=True)
    box(1.48,F+.21,2.99,4.55,.53,.16,edge)
    fence(-.72,3.69,F+.4,3.15,.87)
    for z,h in ((8,2.32),(11.55,1.93)):
        for x in (-2.42,.05,2.57):
            sash(x,F,z,1.15,h,hood=True)

    # Bracketed cream entablature of the original street wall.
    for z,h,d in ((14.35,.13,.23),(14.48,.68,.16),(15.16,.16,.44),(15.32,.18,.59)):
        box(0,F+d/2-.025,z,W,d,h,"e7d4af")
    for i in range(6):
        x = -3.36+i*1.344
        box(x,F+.19,14.29,.24,.33,.87,cream)
        if m.detail:
            box(x,F+.28,14.9,.29,.43,.19,"f3ddba")
            box(x,F+.36,14.49,.12,.045,.32,"af906d")
            if i<5:
                box(x+.672,F+.15,14.59,.91,.055,.46,cream)

    # Arched transom, painted double leaf, moulded panels and globe lamps.
    x = -2.28
    s = W/2-x
    wall.arch(s,3,2.4,4.05,stone,.13)
    wall.arch(s,3,1.92,3.92,edge,.17)
    wall.arch(s,3,1.62,3.76,glass("332d2b"),.21)
    box(x,F+.14,6.98,2.58,.37,.21,edge)
    box(x,F+.18,7.19,2.78,.5,.12,stone)
    for side in (-1,1):
        t = s+side*.41
        wall.panel(t,3,.8,3.07,"c6251a",.25)
        wall.panel(t,3.78,.48,1.98,glass("3b3330"),.29)
        u = x+side*1.04
        box(u,F+.15,3,.24,.3,4,stone)
        box(u,F+.42,5.33,.1,.53,.13,iron)
        m.ellipsoid(u,F+.65,5.58,.18,.18,.2,"fff4d9",8,4)
        if m.detail:
            wall.panel(t,3.17,.52,.4,"901813",.3)
            wall.panel(t,3.23,.39,.28,"ba2719",.33)
            wall.panel(t-side*.29,3.92,.075,.29,"d0a554",.33)
            wall.panel(t,5.55,.5,.043,"b12b1e",.33)
    # Stoop, railings and garden fence. All posts land on their own tread.
    box(x,F+.53,0,2.27,1.06,3,stone)
    for i in range(15):
        y = F+1.18+i*.24
        h = 3-(i+1)*.1875
        box(x,y,0,2.27,.24,h,edge)
        if m.detail:
            box(x,y+.02,h-.06,2.35,.29,.07,stone)
        if m.detail or i%2==0:
            for side in (-1,1):
                box(x+side*1.02,y,h,.064,.064,1.03,iron)
    for u in (x-1.02,x+1.02):
        box(u,F+.71,3,.09,.09,1.04,iron)
        box(u,F+.87,3.97,.1,.48,.09,iron)
        m.beam((u,F+1.02,3.99),(u,F+4.59,1.20),.067,iron,6)
        box(u,F+4.54,0,.2,.2,1.2,iron)
        if m.detail:
            m.column(u,F+4.54,1.2,.16,.17,iron,8,.045)
    box(1.38,F+4.48,0,4.72,.22,.16,stone)
    fence(-.92,3.66,F+4.48,.16,1.04)
    # Low planting behind the ironwork, leaving the garden access open.
    box(.86,F+3.99,0,3.27,.68,.31,"746354")
    for i in range(7):
        m.ellipsoid(-.49+.45*i,F+4,.43,.29,.29,.28+.05*(i%3),
                    ("668343","79924d","506d45")[i%3],8 if m.detail else 5,4 if m.detail else 3)
