"""Hess Building. Local coordinates are east and north, facade stations run south."""
from art import ashlar, brick, glass, metal, room_window

NW, SW = (-10.3116, 8.9998), (-12.8053, -4.5127)
NE, SE = (12.3309, 5.0184), (9.4685, -11.2606)
J, K = (6.3306, -7.8774), (5.6362, -9.121)
plan = [NW, SW, J, K, SE, NE]


def along(a, b, t):
    return tuple(x + t*(y-x) for x, y in zip(a, b))


PLACE = dict(name="Hess Building (876–878 Broadway)", group="building", frame=320,
             at=[-73.98982262, 40.73794089], view=[-11.5, 2.2, 16.6, 20.08, 60, 69],
             replace=[[0, 0, 2, 2]])

iron = metal("30313a")
trim = "c8a479"
edge = "e3c69f"
shadow = "84604b"
slate = metal("525969")
red = brick("b65847")


def build(m):
    w = m.wall(NW, SW)
    c = w.length/2
    b, p = w.box, w.panel
    m.prism(plan, 0, 25.45, brick("946454"), cap=False)
    p(c, 5.45, w.length, 20, red, .025)
    # Slate apron returns into the flat deck at the two party walls.
    upper = [along(NW, NE, .065), along(SW, J, .077), *plan[2:]]
    m.prism(plan, 25.45, 29.95, slate, roof=upper, cap="97928b")
    b(c, 29.95, w.length-.05, .34, .15, trim, -1.49)

    # Shopfront, two vestibules and transoms.
    p(c, 0, w.length, 5.45, ashlar("c5a77e"), .03)
    for x, width in [(-5.03, 2.48), (5.03, 2.48), (0, 6.24)]:
        s = c+x
        b(s, .02, width+.19, .14, 4.91, iron, .095)
        p(s, 3.81, width, .99, glass("465254"), .19)
        if x == 0:
            p(s-1.06, .78, 4.08, 2.82, glass("57747b"), .19)
            if m.detail:
                b(s+.14, .75, .07, .09, 2.88, iron, .22)
            s += 2.1
        for side in [-1, 1]:
            p(s+side*.49, .54, .83, 3.03, glass("394955"), .19)
            if m.detail:
                b(s+side*.13, 1.13, .045, .13, .73, trim, .23)
                p(s+side*.49, .06, .91, .09, trim, .21)
    for x in [-6.54, -3.5, 3.5, 6.54]:
        s = c+x
        b(s, 0, .55, .43, 5.15, trim, .21)
        b(s, 0, .64, .54, 1.04, edge, .25)
        b(s, 4.67, .65, .55, .42, edge, .26)
        if m.detail:
            p(s, 1.27, .36, 3.19, shadow, .45)
            p(s, 1.33, .29, 3.06, trim, .47)
            for i in range(8):
                a = 1.55+i*.37
                m.quad(w.pt(s,a-.14,.49), w.pt(s+.13,a,.49),
                       w.pt(s,a+.14,.49), w.pt(s-.13,a,.49), edge)
            for z in [1.04, 1.16, 4.59, 4.99]:
                b(s, z, .65, .62, .08, trim, .28)

    for z, h, depth, color in [
            (5.1,.44,.52,trim), (5.54,.15,.72,edge), (5.69,.56,.31,trim),
            (10.35,.21,.49,shadow), (10.56,.19,.59,edge),
            (11.25,.16,.19,trim), (14.83,.32,.2,trim), (16.57,.13,.2,trim),
            (20.9,.3,.41,trim), (21.2,.13,.51,edge), (24.18,.18,.38,edge),
            (24.36,.62,.49,trim), (24.98,.26,.75,shadow), (25.24,.21,.97,edge)]:
        b(c, z, w.length, depth, h, color, depth/2)
    for side in [-1, 1]:
        s = c+side*5.1
        for z in [10.79, 20.24]:
            p(s,z,2.33,.39,"883e34",.09)
            if m.detail:
                for j in range(-3,4):
                    b(s+j*.3,z+.09,.19,.07,.2,"b56249",.13)
        for x in [-1.26,1.26]:
            b(s+x,6.25,.32,.35,4.1,trim,.22)
            b(s+x,9.97,.45,.45,.26,edge,.26)
            if m.detail:
                p(s+x,6.57,.17,3.23,shadow,.42)
                for z in [6.36,7.66,9.91]:
                    b(s+x,z,.39,.5,.13,trim,.25)
    for z, h in [(6.37,3.43),(11.48,3.29),(16.76,3.15)]:
        for k,x in enumerate([-5.1,-2.15,0,2.15,5.1]):
            s = c+x
            width = 1.81 if abs(x)>3 else 1.84
            p(s,z-.11,width+.24,h+.22,"4b3530",.07)
            p(s,z,width,h,room_window(("415662","536675","3e525f")[k%3],*w.pt(s,z)),.105)
            b(s,z-.16,width+.38,.4,.15,trim,.2)
            b(s,z+h+.07,width+.33,.36,.14,trim,.18)
            p(s,z+h*.52,width,.092,iron,.14)
            if abs(x)>3:
                for d in [-1,1]:
                    b(s+d*1.04,z-.01,.18,.31,h+.1,trim,.16)
            elif m.detail:
                for d in [-1,0,1]:
                    p(s+d*.45,z,.044,h,iron,.15)
                for t in [.26,.76]:
                    p(s,z+t*h,width,.045,iron,.15)
        for x in [-1.075,1.075]:
            b(c+x,z-.05,.24,.39,h+.16,trim,.22)
            if m.detail:
                b(c+x,z+.1,.09,.11,h-.26,edge,.43)
                for a in [z,z+h-.22]:
                    b(c+x,a,.39,.49,.19,edge,.25)
        if m.detail:
            b(c,z+h+.23,6.42,.47,.13,edge,.25)
            for i in range(-2,3):
                b(c+i*1.35,z+h+.48,.27,.25,.21,shadow,.15)

    # Paired end arches flank the tighter central arcade.
    for x in [-5.83,-4.38,-2.5,-1.25,0,1.25,2.5,4.38,5.83]:
        s = c+x
        w.arch(s,21.33,1.1,2.57,"51322d",.08,8 if m.detail else 5)
        w.arch(s,21.42,.86,2.32,room_window("415366",*w.pt(s,21.42)),.13,8 if m.detail else 5)
        p(s,22.46,.86,.09,iron,.17)
        if m.detail:
            b(s,23.78,.18,.28,.36,edge,.15)
            for d in [-1,1]:
                b(s+d*.56,23.1,.19,.23,.15,trim,.16)
    if m.detail:
        for i in range(26):
            b(.36+i*.52,24.82,.23,.81,.39,trim,.42)
            b(.36+i*.52,24.53,.13,.12,.14,edge,.52)

    # Three projecting dormers. Arced central crown and triangular outer caps.
    for x in [-5.11,0,5.11]:
        s = c+x
        width = 2.07 if x else 5.68
        b(s,25.45,width,1.51,3.04,trim,-.61)
        b(s,28.49,width+.29,1.54,.18,edge,-.52)
        for dx in ([0] if x else [-1.68,0,1.68]):
            p(s+dx,25.68,1.43,2.62,iron,.17)
            p(s+dx,25.77,1.21,2.41,room_window("455b6b",*w.pt(s+dx,25.77)),.2)
            p(s+dx,26.98,1.23,.095,iron,.23)
            if m.detail:
                for sign in [-1,1]:
                    b(s+dx+sign*.77,25.54,.14,.23,2.9,edge,.21)
                    b(s+dx+sign*.77,28.19,.25,.31,.2,trim,.23)
        count = 2 if x else (14 if m.detail else 8)
        def crest(i, out):
            t = i/count*2-1
            return w.pt(s+t*(width+.27)/2,28.67+(.72 if x else 1.31)*(1-t*t),out)
        for i in range(count):
            a, d = crest(i,.24), crest(i+1,.24)
            m.tri(w.pt(s,28.67,.24),d,a,trim)
            m.quad(a,d,crest(i+1,-1.27),crest(i,-1.27),slate)
            m.beam(a,d,.108,edge,5)
    escape(m,w,c)
    rear = m.wall(SE,NE)
    for j,z in enumerate([6.55,11.6,16.85,21.6,26]):
        for i in range(6):
            s = 1.91+i*2.55
            h = 2.58 if j<3 else 2.12
            rear.panel(s,z,1.54,h,room_window("445661",*rear.pt(s,z)))
            if m.detail:
                rear.box(s,z-.13,1.82,.27,.13,trim,.1)
                rear.panel(s,z+h*.53,1.54,.1,iron,.075)
    # Recessed roof terrace and service cluster behind the mansard.
    for a,d in zip(upper[1:],upper[2:]+upper[:1]):
        r = m.wall(a,d)
        r.box(r.length/2,29.95,r.length-.17,.18,.34,"b6aa99",-.1)
    b(c,29.95,7.4,6.4,.13,"686362",-6.45)
    b(c+2.14,30.08,2.91,2.52,1.19,"857975",-8.33)
    b(c+2.14,31.27,3.05,2.67,.16,"b1aca2",-8.33)
    b(1.05,29.95,1,1.22,2.24,brick("96594a"),-3.18)
    b(1.05,32.19,1.12,1.34,.19,trim,-3.18)
    for s,d in [(3,12),(5.4,12),(7.8,14),(10.25,13),(10.25,17)]:
        b(s,29.95,1.53,1.84,.69,metal("abaea8"),-d)
        if m.detail:
            m.column(*w.xy(s,-d),30.64,.53,.09,iron,10)
            for j in [-1,0,1]:
                b(s,30.74,.93,.06,.04,"bcbcb3",-d+j*.23)


def escape(m,w,c):
    def bar(x,z,y,u,v,t,r=.036):
        m.beam(w.pt(c+x,z,y),w.pt(c+u,v,t),r,iron,4)
    floors = [6.12,11.15,16.48,21.31,25.61]
    for j,z in enumerate(floors):
        half = 2.53 if j==4 else 3.29
        w.box(c,z,half*2,1.19,.13,iron,.92)
        w.box(c,z+1.06,half*2,.08,.08,iron,1.49)
        n = 28 if m.detail else 8
        for k in range(n+1):
            x = half*(2*k/n-1)
            if m.detail:
                w.box(c+x,z+.13,.045,.06,.93,iron,1.49)
            else:
                w.panel(c+x,z+.13,.08,.93,iron,1.49)
        for side in [-half,half]:
            bar(side,z+1.1,.27,side,z+1.1,1.5)
            if m.detail:
                for t in [.48,.71,.94,1.17]:
                    bar(side,z,t,side,z+1.07,t,.026)
        if m.detail:
            w.box(c,z+.32,half*2,.05,.05,iron,1.49)
            for x in [-2.35,-1.18,0,1.18,2.35]:
                bar(x,z-.7,.25,x,z,1.45,.045)
        if j:
            base = floors[j-1]+.12
            for y in [.68,1.42]:
                bar(.73,base,y,-2.28,z,y,.078)
                bar(.73,base+.97,y,-2.28,z+.97,y)
            if m.detail:
                for k in range(14):
                    t = k/14
                    w.box(c+.73-3.01*t,base+(z-base)*t,.24,.78,.06,iron,1.05)
                    if k%4==0:
                        bar(.73-3.01*t,base+(z-base)*t,1.42,
                            .73-3.01*t,base+(z-base)*t+.97,1.42)
    w.box(c,4.38,6.38,.68,.12,iron,1.15)
    for side in [-1,1]:
        bar(side*3.1,4.42,1.15,side*3.1,6.12,1.15)
        bar(side*1.15,6.12,1.42,0,4.42,1.42,.078)
