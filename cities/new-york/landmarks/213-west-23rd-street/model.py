"""The old McBurney branch. Local X runs east along 23rd Street."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="213 West 23rd Street (Former McBurney YMCA)",
             at=[-73.9961031, 40.74463257], angle=-28.9795, group="building",
             view=[-.65, -9, 21, 19.24, 47, -10], frame=355,
             replace=[[0, 0, 3, 3]])

L, R, F = -11.998, 10.707, -16.894
A, B, N = -8.866, 7.499, 18.525
C = (L + R) / 2
red = brick("b76550")
side = brick("a35c48")
stone = ashlar("d7cbbc")
cream, shade, clay = "efdfc6", "a58f79", "d28b6c"
iron, bronze = metal("394346"), metal("866048")
green = "52634e"


def build(m):
    def block(x, y, u, v, z, top, color, cap):
        m.box((x+u)/2, (y+v)/2, z, u-x, v-y, top-z, color,
              top=cap, bottom=False)

    # Plinth, low east court, tall gym wing and street headhouse.
    # Follow command 177 at its three tiers. Keep the free western tip.
    rear = [(B,17.7741),(1.185,17.7656),(-3.3194,17.7715),
            (-8.3275,17.7841),(-8.3265,N),(A,N)]
    outline = [(L,F),(R,F),(R,16.388),(B,16.388),*rear,(A,.734),(L,.734)]
    m.prism(outline, 0, 6.5, side, cap=False)
    m.cap([(B,-7.93),(R,-7.93),(R,16.388),(B,16.388)], 6.5, "837b74")
    high = [(L,F),(R,F),(R,-7.93),(B,-7.93),*rear,(A,.734),(L,.734)]
    m.prism(high, 6.5, 36.7, side, cap=False)
    block(L,F,R,-13.54,36.7,36.7+.08,shade,green)
    m.prism([(A,.734),(B,.734),*rear],36.7,37,side,cap=green)
    block(A,.734,B,5.10,37,41.1,red,green)
    block(L,-13.54,R,-7.93,36.7,40.8,red,green)
    block(L,-7.93,B,.734,36.7,40.8,red,False)
    # Notched upper floor with the western service step.
    upper = [(L,-8.12),(-8.6,-8.12),(-8.6,-10.14),(B,-10.14),(B,.734),(L,.734)]
    m.prism(upper,40.8,43.5,red,cap=False)
    crown = [(-7.1,-3.91),(-7.1,-8.12),(-8.6,-8.12),(-8.6,-10.14),
             (B,-10.14),(B,.734),(L,.734),(L,-3.91)]
    m.cap([(L,-8.12),(-7.1,-8.12),(-7.1,-3.91),(L,-3.91)],43.5,"776d62")
    m.prism(crown,43.5,44,red,cap="695c51")
    block(-2.12,-8.30,4.91,-.31,44,46.9,metal("736e66"),"494848")
    block(1.18,-8.08,4.68,-.54,46.9,47.04,iron,glass("99aaaa"))
    for x in (1.22, 4.64):
        m.box(x,-4.31,47.04,.08,7.54,.05,iron)
    if m.detail:
        for j in range(8):
            m.box(2.93,-7.6+j*.93,47.04,3.34,.09,.05,iron)
    # Roof curbs, light and plant on the green terraces.
    for x,y,w,d,z in [(-5,8,2.6,2.4,37),(-9,-5.9,2.2,1.6,43.5),
                      (-6.1,-6.4,2,3.7,44)]:
        m.box(x,y,z,w,d,.32,iron,top="656364")
        m.box(x,y,z+.32,w-.28,d-.28,.26,"90918b",top=glass("829599"))
    for x,y,w,d,z in [(C,-16.77,22.69,.23,36.78),(C,-13.40,22.66,.25,40.8),
                      (A+.11,11.8,.22,13.4,37),(B-.11,11.435,.22,12.67,37),
                      (-.68,5,16.35,.2,41.1)]:
        m.box(x,y,z,w,d,.46,side,top=stone)

    def sash(wall, s, z, w, h, depth=.04, trim=iron, seed_wall=None):
        pane = room_window("54707a", *(seed_wall or wall).pt(s,z))
        wall.panel(s,z,w,h,pane,depth)
        if m.detail:
            wall.panel(s,z,.09,h,trim,depth+.04)
            wall.panel(s,z+h*.58,w,.085,trim,depth+.065)
            wall.box(s,z-.12,w+.24,.26,.12,stone,depth)
        return pane

    # Exposed light court, rear gym lights and setback glazing.
    for a,b,count,zs,w in [
        ((B,-7.93),(B,N),7,[9,13.8,18.6,23,26.8,30.5],1.8),
        ((A,N),(A,.734),5,[9,13.8,18.6,23,26.8,30.5],1.65),
        ((B,N),(1.35,N),2,[11,15,19,23,27,31],1.85),
        ((L,.734),(L,-8.38),2,[13.8,18.6,23,26.8,30.5],1.55),
        ((L,-13.54),(R,-13.54),7,[37.26],2.45),
        ((-8.6,-10.14),(B,-10.14),5,[41.25],2.55),
        ((B,5.1),(A,5.1),5,[37.65],2.3),
        ((B,-7.93),(B,.734),3,[37.26,41.25],1.94),
        ((L,.734),(L,-7.93),2,[37.26,41.25],2.1)]:
        # Retain original bay spacing and occupancy on the shifted rear face.
        layout = m.wall(a,b)
        wall = m.wall(*rear[:2]) if a == (B,N) else layout
        for z in zs:
            for j in range(count):
                sash(wall,(j+.5)*layout.length/count,z,w,
                     4.45 if z==30.5 else 2.25,seed_wall=layout)

    front = m.wall((L,F),(R,F))
    mid = front.length/2

    def ledge(z,h,d,color,w=22.69):
        front.box(mid,z,w,d,h,color,d/2)

    def arch_band(s,z,r,t,color,out):
        n = 14 if m.detail else 8
        def pt(i,radius):
            return front.pt(s+radius*cos(pi*i/n),z+radius*sin(pi*i/n),out)
        for i in range(n):
            m.quad(pt(i,r),pt(i,r+t),pt(i+1,r+t),pt(i+1,r),color)

    front.panel(mid,0,22.70,12.5,stone,.035)
    front.panel(mid,12.5,22.70,24.2,red,.035)
    for z,h,d,color in [(2.05,.22,.25,shade),(7.89,.38,.4,shade),(8.27,.26,.56,cream),
                        (12.18,.32,.32,cream),(31.36,.25,.44,shade),
                        (31.61,.18,.55,clay),(36.08,.32,.28,clay),(36.4,.30,.42,stone)]:
        ledge(z,h,d,color)
    if m.detail:
        for i in range(7):
            front.panel(mid,8.61+i*.51,22.68,.055,shade,.07)
    for sign in (-1,1):
        s = mid+sign*10.68
        front.box(s,12.5,1.14,.17,18.86,red,.105)
        if m.detail:
            for i in range(44):
                front.box(s,12.56+.425*i,1.24,.22,.145,clay,.14)
        for k in (4.42,7.14,9.86):
            pos=mid+sign*k
            front.panel(pos,.28,1.76,1.72,glass("35444b"),.10)
            sash(front,pos,3.38,1.68,4.06,.12)
            if m.detail:
                front.box(pos,2.69,1.46,.17,.41,cream,.13)
                for dx in (-1,1):
                    front.box(pos+dx,3.12,.19,.24,4.55,cream,.16)

    for col in range(-2,3):
        s=mid+col*4.36
        sash(front,s,8.82,2.08,2.88,.13)
        for z,h in [(13.36,3.75),(18.08,3.68),(22.89,2.12),(26.02,2.10),(29.06,1.94)]:
            front.panel(s,z-.17,2.51,h+.39,"99503d",.086)
            sash(front,s,z,2.13,h,.15,cream)
            front.panel(s,z+h,.44,.51,cream,.21)
            if m.detail:
                for dx in (-1.11,1.11):
                    front.panel(s+dx,z,.09,h,cream,.18)
        # Double Roman lights set under one broad terra cotta arch.
        front.arch(s,31.8,3.36,3.92,"743c32",.12)
        arch_band(s,34.04,1.68,.23,clay,.20)
        for dx in (-.75,.75):
            pane=room_window("607c86",*front.pt(s+dx,32))
            front.arch(s+dx,32,1.18,2.83,pane,.23,n=8)
            arch_band(s+dx,34.24,.59,.12,cream,.28)
            front.panel(s+dx,33.62,1.19,.11,cream,.32)
        for dx in (-1.48,0,1.48):
            front.box(s+dx,31.86,.20,.32,2.38,stone,.21)
            if m.detail:
                front.box(s+dx,34.17,.34,.40,.15,cream,.24)
        if m.detail:
            front.box(s,35.70,.35,.30,.37,cream,.21)
            for dx in (-1.92,1.92):
                front.box(s+dx,31.79,.24,.29,4.29,clay,.17)

    # Portico, central stair, bronze doors and fanlight.
    front.arch(mid,1.2,4.34,6.40,shade,.31)
    front.arch(mid,1.2,3.72,5.9,glass("34414a"),.37)
    arch_band(mid,5.24,1.87,.22,cream,.41)
    front.box(mid,4.39,3.86,.2,.64,bronze,.4)
    for i in range(7):
        d=2.48-i*.31
        front.box(mid,i*.17,4.82,d,.17,stone,d/2)
    for sign in (-1,1):
        front.panel(mid+sign*.9,1.19,1.6,3.2,iron,.42)
        front.panel(mid+sign*.9,1.49,1.26,2.64,glass("46575a"),.47)
        s=mid+sign*2.79
        front.box(s,0,1.31,2.02,1.34,shade,1.01)
        x,y=front.xy(s,1.31)
        m.column(x,y,1.34,.54,5.94,"bd8669",14 if m.detail else 8,upper=.46)
        for z,r,h in [(1.34,.63,.21),(7.28,.62,.38)]:
            m.column(x,y,z,r,h,stone,10)
        front.box(s,7.66,1.32,1.46,.23,cream,1.28)
        front.box(s,8.88,.8,.85,.48,stone,1.57)
        if m.detail:
            m.lathe(x,F-1.57,[(.24,9.36),(.55,9.65),(.6,9.93),(.18,10.07),(.03,10.33)],shade,10)
    ledge(7.89,.7,2.12,stone,7.23)
    ledge(8.59,.29,2.37,cream,7.64)
    if m.detail:
        for j in range(15):
            front.box(mid+(j-7)*.47,8.39,.23,.41,.20,cream,2.08)
    ledge(12.5,.26,1.02,stone,3.95)
    for sign in (-1,1):
        front.box(mid+sign*1.52,8.88,.37,.42,3.30,cream,.28)
        front.box(mid+sign*1.42,12.76,.34,.45,4.34,stone,.30)
    arch_band(mid,16.38,1.43,.24,stone,.38)
    front.box(mid,17.43,.53,.42,.49,cream,.32)
    for j in range(13 if m.detail else 5):
        x=mid-1.64+j*3.28/(12 if m.detail else 4)
        m.wire(front.pt(x,12.76,.94),front.pt(x,13.73,.94),.035,"343639")
    for z in (12.93,13.73):
        m.wire(front.pt(mid-1.64,z,.94),front.pt(mid+1.64,z,.94),.055,"343639")
        for dx in (-1.64,1.64):
            m.wire(front.pt(mid+dx,z,.94),front.pt(mid+dx,z),.04,"343639")
