"""Brooklyn Heights brownstone. The street is at positive local Y."""
from math import cos, sin, pi
from art import glass, metal, brick, room_window

PLACE = dict(name="126 Pierrepont Street", at=[-73.99256604, 40.69488844],
             angle=-19.78, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 6, 8.3, 20.43, 40, 165], frame=350, detail=54)

# Retain the short surveyed front return above the recessed generated neighbor.
F = 8.95
B = -8.95
plan = [(-3.42,B),(3.88,B),(3.87,8.325),(3.87,F),(-3.88,F),
        (-3.88,8.13),(-3.44,8.13),(-3.42,-7.81)]
stone, edge, shade = "ad7960", "c28f73", "855843"
iron, sash, slate = metal("343438"), "312c2c", "716c67"


def build(m):
    def block(x,y,z,w,d,h,color):
        assert min(w,d,h)>0
        m.box(x,y,z,w,d,h,color)

    m.prism(plan,-.35,17.25,brick("b4937e"),"c4bcb0")
    # Smooth dressed street skin wraps the projecting west corner.
    block(0,F,0,7.72,.06,17.22,stone)
    for z,d,h,color in [(1.83,.25,.14,shade),(1.97,.36,.1,edge),
                        (15.99,.26,.14,shade),(16.13,.38,.14,edge),
                        (16.27,.32,.48,stone),(16.75,.79,.14,shade),
                        (16.89,1.02,.18,edge),(17.07,1.16,.18,"91654e")]:
        block(0,F,z,7.71,d,h,color)
    for i in range(10):
        x=-3.51+.78*i
        block(x,F+.23,16.27,.19,.22,.48,shade)
        if m.detail:
            block(x,F+.31,16.52,.23,.18,.21,edge)

    def opening(x,z,w,h,side):
        front = side==1
        y = F if front else B
        def trim(dx,dz,width,height,depth,tint):
            block(x+dx,y+side*depth/2,z+dz,width,depth,height,tint)
        pane = room_window("526169" if front else "57656b",x,y,z)
        assert w>.2 and h>.2
        if front:
            trim(0,-.12,w+.34,h+.27,.10,edge)
        trim(0,-.05,w+.14,h+.12,.14,sash)
        trim(0,0,w,h,.17,pane)
        trim(0,h*.51,w,.075,.21,sash)
        trim(0,-.17,w+.44,.12,.29,edge if front else "dac2a7")
        if m.detail:
            if front and z>5:
                trim(0,-.26,w+.33,.09,.24,shade)
                for dx in (-w/2,w/2):
                    trim(dx,-.39,.17,.13,.20,stone)
            if not front:
                trim(0,0,.06,h,.20,sash)
            if front and z<1:
                for i in range(-3,4):
                    trim(i*.15,0,.04,h,.24,iron)

    for x in (-2.32,.09,2.5):
        if x<2:
            opening(x,.29,1.15,1.19,1)
            opening(x,2.29,1.34,3.13,1)
        for z,w,h in [(6.86,1.28,2.39),(10.63,1.21,2.12),(14.04,1.17,1.45)]:
            opening(x,z,w,h,1)
        for z,h in [(.33,1.25),(2.32,2.88),(6.82,2.35),(10.57,2.12),(13.94,1.78)]:
            if x>2 and z==2.32:
                block(x,B-.04,2.21,1.37,.08,3.13,sash)
                block(x,B-.09,2.6,1.10,.07,2.52,room_window("57656b",x,B,z))
                block(x,B-.13,2.6,.08,.07,2.52,iron)
            else:
                opening(x,z,1.12,h,-1)

    # Round-headed entry, with a single fanlight over the paired leaves.
    X=2.46
    block(X,F+.08,2.06,1.64,.17,2.66,sash)
    for side in (-1,1):
        block(X+side*.92,F+.115,2.06,.22,.24,2.66,edge)
        block(X+side*.405,F+.16,2.43,.46,.08,2.04,glass("444543"))
        if m.detail:
            block(X+side*.405,F+.19,2.49,.34,.07,1.92,glass("655751"))
            block(X+side*.09,F+.22,2.86,.045,.10,.39,metal("c89e57"))
    n=16 if m.detail else 8
    def arc(i,r,y):
        return X+r*cos(pi*i/n),F+y,4.72+r*sin(pi*i/n)
    for i in range(n):
        m.tri((X,F+.16,4.72),arc(i+1,.81,.16),arc(i,.81,.16),glass("393637"))
        m.quad(arc(i,.81,.235),arc(i+1,.81,.235),arc(i+1,1.03,.235),arc(i,1.03,.235),edge)
        for r,d in [(.81,.15),(1.03,.03)]:
            m.quad(arc(i,r,d),arc(i+1,r,d),arc(i+1,r,.235),arc(i,r,.235),stone)
    block(X,F+.20,5.42,.23,.23,.46,shade)

    # Brownstone stair cheeks with continuous inclined mouldings and octagonal newels.
    block(X,F+.48,0,2.32,.94,2.06,stone)
    for i in range(10):
        h=2.06-.206*i
        block(X,F+1.10+.30*i,0,1.88,.30,h,stone)
        if m.detail:
            block(X,F+1.24+.30*i,h-.065,1.91,.09,.073,edge)
    for x in (X-.99,X+.99):
        block(x,F+.54,2.06,.32,1.02,.78,stone)
        block(x,F+.54,2.84,.37,1.04,.11,edge)
        for w,z,h,c in [(.32,-.23,1.01,stone),(.38,.78,.11,edge)]:
            a=[(x+dx,F+y,k+z) for dx,y,k in
               [(-w/2,1,2.06),(w/2,1,2.06),(w/2,3.75,.27),(-w/2,3.75,.27)]]
            b=[(u,v,k+h) for u,v,k in a]
            m.quad(*b,c)
            for i in range(4):
                m.quad(a[i-1],a[i],b[i],b[i-1],c)
        for r,z,h in [(.34,0,.36),(.29,.36,.79),(.36,1.15,.13),(.26,1.28,.09),(.16,1.37,.07)]:
            m.column(x,F+3.77,z,r,h,edge if r>.3 else stone,8)
        if m.detail:
            for dx in (-.10,.10):
                block(x+dx,F+4.025,.46,.065,.08,.59,shade)
    block(-1.59,F+3.48,0,4.30,.24,.71,stone)
    block(-1.59,F+3.48,.71,4.36,.31,.10,edge)

    # Rear service landing and iron stair to the garden.
    block(1.65,B-.67,2.05,3.3,1.34,.16,iron)
    for x in (.08,3.22):
        block(x,B-1.26,0,.11,.11,2.05,iron)
        block(x,B-.69,3.19,.08,1.29,.08,iron)
        for y in (.1,1.26):
            block(x,B-y,2.21,.08,.08,.98,iron)
    block(1.12,B-1.26,3.19,2.08,.08,.08,iron)
    for i in range(1,7):
        block(.08+.34*i,B-1.26,2.21,.05,.05,.98,iron)
    for i in range(10):
        block(2.7,B-1.47-.26*i,1.94-.21*i,1,.26,.08,iron)
    for x in (2.2,3.2):
        for z in (2.08,3.23):
            m.beam((x,B-1.28,z),(x,B-3.94,z-2.08),.065,iron,5)
        for i in range(6):
            block(x,B-1.28-.532*i,2.08-.416*i,.07,.07,1.15,iron)

    # Pale membrane with low coping, paired front housings and rear skylight.
    for x in (-3.29,3.74):
        block(x,0,17.25,.18,17.85,.27,"a59887")
    for x in (-2.49,-.93):
        block(x,7.46,17.25,1.30,1.59,.37,slate)
        block(x,7.46,17.62,1.06,1.31,.10,"aca89d")
        m.column(x,7.46,17.72,.4,.06,iron,12)
        if m.detail:
            m.column(x,7.46,17.78,.13,.04,"a09a92",8)
    block(-1.92,-4.0,17.25,1.87,1.66,.23,slate)
    block(-1.92,-4.0,17.48,1.68,1.48,.16,glass("839195"))
    for x in (-2.2,-1.64):
        block(x,-4,17.64,.065,1.48,.055,"ded6ca")
    for x,y in [(-2.7,2.1),(-1.83,2.1),(-1,2.1),(3.35,-.86)]:
        m.column(x,y,17.25,.16,.64,slate,8)
        m.column(x,y,17.89,.21,.08,"b3a392",8)
