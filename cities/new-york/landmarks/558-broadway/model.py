"""Through lot at 558 Broadway. Local positive Y runs to Crosby Street."""
from art import brick, metal, glass, room_window

A, B, C = -6.631, 1.35, 9.295
F, J, R = -35.664, -4.963, 25.491
PLAN = [(A,F),(B,F),(B,J),(C,J),(C,R),(A,R)]
PLACE = dict(name="Museum of Ice Cream — 558 Broadway", group="building",
             at=[-73.99759857,40.72367971], angle=-122.513,
             view=[-2.64,F,6.4,21.33,38,128], frame=380, detail=145,
             replace=[[0,0,1,1]],
             buildingCut=[[(B,J),(C,J),(C,J+.65),(B,J+.65)]])

pink, edge = metal("ee79aa"), metal("ffa6cc")
sand, cream = brick("dfbf91"), "f0d6ac"
iron, tin = metal("334748"), metal("899496")


def broadway(m, w):
    # Pink channel sections frame a side door and a three-light shop.
    w.panel(3.99,0,7.98,12.18,sand,.018)
    for i,(x,d) in enumerate([(1.04,1.08),(3.05,1.8),(4.9,1.8),(6.75,1.8)]):
        paint = room_window("526377" if i != 2 else "805f76",*w.pt(x,.1 if i == 3 else .35))
        w.panel(x,.1,d,4.97,paint,.06)
        w.box(x,2.49,d,.1,.09,pink,.1)
        w.box(x,0,d,.13,.11 if i in (0,2) else .39,pink,.115)
        if m.detail and i in (0,2):
            if i == 2:
                w.box(x,.11,.042,.07,2.38,iron,.09)
            for dx in ((-.11,.11) if i else (.41,)):
                w.box(x+dx,.88,.045,.16,.72,tin,.14)
    for x,d in [(.25,.49),(1.86,.55),(3.975,.05),(5.825,.05),(7.81,.32)]:
        w.box(x,0,d,.18,5.1,pink,.12)
        if m.detail and d>.1:
            for side in (-1,1):
                w.box(x+side*(d/2-.03),.04,.05,.23,5.03,edge,.31)
            w.box(x,2.48,d-.1,.2,.06,edge,.306)
    w.box(3.99,5.1,7.96,.22,.61,pink,.13)
    for z in (5.1,5.65):
        w.box(3.99,z,7.96,.25,.06,edge,.34)
    if m.detail:
        for x in (.05,.46,1.62,2.1,7.67,7.93):
            w.box(x,5.16,.04,.2,.49,edge,.33)
    # Recessed spandrel panels, black sill and unequal upper lights.
    for x in (1.68,3.99,6.30):
        for z,h in ((5.87,.67),(10.69,.96)):
            w.panel(x,z,1.96,h,brick("bf996f"),.044)
            if m.detail:
                w.panel(x,z+.05,1.89,h-.07,sand,.066)
                w.box(x,z+h,2.02,.17,.095,cream,.097)
    w.box(3.99,6.72,7.94,.32,.135,iron,.16)
    for i,(x,d) in enumerate(((1.64,1.75),(3.99,2.79),(6.34,1.75))):
        w.panel(x,6.86,d,3.48,room_window("788294",*w.pt(x,6.86)),.075)
        w.box(x,9.39,d,.11,.092,tin,.124)
    for x in (.72,2.55,5.43,7.26):
        w.box(x,6.855,.134,.165,3.5,tin,.119)
        if m.detail:
            w.panel(x,6.9,.055,3.42,"cdd2cc",.207)
    for x in (.32,7.66):
        w.box(x,6.88,.56,.19,5.41,sand,.107)
        w.box(x,12.29,.61,.31,.16,cream,.12)
        w.box(x,7.74,.09,.86,2.95,pink,.62)
        for z in (7.75,10.6):
            w.box(x,z,.11,1.09,.08,edge,.555)
    for z,d,h in ((11.86,.3,.18),(12.04,.42,.15)):
        w.box(3.99,z,6.78,d,h,cream,.13)


def crosby(m,w):
    # Six iron bays in two groups of three.
    for i in range(6):
        x=1.46+2.6*i
        w.panel(x,.24,2.25,4.92,iron,.04)
        w.panel(x,.4,2.06,4.5,glass("42565a"),.075)
        w.box(x,3.4,2.15,.13,.12,iron,.115)
        w.box(x,.34,.12,.12,4.64,iron,.12)
        w.panel(x,6.47,1.92,3.99,iron,.05)
        w.panel(x,6.61,1.68,3.7,room_window("64777a",*w.pt(x,6.61)),.082)
        w.box(x,6.31,2.14,.32,.16,"bca58c",.132)
        w.box(x,10.46,2.05,.22,.21,brick("914938"),.105)
        if m.detail:
            for dx in (-.42,0,.42):
                w.panel(x+dx,6.61,.055,3.7,iron,.115)
            for z in (7.48,8.44,9.39):
                w.panel(x,z,1.68,.072,iron,.14)
            for dx in (-.78,0,.78):
                w.box(x+dx,10.54,.23,.27,.27,"c68d69",.17)
    for i in range(7):
        x=.16+i*2.6
        w.box(x,0,.29,.24,5.36,iron,.145)
        for z in (0,4.95):
            w.box(x,z,.31,.36,.36,"435856",.20)
    for z,h,d in ((5.36,.36,.29),(5.72,.14,.48),(11.53,.28,.36),(11.81,.24,.57)):
        w.box(7.96,z,15.91,d,h,iron,d*.46)
    if m.detail:
        for i in range(24):
            w.box(.49+.65*i,11.19,.21,.36,.34,"804638",.15)


def build(m):
    m.prism(PLAN,0,12.19,brick("a56049"),cap="bcb9af")
    broadway(m,m.wall(PLAN[0],PLAN[1]))
    crosby(m,m.wall(PLAN[4],PLAN[5]))
    for x,y,d in ((A+.1,-5.09,61.12),(B-.1,-20.33,30.5),(C-.1,10.3,30.2)):
        m.box(x,y,12.19,.2,d,.32,"978b7b",top="ddd4bc")
    m.box(1.33,R-.13,12.19,15.49,.25,.36,"a07863",top="dfc6a4")
    # Mechanical bank and folded ducts clustered around the elbow.
    for x,y,w,d,h in [(-4,-2,2.6,4,1.45),(-.5,1,2.3,3,1.12),
                      (3.8,3,2.55,4.4,1.46),(5.15,10,2,3.5,1.15)]:
        m.box(x,y,12.19,w+.26,d+.26,.23,iron)
        m.box(x,y,12.42,w,d,h,tin,top="deddd5")
        for dy in (-d*.22,d*.22):
            m.column(x,y+dy,12.42+h,.69,.12,iron,12 if m.detail else 6)
            if m.detail:
                m.column(x,y+dy,12.54+h,.19,.055,tin,8)
                for dx in (-.39,.39):
                    m.box(x+dx,y+dy,12.54+h,.048,1.06,.035,tin)
    for x,y,w,d in [(-4,3.4,.97,6.8),(-1.94,7,5.09,.4),
                    (1.1,10,1,6.4),(2.7,13.6,4.2,.8)]:
        m.box(x,y,12.19,w,d,.64,"b1afaa",top="e6e1d6")
    if m.detail:
        for x,y in ((-2,-7),(-5,11),(2,21),(6,19),(-3,17)):
            m.column(x,y,12.19,.19,.68,tin,8)
            m.column(x,y,12.87,.29,.18,iron,8)
