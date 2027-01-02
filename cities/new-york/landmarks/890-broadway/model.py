"""Joined Snook lofts. Local x follows East 19th toward Park Avenue South."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Lawrence A. Wien Center for Dance and Theater",
             at=[-73.98949491, 40.73854466], angle=-28.88, group="building",
             view=[-3, -2, 20, 19.02, 47, 73], detail=62,
             replace=[[0, 0, 4, 4]])

PLAN = [(-31.807, 13.771), (-22.986, -14.437), (27.698, -14.438),
        (27.702, 11.249), (25.612, 11.249), (25.609, 13.76)]
stone = "d2c1aa"
trim = "e7d8bf"
iron = metal("41625e")
black = metal("302e31")
copper = metal("659087")
shadow = "726560"
deck = "716963"


def facade(m, w, count):
    L = w.length
    step = (L-.76)/count
    broadway = count == 6
    # Iron shopfront, intermediate entablatures and the deep cornice.
    w.panel(L/2, 0, L, 6.04, black)
    for z, h, depth, paint in [
            (5.86,.34,.48,black), (6.2,.16,.56,stone),
            (15.89,.32,.45,stone), (16.21,.22,.65,trim),
            (34.42,.3,.44,stone), (34.72,.19,.57,trim),
            (38.91,1.24,.38,iron), (40.15,.42,1.38,iron),
            (40.57,.23,1.51,copper)]:
        w.box(L/2,z,L,depth+.08,h,paint,depth/2-.04)
    if m.detail:
        for z in (11.17,20.78,25.28,29.78):
            w.box(L/2,z,L,.26,.15,stone,.06)
        for z in (39.07,39.84,40.36):
            w.box(L/2,z,L,.66 if z<40 else 1.5,.1,copper,.26 if z<40 else .7)
        for i in range(count*6):
            w.box((i+.5)*L/(count*6),39.74,.23,.92,.41,iron,.76)
    for i in range(count+1):
        s = .38+i*step
        for z,h in [(6.36,9.53),(16.43,17.99)]:
            w.box(s,z,.72,.34,h,stone,.12)
            if m.detail:
                w.box(s,z,.76,.43,.43,trim,.15)
                w.box(s,z+h-.45,.76,.46,.27,stone,.16)
                w.box(s,z+h-.18,.93,.58,.18,trim,.21)
                for d in (-.21,0,.21):
                    w.panel(s+d,z+.52,.065,2.91,shadow,.31)
                    w.panel(s+d,z+h-3.41,.065,2.91,shadow,.31)
        w.panel(s,35.04,.47,3.75,iron,.08)
        if m.detail:
            w.panel(s,35.25,.19,3.32,copper,.11)
            w.box(s,36.65,.38,.17,.49,copper,.16)
        if i == count:
            continue
        c = s+step/2
        # One over one sash, paired about a slender brick mullion.
        span = step-.8
        pane = (span-.33)/2
        for floor,(z,h) in enumerate([(6.77,3.88),(11.78,3.62),(16.98,3.27),
                                       (21.48,3.27),(25.98,3.27),(30.48,3.39),(35.22,3.45)]):
            if m.detail:
                w.box(c,z-.17,span,.32,.17,trim,.09)
                w.panel(c,z+h,span,.21,stone,.065)
            for k in (-1,1):
                p = c+k*(pane+.33)/2
                color = ("455663","5b707b","394953","637987")[(i*3+floor+k)%4]
                w.panel(p,z,pane,h,room_window(color,*w.pt(p,z)),.09)
                if m.detail:
                    w.panel(p,z+h*.53,pane,.113,black,.14)
                    w.panel(p,z+h-.09,pane,.095,black,.14)
                    if (i*13+floor*3+k*2+count)%6 == 1 and floor<6:
                        w.box(p,z+h-.37,.71,.57,.4,"bdb7aa",.28)
                        w.panel(p,z+h-.30,.56,.24,shadow,.58)
        if broadway and i==3:
            w.box(c,0,step,.43,5.86,stone,.19)
            w.arch(c,.1,2.89,5.16,black,.45)
            w.panel(c,.15,2.46,3.24,glass("364349"),.48)
            w.box(c,3.41,3.12,.35,.23,trim,.48)
            w.box(c,.1,.1,.1,3.31,black,.49)
            for side in (-1,1):
                w.box(c+side*1.74,0,.41,.52,5.52,trim,.48)
            w.box(c,5.38,step,.76,.26,trim,.42)
        elif not broadway and 5<=i<=7:
            w.box(c,0,step-.05,.24,5.82,stone,.09)
            for d in (-.87,.87):
                w.panel(c+d,2.3,1.45,2.7,glass("46515a"),.25)
                w.panel(c+d,.36,1.45,.78,black,.25)
        else:
            service = not broadway and i>=8
            for k in range(3):
                p = c+(k-1)*(step-.24)/3
                paint = "544f4b" if service and k else glass("26343c")
                w.panel(p,.4,(step-.24)/3-.09,3.74,paint,.09)
                w.panel(p,4.27,(step-.24)/3-.09,1.36,glass("35414a"),.09)
            w.box(s,0,.28,.29,5.85,black,.15)


def marquee(m, broadway, side):
    # Follow both fronts and the chamfer with a single continuous fascia.
    L = broadway.length
    start = L-2.10*(L-.76)/6
    end = 1.37*(side.length-.76)/12

    def edge(depth, inset=0):
        return [broadway.xy(start+inset,depth), broadway.xy(L,depth),
                side.xy(0,depth), side.xy(end-inset,depth)]

    body = edge(1.56) + [side.xy(end), PLAN[1], broadway.xy(start)]
    m.prism(body,3.98,5.39,metal("494346"),bottom=True)
    # Embed the strips 4 cm into the face, stopping 6 cm short of each return.
    back = edge(1.52,.06)[::-1]
    for z,top,d,paint in [(3.94,4.06,1.66,black),
                          (4.09,4.165,1.62,"ae4143"), (5.32,5.40,1.62,"ae4143")]:
        m.prism(edge(d,.06)+back,z,top,paint,bottom=True)


def roof(m):
    for w in m.walls(PLAN):
        w.box(w.length/2,40.8,w.length,.25,.41,"a39688",-.14)
    # Survey roof steps, with weathered caps and vents.
    for x,y,a,b,h in [(8.6,6.5,12.66,9.65,45), (26.18,-9.65,2.97,3,43.7),
                      (16.34,-12.4,3,3.96,43.9),(-20.02,-.1,2.28,5,43.7)]:
        m.box(x,y,40.8,a,b,h-40.8,brick("94867b"),top="aaa092",bottom=False)
        if m.detail:
            m.box(x,y,h,a,b,.13,"bbb3a7")
            m.box(x,y,h+.13,1.5,1.23,.37,"827c75")
    # Raised glazing across the roof seam and smaller monitor lights.
    for x,y,a,b in [(-16.6,0,3.6,7),(-15,8,3,2.6),(-7,8,3,2.6),
                    (-10,-7,3,2.6),(-2,-7,3,2.6),(6,-7,3,2.6),(20,7,3,3)]:
        m.box(x,y,40.8,a,b,.78,shadow,top=glass("acc2c1" if b<4 else "566d79"),bottom=False)
        if m.detail:
            for j in range(1,6 if b>4 else 3):
                m.box(x,y-b/2+j*b/(6 if b>4 else 3),41.58,a,.085,.09,"dfd6c5")
    for x,y in [(16.8,.15),(20,1.4),(23.9,9.1)]:
        for dx in (-.74,.74):
            m.box(x+dx,y,40.8,.18,1.37,1.92,black)
        m.column(x,y,42.72,1.27,3.12,"95775c",12)
        m.column(x,y,45.84,1.41,.78,metal("766457"),12,0)
        if m.detail:
            for z in (42.91,44,45.54):
                m.column(x,y,z,1.31,.075,black,12,cap=False)
    for x,y in [(20,-6),(23,-5),(11,-8),(-6,1)]:
        m.box(x,y,40.8,2.35,3.35,1.51,"b1aca2",top=shadow)
        for d in (-.75,.75):
            m.column(x,y+d,42.31,.62,.13,metal("878987"),8)


def build(m):
    m.prism(PLAN,0,40.8,brick("ab9989"),deck)
    walls = list(m.walls(PLAN))
    facade(m,walls[0],6)
    facade(m,walls[1],12)
    marquee(m,walls[0],walls[1])
    p = PLAN[1]
    for z,top,d,paint in [(5.86,6.2,.48,black),(6.2,6.36,.56,stone),
                          (15.89,16.21,.45,stone),(16.21,16.43,.65,trim),
                          (34.42,34.72,.44,stone),(34.72,34.91,.57,trim),
                          (38.91,40.15,.38,iron),(40.15,40.57,1.38,iron),
                          (40.57,40.8,1.51,copper)]:
        a = walls[0].xy(walls[0].length,d)
        b = walls[1].xy(0,d)
        m.prism([a,(a[0]-.73*d*.299,b[1]),b,p],z,top,paint)
    # Flashing along the line of the two loft sections.
    m.box(-6.1,0,40.8,41.1,.31,.28,"9c8d7e")
    m.box(14.4,-7.1,40.8,.31,14.3,.28,"9c8d7e")
    north = walls[-1]
    for i in range(11):
        s = 1.7+2.66*i
        for z in (7,12,17,21.5,26,30.5,35):
            if m.detail:
                north.panel(s,z+1.34,1.36,.1,black,.09)
                north.box(s,z-.13,1.57,.27,.13,stone,.08)
            north.panel(s,z,1.36,2.72,room_window("4e606a",*north.pt(s,z)))
    roof(m)
