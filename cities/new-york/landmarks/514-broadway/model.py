"""North half of the paired Broadway elevation and its wider Crosby wing."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

A, B = (-38.51, -1.86), (-38.72, -12.43)
C, D = (22.35, -12.43), (22.57, 18.46)
E, F = (-4.25, 18.45), (-4.25, 2.28)
G, H = (-1.42, 2.28), (-1.42, 18.451)
plan = [A, B, C, D, H, G, (-1.42, -1.83), (-4.93, -5.11),
        (-10.57, -5.11), (-13.05, -3.81), (-13.05, -1.86)]

PLACE = dict(name="514 Broadway / 66 Crosby Street", group="building",
             at=[-73.99859866, 40.72244349], angle=-31.92,
             view=[-35, -7, 15.5, 20.29, 46, 114], frame=340, replace=[[0, 0, 1, 1]],
             buildingCut=[[A, (-38.50, -2.65), (-13.05, -2.65), plan[-1]],
                          [(-13.05, -2.65), (-12.4, -2.65), (-12.4, -1.86), plan[-1]],
                          [E, (-4.25, 17.65), (22.56, 17.65), D]])

iron = metal("323337")
stone, shade = "e2cfb0", "ad9079"
roof = "60595a"


def escape(m, wall, center, width, levels):
    for i, z in enumerate(levels):
        wall.box(center, z, width, .98, .11, iron, .5)
        wall.box(center, z+1, width, .065, .065, iron, .96)
        count = round(width / (.24 if m.detail else 2.5))
        for j in range(count+1):
            wall.box(center-width/2+j*width/count, z+.1, .05, .06, .9, iron, .96)
        if m.detail:
            for side in (-1, 1):
                wall.box(center+side*width/2, z+1, .06, .95, .065, iron, .5)
        if i:
            run = min(3.5, width-.45)*(-1)**i
            for d in ((.25, .82) if m.detail else (.65,)):
                m.beam(wall.pt(center-run/2, levels[i-1], d),
                       wall.pt(center+run/2, z, d), .064, iron, 4)
            if m.detail:
                for j in range(1, 15):
                    wall.box(center+run*(j/15-.5), levels[i-1]+(z-levels[i-1])*j/15,
                             .26, .61, .046, iron, .54)


def broadway(m):
    w = m.wall(A, B)
    mid = w.length/2
    w.box(mid, 0, w.length, .14, 6.45, shade)
    for x, width in [(1, 1.32), (3.34, 2.68), (6, 2.14), (8.69, 2.83)]:
        w.panel(x, .15, width, 5.46, glass("40515a"), .11)
        if m.detail:
            w.box(x, 3.84, width, .12, .13, iron, .17)
            w.panel(x, .16, .085, 3.7, iron, .16)
    for x in (.19, 1.84, 4.82, 7.19, 10.35):
        w.box(x, 0, .29, .32, 5.7, iron if x<2 else stone, .19)
    w.box(6, 5, 8.32, .38, .79, stone, .24)
    w.box(mid, 6.25, w.length, .46, .22, shade, .21)
    w.box(mid, 25.52, w.length, .54, .26, stone, .23)
    w.box(mid, 30.12, w.length, .42, .54, shade, .16)
    w.box(mid, 30.61, w.length, .64, .16, stone, .24)
    for j in range(4):
        x = mid+(j-1.5)*2.52
        for i,(z,h) in enumerate([(6.72,4.25),(12.05,3.75),(16.96,3.54),
                                  (21.65,3.39),(26.12,1.97)]):
            pane = room_window("547283", *w.pt(x,z))
            w.panel(x,z,1.82,h,iron,.045)
            w.panel(x,z+.09,1.65,h-(.12 if i==4 else .15),pane,.095)
            w.box(x,z-.17,2,.32,.17,stone,.13)
            if m.detail:
                w.panel(x,z+h*.55,1.72,.095,iron,.145)
            if i<4:
                for side in (-1,1):
                    w.box(x+side*.974,z,.145,.19,h,stone,.08)
                    if m.detail:
                        for k in range(6):
                            w.panel(x+side*1.067,z+.18+k*.55,.1,.23,stone,.065)
                if i<3:
                    w.box(x,z+h,2,.21,.95,shade,.085)
                    if m.detail:
                        for side in (-1,1):
                            w.box(x+side*.55,z+h+.1,.83,.11,.7,stone,.22)
                            w.panel(x+side*.55,z+h+.2,.63,.49,shade,.296)
                        w.box(x,z+h+.17,.24,.26,.68,stone,.24)
                else:
                    w.box(x,25.02,2.14,.28,.28,stone,.12)
                    w.box(x,25.1,.47,.35,.46,stone,.17)
            else:
                for k in range(10):
                    def arch(t, radius, out):
                        return w.pt(x+radius*cos(t*pi/10),28.055+.74*radius*sin(t*pi/10),out)
                    m.tri(w.pt(x,28.055,.1),arch(k,.83,.1),arch(k+1,.83,.1),pane)
                    m.quad(arch(k,.83,.14),arch(k,.95,.14),
                           arch(k+1,.95,.14),arch(k+1,.83,.14),iron)
                w.box(x,28.71,.21,.29,1.5,stone,.12)
                w.box(x,29.98,.43,.44,.29,stone,.19)
                if m.detail:
                    w.box(x,28.82,2.5,.17,.08,shade,.06)
                    for side in (-1,1):
                        w.panel(x+side*.69,29.07,.12,.77,"703d36",.06)
    escape(m,w,mid,6.77,[6.47,11.83,16.74,21.43,25.94])


def crosby(m):
    w = m.wall(C,D)
    p = w.length/12
    mid = w.length/2
    w.box(mid,0,w.length,.2,5.95,"595658")
    for j in range(12):
        x = p*(j+.5)
        w.panel(x,.11,p-.3,5.38,glass("39454c") if j in (5,6,7) else "766f6b",.15)
        w.box(j*p+.14,0,.28,.38,5.85,iron,.21)
        if m.detail:
            w.box(j*p+.14,5.37,.48,.48,.31,"817975",.22)
            w.box(x,3.74,p-.22,.23,.15,iron,.22)
            if j==6:
                w.box(x,0,.11,.19,3.74,iron,.27)
                w.box(x,3.55,p-.35,.62,.14,"92887e",.4)
            elif j not in (5,7):
                for k in range(8):
                    w.panel(x,.4+k*.4,p-.38,.065,"554d4a",.21)
        for i,z in enumerate([6.57,12.07,17.02,21.59,26]):
            h = (4.26,3.75,3.46,3.26,2.96)[i]
            w.panel(x,z,1.54,h,iron,.05)
            w.panel(x,z+.1,1.35,h-.2,room_window("526c78",*w.pt(x,z)),.1)
            w.panel(x,z+h,1.77,.22,stone,.07)
            if m.detail:
                w.box(x,z-.12,1.73,.26,.12,shade,.12)
                w.panel(x,z+h*.55,1.4,.1,iron,.16)
    for z,d,h,t in [(5.81,.49,.24,iron),(29.36,.32,.26,shade),(29.98,.52,.45,"913f30"),
                    (30.42,.73,.25,stone)]:
        w.box(mid,z,w.length,d,h,t,d*.42)
    if m.detail:
        for j in range(64):
            w.box((j+.5)*w.length/64,29.61,.22,.34,.36,"b7694b",.21)
    for j in (3,9):
        escape(m,w,j*p,7.01,[6.28,11.8,16.75,21.33,25.73])


def build(m):
    m.prism(plan,0,30.2,brick("ae5741"),cap=roof)
    m.prism([E,F,G,H],0,6,brick("905545"),cap="86817b")
    broadway(m)
    crosby(m)
    for a,b in zip(plan[4:10],plan[5:11]):
        w = m.wall(a,b)
        count = round(w.length/2.72)
        for j in range(count):
            x = (j+.5)*w.length/count
            for z in (6.8,12.2,17.1,21.7,26):
                w.panel(x,z,1.38,2.91,room_window("465968",*w.pt(x,z)),.055)
                if m.detail:
                    w.panel(x,z+2.91,1.6,.18,shade,.075)
                    w.panel(x,z+1.5,1.4,.08,iron,.11)
        w.box(w.length/2,30.19,w.length,.23,.44,shade,-.12)
    for x,y,sx,sy,h in [(-16.54,-9,5.22,6.84,34.5),(20.19,.98,4.44,2.52,33.8)]:
        m.box(x,y,30.2,sx,sy,h-30.36,brick("855644"),bottom=False)
        m.box(x,y,h-.16,sx,sy,.16,"b1a9a0")
    for x,y,z in [(-16.54,-9,34.5),(12,15,30.2)]:
        if not m.detail:
            m.box(x,y,z,2,2,1.15,iron)
        else:
            for dx in (-1,1):
                for dy in (-1,1):
                    m.box(x+dx,y+dy,z,.16,.16,1.3,iron)
        m.column(x,y,z+1.1,1.67,3.48,"a07a58",14)
        m.column(x,y,z+4.58,1.78,.9,"785e4b",14,upper=.09)
        if m.detail:
            for dz in (1.28,2.1,3.75,4.43):
                m.column(x,y,z+dz,1.71,.085,iron,14,cap=False)
    for x,y in [(-26,-7),(-21,-4),(-31,-5),(6,9),(7,14),(13,-5),(15,-5),(18,-5),(5,-9)]:
        m.box(x,y,30.2,1.76,2.37,.73,"aba9a3",bottom=False)
        if m.detail:
            m.column(x,y,30.94,.61,.09,iron,8)
            m.column(x,y,31.03,.24,.07,"827d77",8)
