from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="59 Livingston Street", at=[-73.99199425, 40.69205064],
             angle=-19.92, group="building", replace=[[0, 0, 3, 3]],
             view=[-.7, -11, 11.8, 19.39, 43, 32], frame=405)

# Survey in the street frame, starting at the southwest corner.
PLAN = [(-15.01,-20.87),(13.58,-20.87),(13.58,-10.49),(6.98,-10.49),
        (6.98,-2.33),(13.58,-2.33),(13.58,4.53),(8.59,4.53),
        (8.59,10.11),(7.49,10.11),(7.49,12.83),(13.58,12.83),
        (13.58,20.75),(-3.63,20.75),(-3.63,21.86),(-15.62,21.86),
        (-15.62,10.83),(-2.37,10.83),(-2.37,-5.15),(.07,-5.15),
        (.07,-8.30),(-15.01,-8.30)]
RED = brick("a15a46")
BUFF = "ebd5b5"
SAND = "c5a786"
IRON = metal("9c3931")
DARK = "483e39"
ROOF = "605e5c"
SILLS = [1.37,5.12,8.49,11.86,15.23,18.6]


def shell(m):
    # Local relief for the surveyed western neighbor up to its roof only.
    lower = PLAN[:-1]+[(-14.59,-8.30),(-14.59,-19.12),(-15.01,-19.12)]
    m.prism(lower,0,16.1,RED,cap=False)
    m.prism(PLAN,16.1,21.23,RED,cap=ROOF)
    m.quad((-15.01,-19.12,16.1),(-15.01,-8.30,16.1),
           (-14.59,-8.30,16.1),(-14.59,-19.12,16.1),RED)
    # Open east light wells, rear range and garden elevations.
    counts = {2:3,3:3,4:3,6:2,7:2,9:1,10:3,12:8,14:5,16:6,17:7,19:1,20:7}
    for i,w in enumerate(m.walls(PLAN)):
        if not i:
            continue
        w.box(w.length/2,21.23,w.length,.26,.59,RED,-.13,top=SAND)
        n = counts.get(i,0)
        for j in range(n):
            x = (j+.5)*w.length/n
            width = min(1.15,w.length/n-.74)
            assert width > 0
            for k,z in enumerate(SILLS):
                tint = room_window("435363",*w.pt(x,z))
                w.panel(x,z,width,1.82,tint,.065)
                if m.detail:
                    w.panel(x,z-.105,width+.23,.105,SAND,.085)
                    w.panel(x,z+.94,width,.065,DARK,.104)
    # Two interlocking L-shaped lift and stair enclosures registered to plan.
    for ring,h in [
        ([(.07,-12.73),(2.34,-12.73),(2.34,-8.41),(4.35,-8.41),
          (4.35,-6.14),(2.34,-6.14),(2.34,-4.69),(.07,-4.69)],28.1),
        ([(-3.16,14.32),(1.56,14.32),(1.56,20.75),(-1.04,20.75),
          (-1.04,16.48),(-3.16,16.48)],27.9)]:
        m.prism(ring,21.23,h-.16,brick("875345"))
        m.prism(ring,h-.16,h,"a39683",cap="716e69")
        if m.detail:
            for w in m.walls(ring):
                if w.length>3:
                    w.panel(1.2,24.6,.95,1.15,DARK,.06)
                    for j in range(5):
                        w.panel(1.2,24.68+j*.21,.95,.06,"93877b",.095)
    for x,y in [(-10,-12),(-8,18),(5,6)]:
        m.box(x,y,21.23,1.6,1.2,.4,"766c60",top="9b9b94")
        if m.detail:
            m.box(x,y,21.63,1.34,.96,.09,glass("556370"))


def arch(m,w,x,z,r,rise,paint):
    n = 16 if m.detail else 8
    def p(i,d):
        t = pi*i/n
        return w.pt(x+(r+d)*cos(t),z+(rise+d)*sin(t),.245)
    for i in range(n):
        m.tri(w.pt(x,z,.245),p(i,0),p(i+1,0),paint)
        m.quad(p(i,0),p(i,.155),p(i+1,.155),p(i+1,0),BUFF)
        if m.detail and paint==SAND:
            m.wire(w.pt(x,z,.27),p(i,0),.024,BUFF)
    w.box(x,z+rise-.095,.22,.32,.36,BUFF,.18)


def escape(m,w,x):
    for k,z in enumerate(SILLS[1:]):
        deck = z-.31
        w.box(x,deck,3.65,1.21,.12,IRON,.57)
        for d in (-1.76,1.76):
            m.wire(w.pt(x+d,deck+1.03,0),w.pt(x+d,deck+1.03,1.14),.049,IRON)
            m.wire(w.pt(x+d,deck,.05),w.pt(x+d,deck+1.03,.05),.041,IRON)
            if m.detail:
                m.wire(w.pt(x+d,deck-.69),w.pt(x+d,deck,1.12),.05,IRON)
        for h in ([.32,1.03] if m.detail else [1.03]):
            m.wire(w.pt(x-1.76,deck+h,1.14),w.pt(x+1.76,deck+h,1.14),.046,IRON)
        count = 16 if m.detail else 4
        for j in range(count+1):
            s = x-1.76+3.52*j/count
            m.wire(w.pt(s,deck+.1,1.14),w.pt(s,deck+1.03,1.14),.026,IRON)
        if k:
            dx = 1.23*(-1 if x<0 else 1)*(-1)**k
            for out in (.41,1.02):
                m.wire(w.pt(x-dx,deck-3.37,out),w.pt(x+dx,deck,out),.085,IRON)
            if m.detail:
                for j in range(1,13):
                    s = x+dx*(2*j/13-1)
                    h = deck-3.37*(1-j/13)
                    m.wire(w.pt(s,h,.41),w.pt(s,h,1.02),.054,IRON)


def entrance(m,w):
    w.box(0,0,4.08,.22,4.23,SAND,.11)
    w.panel(0,.08,2.91,3.38,glass("30353a"),.26)
    for x in (-1.45,0,1.45):
        w.panel(x,.08,.103,3.38,BUFF,.30)
    w.panel(0,2.73,3,.11,BUFF,.31)
    for sign in (-1,1):
        m.column(*w.xy(1.84*sign,.39),0,.23,3.78,BUFF,10)
        w.box(1.84*sign,3.78,.63,.72,.31,BUFF,.35)
        w.box(2.18*sign,4.93,.32,.37,2.28,BUFF,.17)
        for out in (.48,3.16):
            m.column(*w.xy(1.92*sign,out),0,.057,3.19,DARK,6)
    # Curved canvas hood and front valance.
    def hood(j,d):
        u = j/6-1
        return w.pt(2.04*u,3.31+.71*(1-u*u),d)
    for j in range(12):
        m.quad(hood(j,3.26),hood(j+1,3.26),hood(j+1,.18),hood(j,.18),"865748")
        m.quad(w.pt(2.04*(j/6-1),3.04,3.26),w.pt(2.04*((j+1)/6-1),3.04,3.26),
               hood(j+1,3.26),hood(j,3.26),"754439")
    arch(m,w,0,7.18,2.06,.86,SAND)
    w.box(0,4.64,4.62,.7,.19,BUFF,.32)
    w.box(0,5.48,4.62,.27,.15,BUFF,.53)
    for j in range(15):
        m.column(*w.xy((j-7)*.30,.53),4.83,.073,.65,BUFF,5)


def build(m):
    shell(m)
    w = m.wall((-.715,-20.87),(.285,-20.87))
    w.box(0,0,28.59,.20,.68,SAND,.08)
    w.box(0,21.23,28.59,.41,1.87,RED,-.205,top=BUFF)
    for z,d,h,t in [(4.19,.42,.21,BUFF),(18.38,.32,.15,BUFF),
                    (20.72,.34,.22,BUFF),(21.12,.75,.25,DARK),(21.37,.84,.11,SAND)]:
        w.box(0,z,28.59,d,h,t,d/2-.04)
    for j in range(10):
        w.panel((j-4.5)*2.8,21.98,1.24,.58,DARK,.06)
    if m.detail:
        for j in range(65):
            w.box((j-32)*.435,20.94,.21,.56,.18,SAND,.25)
    entrance(m,w)
    for side in (-1,1):
        escape(m,w,side*6.42)
        for k,z in enumerate(SILLS):
            for center,offsets in [(11.45,(-1.49,0,1.49)),(6.42,(-.64,.64)),
                                   (2.36 if k!=1 else 1.76,(-.64,.64) if k!=1 else (-.69,1.53))]:
                group = side*center
                span = offsets[-1]-offsets[0]+1.31
                if k==0 and center<3:
                    offsets = (1.01,)
                    group = 3.37*side
                    span = 1.42
                if k in (0,5) or (k==3 and center<3):
                    w.panel(group,z-.14 if k else .68,span+.35,2.27 if k else 3.35,BUFF,.074)
                if k!=1 or center>3:
                    w.box(group,z-.13,span,.31,.13,BUFF,.11)
                if center>10 and k in range(1,5):
                    w.box(group,z+1.91,span,.28,.18,BUFF,.10)
                    w.box(group,z+1.90,.33,.34,.42,BUFF,.18)
                if k==3 and center<3:
                    arch(m,w,group,z+1.94,1.15,.93,RED)
                if center<3 and k in (3,5):
                    w.box(group,z-.27,2.86,.55,.14,SAND,.24)
                    for dx in (-1,1):
                        w.box(group+dx,z-.55,.20,.37,.28,BUFF,.16)
                for dx in offsets:
                    x = (center+dx)*side
                    if k==1 and center<3:
                        w.panel(x,z-.16,1.53,2.19,BUFF,.08)
                        if dx>0:
                            arch(m,w,x,z+1.94,.76,.65,SAND)
                    tint = room_window("405467",*w.pt(x,z))
                    w.panel(x,z,1.10,1.91,tint,.16)
                    if m.detail:
                        w.panel(x,z+.91,1.10,.072,DARK,.21)
                        for e in (-.58,.58):
                            w.panel(x+e,z,.06,1.91,DARK,.20)
                        if k==0:
                            w.panel(x,.78,1.02,.39,SAND,.16)
                        if (round(abs(x)*10)+k*3+side)%13==0:
                            w.box(x,z,.75,.48,.36,"c2bab0",.32)
                            w.panel(x,z+.06,.62,.22,"706c67",.58)
