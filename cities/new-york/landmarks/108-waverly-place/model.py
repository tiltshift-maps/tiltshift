"""108 Waverly Place. Local +Y faces the street, +X adjoins 106."""
from art import glass, room_window

PLACE = dict(name="108 Waverly Place", group="building",
             at=[-73.99919336, 40.73227837], angle=-32.848502,
             view=[0, 9, 6.1, 21.16, 42, -144],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.215,-12.015),(-2.59,-12.015),(-2.59,11.34),(-3.217,11.34)],
                          [(3.19,-12.015),(3.218,-12.015),(3.217,-3.48),(3.19,-3.48)],
                          [(3.19,3.42),(3.216,3.42),(3.216,7.4),(3.19,7.4)]])

stone = "94867c"
edge = "c0b2a0"
trim = "756860"
iron = "36343a"
slate = "585965"
F = 12.015
W = 3.21675


def build(m):
    box = m.box
    # The two party lines converge on the chart to within millimetres.
    def tier(y, end, z, top, paint):
        def left(v):
            return -3.21625 - .000096*v
        def right(v):
            return 3.21725 - .000096*v
        m.prism([(left(y), y), (right(y), y), (right(end), end),
                 (left(end), end)], z, top, paint)

    tier(-F, .96, 0, 6.3, "997161")
    tier(.96, F, 0, 12.6, "967365")
    tier(.96, 9.64, 12.6, 16.4, "867269")

    # Sloping light over the studio. Fill the end cheeks up to the roof.
    for x in (-W, W):
        a,b,c = (x,F,12.6),(x,9.64,16.4),(x,9.64,12.6)
        m.tri(a,b,c,slate) if x>0 else m.tri(c,b,a,slate)

    def slope(l, r, lo, hi, out, color):
        def pt(x,t):
            return x,F-2.375*t+out,12.6+3.8*t
        m.quad(pt(r,lo),pt(l,lo),pt(l,hi),pt(r,hi),color)
    slope(-W,W,0,1,0,slate)
    studio = room_window("99b6c2",0,10.8,14)
    slope(-2.47,2.47,.07,.91,.035,studio)
    for i in range(8):
        x = (i-3.5)*.70
        slope(x-.026,x+.026,.06,.93,.065,iron)
    for h in (.06,.49,.91):
        slope(-2.5,2.5,h,h+.016,.08,iron)
    if m.detail:
        for i in range(1,17):
            for s in (-1,1):
                slope(*sorted([2.55*s,3.18*s]),i/18,i/18+.009,.04,"777581")

    # Face panels are specified in the street elevation.
    def face(x,z,w,h,color,d=.08):
        l,r=x-w/2,x+w/2
        y=F+d
        m.quad((r,y,z),(l,y,z),(l,y,z+h),(r,y,z+h),color)

    face(0,0,6.43,12.6,"796d66",.006)
    face(0,0,6.43,.36,"514b49",.025)
    if m.detail:
        # Broken bond, lightly varied rock face and chamfered bedding.
        tones = ("94857a","a19286","a7998b","97897d","a99a8e")
        for j in range(36):
            z=.36+j*.34
            x=-W
            i=0
            while x<W-.01:
                w=min(W-x, .48 if j%2 and i==0 else .74+((i*3+5*j)%7)*.063)
                col=tones[(j*3+i*i+i*j)%5]
                face(x+w/2,z,w-.016,.32,col,.041)
                face(x+w/2,z+.29,w-.017,.03,"b3a697",.052)
                x+=w
                i+=1
    else:
        face(0,.36,6.43,12.24,stone,.04)

    def ledge(x,z,w,h,depth,col):
        box(x,F+depth/2,z,w,depth,h,col)

    # Door, steps, kick plate and square lights.
    for j in range(3):
        ledge(2.21,j*.16,1.55,.16,.91-j*.29,"b5a89a")
    face(2.21,.48,1.25,2.57,edge)
    face(2.21,.48,1.04,2.51,iron,.095)
    face(2.21,.48,.93,2.44,"1754b0",.113)
    face(2.21,1.96,.71,.73,glass("273947"),.14)
    ledge(2.21,3.01,1.36,.2,.19,stone)
    if m.detail:
        for i in (-1,1):
            face(2.21+i*.116,1.96,.034,.73,"2963bd",.164)
            face(2.21,2.325+i*.12,.71,.034,"2963bd",.164)
            for h in (.82,1.29):
                face(2.21+i*.198,h,.33,.38,"124490",.145)
                face(2.21+i*.198,h+.03,.27,.32,"2462be",.163)
        for h,w in ((.54,.8),(1.79,.22)):
            face(2.21,h,w,w*.23,"d7ac57",.17)

    # Two-centred arch with concentric mouldings and four leaded lights.
    cx=-.66
    pane=room_window("576974",cx,F,1.21)
    for i in range(16):
        a,b=(i-8)/8,(i-7)/8
        def arc(t,k):
            return (cx+(1.16+k)*t,F+.12+k*.16,
                    3.39+k-.22*abs(t)-.22*t*t)
        m.quad((cx+1.16*b,F+.12,1.18),(cx+1.16*a,F+.12,1.18),
               arc(a,0),arc(b,0),pane)
        for u,v,col in [(0,.055,iron),(.055,.17,edge),(.17,.225,trim),
                        (.225,.43,stone if i%2 else "ac9d8d")]:
            m.quad(arc(b,u),arc(a,u),arc(a,v),arc(b,v),col)
    for i in range(-2,3):
        x=cx+i*.58
        face(x,1.18,.055,2.21-.11*abs(i)-.055*i*i,iron,.16)
        if abs(i)==2:
            face(x+i*.079,1.16,.24,1.81,edge,.096)
    face(cx,2.66,2.34,.065,iron,.17)
    ledge(cx,1.03,2.86,.16,.32,edge)
    ledge(cx,1.19,2.32,.21,.36,iron)
    if m.detail:
        for i in range(8):
            x=cx+(i-3.5)*.29
            for j in range(5):
                z=1.39+j*.36
                if j==4 and i in (0,7):
                    continue
                for s in (-1,1):
                    l,r=x-.145,x+.145
                    a,b=z+.18-s*.18,z+.18+s*.18
                    y=F+.143
                    m.quad((r,y,b),(l,y,a),(l,y,a+.025),(r,y,b+.025),"abb1ad")
        for i in range(5):
            box(cx+(i-2)*.46,F+.244,1.4,.18,.17,.23+.09*(i%2),"788057")

    def sash(x,z,n,w,h):
        span=n*w
        face(x,z,span+.22,h+.15,edge)
        face(x,z,span,h,iron,.105)
        mat=room_window("637783",x,F,z+.2)
        for i in range(n):
            p=x+(i-(n-1)/2)*w
            face(p,z+.075,w-.098,h-.15,mat,.132)
            if m.detail:
                face(p,z+.075,.031,h-.15,iron,.16)
                for k in (1,2,3):
                    face(p,z+k*h/4,w,.062 if k==2 else .032,iron,.17)
        ledge(x,z+h,span+.29,.17,.16,"ab9b8b")
        if z<7:
            ledge(x,z-.13,span+.36,.13,.28,trim)

    sash(1.72,4.85,1,.81,1.98)
    sash(-.81,4.85,3,.717,1.98)
    for i in (-1,0,1):
        sash(1.64*i,8.64,2 if i else 1,.692,1.74)
    ledge(0,8.49,5.34,.15,.29,trim)
    ledge(0,11.1,6.42,.22,.15,trim)
    ledge(0,11.32,6.42,.17,.35,edge)
    ledge(0,12.49,6.43,.11,.19,edge)
    for i in range(-2,3):
        w=1.15 if abs(i)<2 else 1.09
        box(i*1.32,F-.07,12.6,w,.38,.34,stone)
        box(i*1.32,F-.07,12.94,w+.052,.46,.1,edge)
    if m.detail:
        for i in range(-2,3):
            ledge(i*1.44,11.04,.15,.28,.24,stone)
        ledge(-2.97,0,.085,11.32,.156,"605956")
        ledge(-2.97,11.49,.3,.26,.36,trim)

    # Rear garden wing, upper rear wall and roof courts.
    for y,z in [(-F,.95),(-F,3.89),(.96,7.44),(.96,10.74),(.96,13.98)]:
        for x in (-1.92,0,1.92):
            def back(w,h,d,c):
                m.quad((x-w,y-d,z),(x+w,y-d,z),(x+w,y-d,z+h),(x-w,y-d,z+h),c)
            back(.55,1.76,.036,iron)
            back(.47,1.67,.07,room_window("667c83",x,y,z))
            if m.detail:
                box(x,y-.08,z-.1,1.24,.26,.1,edge)
                box(x,y-.09,z+.83,1.02,.06,.055,iron)
    for start,end,h in [(-F,.96,6.3),(.96,9.64,16.4)]:
        mid=(start+end)/2
        box(0,mid,h,6.43,end-start,.05,"817d79")
        for s in (-1,1):
            box(s*3.129,mid,h+.05,.17,end-start,.21,trim)
        box(0,start+.09,h+.05,6.08,.18,.21,trim)
    box(0,-5.65,6.35,3.08,6.22,.17,"656465")
    box(0,-5.65,6.52,2.84,5.98,.04,"45484a")
    box(1.92,-1.35,6.35,.99,1.36,.29,edge)
    box(1.92,-1.35,6.64,.82,1.18,.07,glass("90a3ab"))
    for i in range(3):
        x=-1.23+i*1.22
        box(x,7.85,16.45,1,1.13,.66,"adaaa1")
        m.column(x,7.85,17.11,.374,.06,iron,10)
        if m.detail:
            m.column(x,7.85,17.17,.12,.035,"96928c",8)
    box(-2.41,3.02,16.45,.77,1.55,.88,"875e50")
    box(-2.41,3.02,17.33,.88,1.65,.13,edge)
