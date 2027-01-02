"""Everit Street carriage house. X runs back from the hoist toward the broad wing."""
from art import glass, metal, room_window

PLACE = dict(name="7 Everit Street", group="building", at=[-73.99413977, 40.70243091],
             angle=-22.89577, replace=[[0, 0, 2, 2]],
             view=[-10, 1, 7.1, 20.85, 60, 132], frame=420)

F, J, K, R = -12.947, -.274, 5.22, 10.989
S, T, N = -5.31, -2.67, 4.128
C = (N+T)/2
cream, stone, slate = "eee3ca", "d0c5b1", "818998"
cap, iron, wood = metal("555e69"), metal("34363e"), "514443"


def build(m):
    # Three separate surveyed roof fields
    for a,b,y,h in [(F,J,T,12.6), (J,K,S,15.3), (K,R,S,12.8)]:
        m.prism([(a,y),(b,y),(b,N),(a,N)], 0,h,cream, "afa99c" if a==J else "978f84")
        for v in (y+.08,N-.08):
            m.box((a+b)/2,v,h,b-a,.16,.19,stone,top=cap)

    def light(w,s,z,d,h,loft=False):
        assert d>.32 and h>.5
        pane=room_window("547082", *w.pt(s,z))
        w.panel(s,z,d,h,iron,.046)
        w.panel(s,z+.08,d-.16,h-.16,pane,.08)
        if m.detail:
            w.box(s,z-.08,d+.18,.21,.105,stone,.065)
            w.panel(s,z+.06,.055,h-.12,iron,.104)
            for f in ([.26,.52,.77] if loft else [.33,.67]):
                w.panel(s,z+h*f,d-.12,.055,iron,.115)
            for side in (-1,1):
                w.box(s+side*(d/2+.035),z,.07,.12,h,stone,.043)

    front=m.wall((F,N),(F,T))
    mid=front.length/2
    front.box(mid,0,front.length,.12,.48,stone)
    for z,h in [(4.48,.33),(7.98,.13),(11.35,.31)]:
        front.box(mid,z,front.length,.24,h,slate,.05)
        if m.detail:
            front.box(mid,z-.085,front.length,.19,.085,stone,.055)
    for i in range(-2,3):
        front.box(mid+i*1.17,11.19,.66,.23,.16,slate,.035)
    for i in (-1,0,1):
        light(front,mid+1.76*i,5.67,.71,1.52)
        if i:
            light(front,mid+1.76*i,8.77,.75,1.54)
    front.panel(mid,8.12,1.14,2.34,wood)
    light(front,mid,9,1.02,1.38)
    # Segmental carriage arch with a raised surround and central key
    for side in (-1,1):
        front.box(mid+side*1.49,.01,.27,.29,3.63,stone,.11)
        s=mid+side*.68
        front.panel(s,.015,1.36,3.64,wood,.096)
        front.panel(s,2.67,1.12,.81,glass("40505a"),.122)
        if m.detail:
            for dx in (-.28,.28):
                front.panel(s+dx,.25,.48,2.22,"372f32",.13)
                front.panel(s+dx,.33,.395,2.06,wood,.15)
            for dx in (-.19,.19):
                front.panel(s+dx,2.66,.042,.84,wood,.16)
            front.panel(s,3.06,1.13,.05,wood,.175)
            front.box(s-side*.59,1.22,.065,.18,.34,cap,.14)
    front.box(mid,0,.075,.21,3.89,iron,.061)
    def arc(t,outer):
        return front.pt(mid+t*(1.625 if outer else 1.355),
                        3.63+(.61 if outer else .31)*(1-t*t),.24 if outer else .10)
    for i in range(10):
        a,b=i/5-1,(i+1)/5-1
        m.quad(arc(a,False),arc(b,False),arc(b,True),arc(a,True),stone)
        m.quad(front.pt(mid+a*1.355,3.62,.10),front.pt(mid+b*1.355,3.62,.10),
               arc(b,False),arc(a,False),wood)
    front.box(mid,3.91,.4,.36,.87,slate,.11)
    # Peaked false front, terminal piers and iron lifting tackle
    for i in (-1,1):
        front.box(mid+i*(mid-.24),11.11,.48,.45,1.86,slate)
        front.box(mid+i*(mid-.24),12.97,.58,.52,.09,cap)
        m.beam((F,C,13.03),(F,C+i*3.18,12.58),.085,cap,6)
    m.tri((F,C+3.2,12.6),(F,C-3.2,12.6),(F,C,13.04),cream)
    m.tri((F+.12,C-3.2,12.6),(F+.12,C+3.2,12.6),(F+.12,C,13.04),stone)
    m.box(F-.59,C,10.86,1.4,.15,.18,iron)
    m.beam((F-1.15,C,10.9),(F-1.15,C,10.48),.036,iron)
    m.beam((F-1.15,C-.07,10.48),(F-1.15,C+.07,10.48),.114,cap,8)

    north=m.wall((R,N),(F,N))
    for x in (-9.76,-3.55,2.47,8.12):
        s=R-x
        light(north,s,.81,1.95,2.85,True)
        light(north,s,4.7,2.28,3.02,True)
        light(north,s,8.49,2.28,5.45 if x==2.47 else 2.98,True)
    for x in (-6.8,-1.37,6.18):
        for z in (1.05,5.06,8.56):
            light(north,R-x,z,.81,2.56)
    for x,h in [(-7.93,13.52),(.38,15.85),(5.36,15.67),(9.98,13.56)]:
        m.box(x,N-.23,10.85,1.02,.92,h-10.85,cream)
        m.box(x,N+.25,10.72,.97,.1,h-10.72,slate)
        m.box(x,N-.19,h,1.13,1.07,.1,cap)
        for d in (-.23,.23):
            m.column(x+d,N-.2,h+.1,.13,.35,cap,8)
            m.column(x+d,N-.2,h+.45,.19,.07,iron,8)

    rear=m.wall((J,S),(R,S))
    end=m.wall((R,S),(R,N))
    for w,xs in [(rear,[1.46,4.05,7.1,9.8]),(end,[1.86,4.72,7.58])]:
        for s in xs:
            for z in (1.25,5.31,9.06):
                light(w,s,z,1.45,2.12)
    for s in (1.46,4.05):
        light(rear,s,12.47,1.42,1.83)
    # Blank wall beside the narrow run, then the exposed shoulder
    m.wall((F,T),(J,T)).box((J-F)/2,0,J-F,.11,.52,stone)
    shoulder=m.wall((J,T),(J,S))
    for z in (1.6,5.28,9.14):
        light(shoulder,1.32,z,.97,1.91)
    for x,sign,y,z in [(J,-1,T,12.6),(K,1,S,12.8)]:
        w=m.wall((x,y if sign>0 else N),(x,N if sign>0 else y))
        for s in (1.65,w.length-1.65):
            light(w,s,z+.38,1.8,1.58)

    # Terraces on either side of the higher central roof
    for a,b,y,z in [(F+.49,F+5.18,T+.46,12.6),(K+.45,R-.46,S+.52,12.8)]:
        m.box((a+b)/2,(y+N-.62)/2,z,b-a,N-.62-y,.1,"b69978")
        corners=[(a,y),(b,y),(b,N-.62),(a,N-.62)]
        for p,q in zip(corners,corners[1:]+corners[:1]):
            w=m.wall(p,q)
            count=7 if m.detail else 3
            for i in range(count):
                w.box(i*w.length/count,z+.1,.054,.054,.91,cap)
            for dz in ([.49,1] if m.detail else [1]):
                w.box(w.length/2,z+dz,w.length,.064,.059,cap)
        for i in (0,1):
            m.box(a+1.04+i*1.31,y+1,z+.1,1.04,.85,.54,slate,top="ccc6b9")
            if m.detail:
                m.column(a+1.04+i*1.31,y+1,z+.64,.32,.06,iron,12)
    m.box(-5.24,C,12.6,3.3,2.44,.37,cap)
    for i in range(3):
        m.box(-6.29+i*1.05,C,12.97,.96,2.26,.11,glass("8aa5b1"))
    if m.detail:
        for y in (C-.53,C+.53):
            m.box(-5.24,y,13.08,3.23,.063,.048,cap)
        for i in range(6):
            m.box(J+.45+i*.91,(N+S)/2,15.3,.042,N-S-.36,.028,"8d8980")
