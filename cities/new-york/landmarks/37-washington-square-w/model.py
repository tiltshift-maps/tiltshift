"""Park frontage runs toward local north, West Fourth toward local east."""
from art import brick, glass, metal, room_window, rectangle

PLACE = dict(name="37 Washington Square West", group="building",
             at=[-73.99967238, 40.73131663], angle=-32.819823,
             view=[2, -1, 29, 18.9, 63, -12],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(x, y) for x, y in ((a, b), (c, b), (c, d), (a, d))]
                          for a, b, c, d in [(2.723, 11.91, 12.798, 12.655),
                                             (-15.823, 11.91, -7.417, 12.655),
                                             (-14.766, 2.797, -14.11, 2.96)]])

PLAN = [(-11.443,-12.063), (12.802,-12.063), (12.799,12.655),
        (2.722,12.655), (2.722,7.857), (-5.961,7.857), (-7.416,9.226),
        (-7.416,12.655), (-15.824,12.655), (-15.823,4.433),
        (-14.766,4.433), (-14.766,2.797), (-13.781,2.797),
        (-13.782,4.433), (-11.445,4.433)]
PENT = [(-11.443,-8.9), (4.27,-8.9), (4.27,-7.2), (9.7,-7.2),
        (9.7,8.69), (3.93,8.69), (3.93,6.97), (-3.8,6.97),
        (-3.8,5.33), (-7.416,5.33)] + PLAN[7:]
CLAY = brick("a7634d")
IVORY = "efe1c7"
GOLD = "eabb68"
GREEN = "398883"
BLUE = "345482"
IRON = metal("323137")
ROOF = "afa49a"


def sash(m, w, x, z, width=1, h=1.78, ac=False):
    pane = room_window("42576a", *w.pt(x,z))
    w.panel(x,z,width,h,pane,.066)
    if m.detail:
        w.panel(x,z-.085,width+.14,.1,"d0bda5",.09)
        w.panel(x,z+h*.49,width,.085,IRON,.11)
        if width > 1.25:
            w.panel(x,z,.095,h,IRON,.13)
        if ac:
            w.box(x+.12,z,.62,.46,.39,"b4aaa0",.19)
            w.panel(x+.12,z+.06,.52,.27,"565251",.44)


def balcony(m, w, x, z, span, n, low):
    rim, trim = (GOLD,GREEN) if low else (IVORY,"bda88b")
    w.box(x,z-.17,span+.14,.81,.19,trim,.32)
    w.box(x,z,span,.18,.63,rim,.65)
    if m.detail:
        w.box(x,z+.61,span+.1,.26,.09,trim,.65)
        for i in range(n):
            s = x+span*((i+.5)/n-.5)
            w.panel(s,z+.09,span/n-.17,.42,BLUE if low else "897969",.78)
            w.panel(s,z+.12,.12,.36,rim,.82)
            w.box(s,z-.45,.21,.52,.29,rim,.23)


def arcade(m, w, count, z, pitch, low=True, x=None):
    if x is None:
        x = w.length/2
    span = pitch*count
    color = GOLD if low else IVORY
    balcony(m,w,x,z,span+.22,count,low)
    if low:
        w.box(x,z+3.54,span+.35,.43,.18,GREEN,.12)
    for i in range(count):
        s = x+pitch*(i-(count-1)/2)
        if low and (count != 7 or i != 3):
            sash(m,w,s,z+.49,pitch-.32,2.02)
        top = z+(2.42 if low else 4.78)
        w.arch(s,top,pitch,.26+pitch/2,color,.19,6)
        if m.detail:
            w.arch(s,top+.015,pitch-.29,.13+pitch/2,BLUE if low else "ac9681",.23,6)
            if not low:
                w.panel(s,z+2.12,pitch-.21,.84,IVORY,.19)
    for i in range(count+1):
        s = x+pitch*(i-count/2)
        if low:
            w.panel(s,z,.23,3.6,GOLD,.16)
            if m.detail:
                w.panel(s,z+.3,.105,3.1,BLUE,.2)


def streets(m, front, side):
    for w in (front,side):
        mid = w.length/2
        w.box(mid,45.23,w.length+.32,.61,.29,IVORY,.17)
        w.box(mid,46.27,w.length+.24,.43,.23,IVORY,.12)
        for z in (6.22,6.98,36.88):
            w.panel(mid,z,w.length,.19,GREEN if z<10 else IVORY,.13)
        if m.detail:
            for i in range(39):
                s = (i+.5)*w.length/39
                w.box(s,44.88,.23,.38,.36,IVORY,.13)
                w.panel(s,45.52,.19,.74,"754636",.08)
            w.panel(mid,0,w.length,.59,"baa390",.055)
    for floor in range(16):
        z = .82+2.79*floor+(0.66 if floor else 0)
        for s,width in [(2,1.35),(4.68,.95),(6.15,.95),(9.3,2.08),
                        (12.38,.98),(14,.98),(17.08,2.08),(20.02,.96),
                        (21.51,.96),(23.14,1.25)]:
            if (floor==2 and s in (2,23.14)) or (floor==0 and s in (20.02,21.51)):
                continue
            sash(m,side,s,z,width,1.78,(floor*7+int(s*4))%13==2)
        for offset in (-1,1):
            for d,width in [(10.35,.98),(8.99,.98),(6.26,1.94),
                            (4.04,.96),(2.73,.96),(1.42,.96)]:
                if (floor==2 and (d>8 or d<5)) or (floor==0 and d<5):
                    continue
                sash(m,front,front.length/2+offset*d,z,width,1.78,
                     (floor*5+round(d*10)+offset)%11==0)
    for s in (2,23.14):
        arcade(m,side,1,6.35,1.83,x=s)
        balcony(m,side,s,37.04,2.35,4,False)
    for s in (2.69,front.length-2.69):
        arcade(m,front,2,6.35,1.39,x=s)
        balcony(m,front,s,37.04,3,4,False)
    for w,s in [(front,2.69),(side,23.14)]:
        balcony(m,w,s,23.12,2.85 if w is front else 2.05,4,False)
    arcade(m,front,7,6.35,1.36)
    arcade(m,front,7,37.04,1.36,False)
    c = front.length/2
    front.box(c,45.53,2.2,.46,2.08,IVORY,.16)
    m.prism(rectangle(12.96,.296,.5,2.48),47.6,49.18,IVORY,
            roof=rectangle(12.96,.296,.5,.12))
    if m.detail:
        for dx in (-5.1,-1.28,1.28,5.1):
            m.column(12.89,.296+dx,46.5,.17,.65,IVORY,5,upper=.03)
        for i in range(7):
            front.panel(c+(i-3)*1.36,45.63,1.1,.48,IVORY,.26)
    front.arch(c,46.44,.78,1.35,"988875",.44)
    # Suspended bronze marquee and asymmetric double surround
    front.panel(c,.52,9.7,3.13,IVORY,.09)
    for s in (c-2.32,c+2.32):
        front.panel(s,.05,2.6,2.94,"baa88d",.14)
        front.panel(s,.06,2.27,2.66,glass("302829"),.18)
        front.panel(s,.08,.1,2.6,IRON,.22)
    front.box(c,3.59,10.63,3.85,.36,metal("684330"),1.86,top="443b38")
    front.box(c,3.86,10.75,3.91,.1,"ad774b",1.86)
    for w,s in ((front,20.12),(side,20.78)):
        w.arch(s,0,1.53,3.14,IVORY,.17)
        w.arch(s,0,1.19,2.94,IRON,.21)
    if m.detail:
        for i in (-1,0,1):
            s = c+i*4.63
            m.beam(front.pt(s,6.19,.12),front.pt(s,3.96,3.75),.05,IRON)
            front.box(s,1.84,.28,.38,.82,metal("ba8244"),.26)


def crown(m):
    m.prism(PENT,46.5,49.8,CLAY,ROOF)
    # Raised perimeter on the two exposed roof walks
    for a,b in [((-11.44,-11.95),(12.69,-11.95)),((12.69,-11.95),(12.69,12.54)),
                ((12.69,12.54),(2.84,12.54)), ((2.84,12.54),(2.84,8.72)),
                ((-11.32,-8.93),(-11.32,-11.95))]:
        edge = m.wall(a,b)
        edge.box(edge.length/2,46.5,edge.length,.21,.39,CLAY,top=IVORY)
    for i in (0,2,3,4,6):
        w = m.wall(PENT[i],PENT[i+1])
        n = round(w.length/2.4)
        for j in range(n):
            sash(m,w,(j+.5)*w.length/n,47.18,1.34)
        w.box(w.length/2,49.51,w.length,.39,.29,IVORY)
    tower = rectangle(1.42,.67,7.04,10.04)
    m.prism(tower,49.8,61.91,CLAY,False)
    for i,a in enumerate(tower):
        w = m.wall(a,tower[(i+1)%4])
        n = 5 if i%2 else 3
        for j in range(n):
            s = w.length/2+1.71*(j-(n-1)/2)
            w.arch(s,53.4,1.49,7.4,"733c30",.07,7)
            w.arch(s,53.4,1.25,7.22,"261f22",.12,7)
        w.box(w.length/2,61.55,w.length+.33,.41,.38,IVORY)
    m.prism(rectangle(1.42,.67,7.54,10.54),61.91,64.335,"ad4c37",
            roof=rectangle(1.42,.67,.19,3.06))
    m.box(6.76,2.2,49.8,3.4,6.9,3.66,CLAY,top="67544a")
    m.box(6.76,2.2,53.46,3.56,7.02,.16,"766760")
    if m.detail:
        for y in (.2,2.2,4.2):
            m.box(8.48,y,50.3,.12,1.67,2.54,"493d37")
            for j in range(6):
                m.box(8.56,y,50.48+j*.39,.12,1.66,.08,"977365")
    m.box(-4.86,-6.66,49.8,1.34,1.46,4.95,CLAY)
    m.box(-4.86,-6.66,54.75,1.54,1.64,.19,"704c40")
    for y in (-5,-1.4,2.6,8.1):
        m.box(-9.05,y,49.8,2.12,2.64,.9,"837d77",top="cac4b7")
        if m.detail:
            m.column(-9.05,y,50.7,.69,.16,"555352",10)


def build(m):
    m.prism(PLAN,0,46.5,CLAY,"cdc1b2")
    walls = m.walls(PLAN)
    streets(m,walls[1],walls[0])
    for i,n,start in [(2,4,10),(3,2,1),(4,4,1),(6,1,2),(7,3,2),
                      (8,3,1),(14,6,0)]:
        w = walls[i]
        for floor in range(start,16):
            for j in range(n):
                sash(m,w,(j+.5)*w.length/n,1.48+floor*2.79,1.17)
    crown(m)
