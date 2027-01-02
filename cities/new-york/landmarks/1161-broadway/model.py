"""The former Coleman House corner, with canted metal office bays."""
from art import brick, metal, glass, room_window, along
from math import sin, cos, tau

# Walk up Broadway from the acute corner and back through the two courts.
PLAN = [(7,-23.30),(12.61,17.31),(12.03,17.39),(-8.27,20.19),
        (-8.84,16.04),(-12.04,16.48),(-12.46,13.42),(-13.09,13.50),
        (-13.27,12.19),(-3,10.77),(-3.59,6.49),(-9.16,7.26),
        (-9.63,2.91),(-4.16,2.10),(-4.91,-3.39),(-12.53,-2.34),
        (-16.27,-9.10),(-16.83,-10.10)]

# Command 75 meets two parts of the rear wall. Follow its corners on the
# 5 mm mesh grid, leaving the street and the court window datums in PLAN.
SPUR = [(-9.255,6.36),(-9.060,6.315),(-9.410,2.875)]
RETURN = [(-11.940,-2.425),(-16.125,-10.005),(-16.625,-9.73),PLAN[-1]]
SHELL = PLAN[:12] + SPUR + PLAN[13:15] + RETURN

PLACE = dict(name="1165 Broadway", at=[-73.98905718,40.74489455],
             group="building", view=[4,-7,10,19.50,43,-32], frame=320, detail=52,
             replace=[[0,0,4,4]],
             buildingCut=[[PLAN[3],(-8.30,19.94),(12.1,17.12),PLAN[2]]])

STONE = "dbc9b1"
IRON = metal("403d40")
EDGE = metal("79716b")
SHOP = metal("28272a")
SAND = "b59c81"


def build(m):
    m.prism(SHELL,0,20.38,brick("c3ac96"),cap="c5bdb2")
    front = m.wall(PLAN[0], PLAN[1])
    side = m.wall(PLAN[-1], PLAN[0])
    # Continuous mitred bands around the corner.
    def band(z, h, d, tint, inner=-.04):
        def run(depth):
            return [side.xy(0,depth),front.xy(-1.462*depth,depth),
                    front.xy(front.length,depth)]
        m.prism(run(d)+run(inner)[::-1], z,z+h,tint,bottom=True)

    band(0,.37,.10,"554f49")
    band(3.72,1.05,.22,SHOP)
    band(4.77,.16,.41,IRON)
    band(19.94,.35,.19,STONE)
    band(20.29,.39,.72,SAND)
    band(20.68,.37,.84,STONE)
    if m.detail:
        band(3.65,.07,.28,EDGE)
        band(4.49,.10,.32,IRON,.18)
        band(19.79,.15,.24,SAND)
        band(20.59,.085,.79,STONE,.64)
        band(20.92,.09,.92,"f2dfbf",.77)
    for w,n,reverse in [(front,8,False),(side,4,True)]:
        L = w.length
        w.panel(L/2,4.93,L,15.01,brick("dfd1bd"),.025)
        step = (L-(5.4 if reverse else 2.9))/n
        start = 2.7 if reverse else 2.6
        for i in range(n):
            bay(m,w,start+(i+.5)*step,step*.726)
        for s in ([1.45,L-1.45] if reverse else [1.32]):
            for j in range(4):
                z = 5.14+3.61*j
                w.panel(s,z,1.29,2.87,IRON,.064)
                w.panel(s,z+.10,1.07,2.63,room_window("665d54",*w.pt(s,z)),.10)
                if m.detail:
                    w.panel(s,z+1.52,1.11,.09,EDGE,.14)
                    w.box(s,z-.05,1.48,.26,.13,SAND,.10)
                    w.box(s,z+2.85,1.50,.21,.14,STONE,.08)
        shopfront(m,w,6 if reverse else 9)
        for j in range(n+1):
            s = min(L-.49,start+j*step)
            if m.detail:
                for z,r,d,tint in [(19.1,.53,.14,SAND),(19.1,.37,.18,STONE),
                                   (19.1,.22,.22,"c6ad92"),(21,.34,.77,STONE)]:
                    for k in range(10):
                        def rim(a):
                            return w.pt(s+r*cos(a),z+r*sin(a),d)
                        m.tri(w.pt(s,z,d),rim(k*tau/10),rim((k+1)*tau/10),tint)
                for sign in (-1,1):
                    w.box(s+sign*.50,18.68,.16,.21,.60,STONE,.12)
                w.box(s,18.19,.22,.25,.59,SAND,.115)
            else:
                w.panel(s,18.62,.67,.89,SAND,.11)
        if m.detail:
            for j in range(n*4+2):
                w.box((j+.5)*L/(n*4+2),19.85,.34,.59,.44,"ceb99f",.34)
    roof(m,front)
    for i in (8,9,10,12,13,14):
        w=m.wall(PLAN[i],PLAN[i+1])
        for j in range(int(w.length/1.85)):
            s=(j+.5)*w.length/int(w.length/1.85)
            # Clear the fitted southwest corner but retain the room seed.
            center = s-.24 if i == 14 and j == 3 else s
            for floor in range(4):
                z=5.45+3.61*floor
                w.panel(center,z,.98,2.13,room_window("514d48",*w.pt(s,z)),.06)
                if m.detail:
                    w.panel(center,z+1,.99,.09,EDGE,.10)


def bay(m,w,s,width):
    a=width/2
    outline=[w.xy(s-a,.045),w.xy(s-a*.52,.385),
             w.xy(s+a*.52,.385),w.xy(s+a,.045)]
    m.prism(outline+[w.xy(s+a,-.035),w.xy(s-a,-.035)],
            4.91,19.12,IRON)
    for floor in range(4):
        z=5.10+floor*3.61
        pane=room_window(("696563","596164","68615b")[floor%3],*w.pt(s,z,.385))
        for j,(p,q) in enumerate(zip(outline,outline[1:])):
            f=m.wall(p,q)
            mid=f.length/2
            f.panel(mid,z,f.length-.16,2.82,pane,.055)
            if m.detail:
                for u in (.065,f.length-.065):
                    f.panel(u,z-.01,.074,2.89,EDGE,.09)
                if j!=1:
                    f.panel(mid,z+1.36,f.length-.11,.083,IRON,.10)
                f.box(mid,z-.09,f.length,.13,.11,EDGE,.05)
                if floor<3:
                    f.panel(mid,z+3,f.length-.13,.47,EDGE,.05)
                    f.panel(mid,z+3.07,f.length-.24,.33,"534d4a",.085)
                    f.panel(mid,z+2.87,f.length,.082,EDGE,.075)
    if m.detail:
        w.box(s,19.10,1.22,.31,.17,IRON,.14)
        w.box(s,19.24,.41,.41,.38,IRON,.18)
        for u in (-.38,.38):
            w.box(s+u,19.25,.24,.32,.21,EDGE,.14)


def shopfront(m,w,count):
    span=w.length/count
    for i in range(count):
        s=(i+.5)*span
        door=i in (1, count-2) or (count==9 and i==4)
        w.panel(s,.36,span-.10,3.4,SHOP,.045)
        w.panel(s,.43,span-.32,3.24,room_window("414d50",*w.pt(s,.43)),.09)
        w.box(s-span/2+.09,.34,.18,.32,3.38,SHOP,.11)
        w.panel(s,2.98,span-.24,.11,IRON,.14)
        if door:
            w.box(s,.05,1.77,.28,2.91,SHOP,.13)
            for sign in (-1,1):
                w.panel(s+sign*.398,.18,.718,2.63,glass("333e42"),.32)
                if m.detail:
                    w.panel(s+sign*.115,.98,.06,.76,"cdad77",.37)
        elif m.detail:
            w.panel(s,.42,.08,3.23,IRON,.14)


def roof(m,w):
    # Higher ends of the rear wing and long central service enclosure.
    north=[along(PLAN[1],PLAN[3],.43)]+PLAN[3:9]+[(2.50,10.02)]
    south=[along(PLAN[-1],PLAN[0],.167),along(PLAN[14],PLAN[15],.39)]+RETURN
    for ring in (north,south):
        m.prism(ring,20.38,21.90,"a89786",cap="e0d6c7")
    w.box(23.84,20.35,17.25,5.05,1.04,"b5a692",-11.87,top="d9cfc3")
    w.box(21,20.35,8,1.29,.69,"817d77",-8.51)
    for j in range(6):
        s=9.08+j*4.73
        w.box(s,20.35,2.48,2.24,.36,"81776c",-6.52)
        w.box(s,20.71,2.12,1.94,.18,glass("879096"),-6.52)
        if m.detail:
            for d in (-.68,0,.68):
                w.box(s+d,20.89,.08,1.96,.065,"b7b0a5",-6.52)
    for j in range(3):
        w.box(25.72,20.34,3.71,.79,.72,EDGE,-15.3-j*1.46)
        if m.detail:
            for i in range(5):
                m.column(*w.xy(24.32+i*.7,-15.3-j*1.46),21.06,.27,.08,IRON,8)
    for i in range(1, SHELL.index(RETURN[0])):
        f=m.wall(SHELL[i],SHELL[i+1])
        # Stop the coping short at acute joins with the higher party wall.
        start = .04 if SHELL[i] == SPUR[-1] else 0
        length = f.length - start - (.10 if SHELL[i+1] == RETURN[0] else 0)
        f.box(start+length/2,20.35,length,.17,.61,"ae9e89",-.10)
